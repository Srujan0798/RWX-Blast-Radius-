#!/usr/bin/env python3
"""Build maps/precomputed.json.z for the special-rule layer.

Run with the pinned sqlglot tree importable:
    PYTHONPATH=<pinned-tree> python3 build_precomputed.py <pinned-tree>
"""
from __future__ import annotations

import ast
import json
import re
import sys
import zlib
from pathlib import Path

SOURCE_COMMIT = "eb11aec4be8cb2122afe713a4816662c3f0fb2fa"
CANDIDATE = Path(__file__).resolve().parent
TESTS_JSON = CANDIDATE / "tests.json"
MAP_FILE = CANDIDATE / "maps" / "maps.json.z"
ESC_FILE = Path("/tmp/p12esc/esc_full.json")
OUT_FILE = CANDIDATE / "maps" / "precomputed.json.z"


def main() -> None:
    tree = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    sys.path.insert(0, str(tree))
    from sqlglot.dialects.dialect import Dialect  # noqa: PLC0415

    entries = json.loads(TESTS_JSON.read_text())["tests"]
    id2num = {e["id"]: e["number"] for e in entries}
    id2file = {e["id"]: e["file"] for e in entries}
    num_count = len(id2num)

    mapdoc = json.loads(zlib.decompress(MAP_FILE.read_bytes()))
    assert mapdoc["source_commit"] == SOURCE_COMMIT
    test_ids = mapdoc["test_ids"]
    idx2num = {i: id2num[sid] for i, sid in enumerate(test_ids) if sid in id2num}

    def idxs_to_nums(idxs):
        return {idx2num[i] for i in idxs if i in idx2num}

    dialects = sorted(d for d in Dialect.classes if d)
    dset = set(dialects)
    class_names = {}
    children: dict[str, set[str]] = {d: set() for d in dialects}
    for d in dialects:
        cls = Dialect.get_or_raise(d).__class__
        class_names[d] = cls.__name__
        for base in cls.__mro__[1:]:
            bn = base.__name__.lower()
            if bn in dset:
                children.setdefault(bn, set()).add(d)

    # --- escape observers ---------------------------------------------------
    esc_keys = {}
    for d in dialects:
        try:
            core = Dialect.get_or_raise(d).tokenizer()._core
            esc_keys[d] = sorted(core.numeric_escapes)
        except Exception:
            esc_keys[d] = []
    observers = {d: {k: set() for k in esc_keys[d]} for d in dialects if esc_keys[d]}
    unmapped = []
    esc = json.loads(ESC_FILE.read_text()) if ESC_FILE.exists() else {"dialects": {}}
    for d, keys in esc.get("dialects", {}).items():
        bucket = observers.setdefault(d, {})
        for k, nodes in keys.items():
            bucket.setdefault(k, set())
            for nid in nodes:
                num = id2num.get(nid)
                if num is None:
                    unmapped.append([d, k, nid])
                else:
                    bucket[k].add(num)
    tests_reading_escapes = sorted(
        id2num[sid] for sid in test_ids if "NUMERIC_ESCAPES" in _test_source(tree, sid)
    )

    # --- test method index --------------------------------------------------
    methods = []
    file_cache: dict[Path, str] = {}

    def read_test(p: Path) -> str:
        if p not in file_cache:
            try:
                file_cache[p] = p.read_text(errors="ignore")
            except OSError:
                file_cache[p] = ""
        return file_cache[p]

    for p in (tree / "tests").rglob("*.py"):
        text = read_test(p)
        try:
            mod = ast.parse(text)
        except SyntaxError:
            continue
        rel = p.relative_to(tree).as_posix()
        for node in ast.walk(mod):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
                methods.append((rel, node.name, ast.get_source_segment(text, node) or ""))

    method_nums: dict[tuple[str, str], list[int]] = {}
    for nid, num in id2num.items():
        if "::" not in nid:
            continue
        path, _, meth = nid.partition("::")
        meth = meth.rsplit("::", 1)[-1]
        method_nums.setdefault((path, meth), []).append(num)

    word_re = re.compile(r"[a-z0-9_]+")

    def mentions(seg: str) -> set[str]:
        return set(word_re.findall(seg.lower())) & dset

    # --- reach --------------------------------------------------------------
    reach: dict[str, set[int]] = {d: set() for d in dialects}
    file_re = re.compile(r"^tests/dialects/test_([a-z0-9_]+)\.py$")
    for rel, name, seg in methods:
        nums = method_nums.get((rel, name), [])
        if not nums:
            continue
        found = mentions(seg)
        m = file_re.match(rel)
        if m and m.group(1) in dset:
            found.add(m.group(1))
        for d in found:
            reach[d].update(nums)

    marker_re = re.compile(r"^\s*#\s*dialect:\s*(.+)$")
    for fpath, idxs in mapdoc.get("fixtures", {}).items():
        fp = tree / fpath
        if not fp.is_file():
            continue
        try:
            text = fp.read_text(errors="ignore")
        except OSError:
            continue
        if "# dialect:" not in text:
            continue
        names = set()
        for line in text.splitlines():
            m = marker_re.match(line)
            if m:
                names.update(x.strip().lower() for x in m.group(1).split(","))
        for d in names & dset:
            reach[d].update(idxs_to_nums(idxs))

    for d, idxs in mapdoc.get("dialect_tests", {}).items():
        if d in reach:
            reach[d].update(idxs_to_nums(idxs))

    def propagated(d: str) -> set[int]:
        out = set(reach[d])
        for c in children.get(d, ()):
            out |= propagated(c)
        return out

    full_reach = {d: sorted(propagated(d)) for d in dialects}

    # --- observed version literals -----------------------------------------
    versions: dict[str, dict[str, object]] = {
        d: {"literals": set(), "dynamic": False} for d in dialects
    }

    def parse_version(rhs) -> list[int] | None:
        if isinstance(rhs, int) and not isinstance(rhs, bool):
            return [rhs]
        if isinstance(rhs, (tuple, list)) and rhs and all(
            isinstance(x, int) and not isinstance(x, bool) for x in rhs
        ):
            return [int(x) for x in rhs]
        if isinstance(rhs, str):
            parts = rhs.strip().split(".")
            if parts and all(p.isdigit() for p in parts):
                return [int(p) for p in parts]
        return None

    def record_version(d: str, lit: list[int] | None):
        if d not in versions:
            return
        if lit is None:
            versions[d]["dynamic"] = True
        else:
            versions[d]["literals"].add(tuple(lit))

    spec_re = re.compile(r"""["']([a-z0-9_]+)\s*,\s*version=([0-9][0-9.]*)["']""")
    for rel, name, seg in methods:
        for m in spec_re.finditer(seg):
            record_version(m.group(1), parse_version(m.group(2)))

    classname_to_dialect = {v: d for d, v in class_names.items()}

    def call_version(call: ast.Call) -> tuple[str | None, list[int] | None]:
        func = call.func
        name = None
        if isinstance(func, ast.Attribute):
            name = func.attr
        elif isinstance(func, ast.Name):
            name = func.id
        kw = next((k for k in call.keywords if k.arg == "version"), None)
        if kw is None:
            return None, None
        lit = None
        if isinstance(kw.value, ast.Constant):
            lit = parse_version(kw.value.value)
        if name == "get_or_raise":
            if call.args and isinstance(call.args[0], ast.Constant) and isinstance(call.args[0].value, str):
                return call.args[0].value.lower(), lit
            return None, None
        target = classname_to_dialect.get(name) if name else None
        return target, lit

    for p in (tree / "tests").rglob("*.py"):
        try:
            mod = ast.parse(read_test(p))
        except SyntaxError:
            continue
        for call in ast.walk(mod):
            if isinstance(call, ast.Call):
                d, lit = call_version(call)
                if d:
                    record_version(d, lit)

    for p in (tree / "sqlglot").rglob("*.py"):
        try:
            mod = ast.parse(read_test(p))
        except SyntaxError:
            continue
        for call in ast.walk(mod):
            if isinstance(call, ast.Call):
                d, lit = call_version(call)
                if d:
                    record_version(d, lit)

    payload = {
        "source_commit": SOURCE_COMMIT,
        "test_count": num_count,
        "dialects": dialects,
        "class_names": class_names,
        "children": {d: sorted(children.get(d, ())) for d in dialects},
        "escape_observers": {
            d: {k: sorted(v) for k, v in sorted(keys.items())}
            for d, keys in sorted(observers.items())
        },
        "dialect_reach": full_reach,
        "dialect_versions": {
            d: {
                "literals": sorted(list(x) for x in versions[d]["literals"]),
                "dynamic": bool(versions[d]["dynamic"]),
            }
            for d in dialects
        },
        "tests_reading_escapes": tests_reading_escapes,
        "unmapped_escape_nodeids": sorted(unmapped),
    }
    blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    OUT_FILE.write_bytes(zlib.compress(blob, 9))
    print(
        f"wrote {OUT_FILE} ({OUT_FILE.stat().st_size} bytes; "
        f"dialects={len(dialects)} unmapped={len(unmapped)} "
        f"esc_dialects={len(observers)} tests={num_count})"
    )
    for d in ("snowflake", "tsql", "clickhouse"):
        print(d, "reach", len(full_reach.get(d, [])), "obs", sorted(observers.get(d, {})))


def _test_source(tree: Path, sid: str) -> str:
    path, _, meth = sid.partition("::")
    meth = meth.rsplit("::", 1)[-1]
    fp = tree / path
    if not fp.is_file():
        return ""
    try:
        text = fp.read_text(errors="ignore")
        mod = ast.parse(text)
    except (OSError, SyntaxError):
        return ""
    for node in ast.walk(mod):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == meth:
            return ast.get_source_segment(text, node) or ""
    return ""


if __name__ == "__main__":
    main()
