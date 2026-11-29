"""Enumerate class-level literal constants in dialect/parser/generator files and
show how v28 HG narrows vs what v22/v26 keep. Read-only on pinned source."""
import ast, json, sys, zlib
from pathlib import Path

CAND = Path("/Users/srujansai/Desktop/RWX - Blast Radius/experiments/candidates/v28-dialect-precision")
SRC = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
sys.path.insert(0, str(CAND))
for n in list(sys.modules):
    if n == "src" or n.startswith("src."):
        del sys.modules[n]
from src.coverage_selector import (
    _class_literal_constants, _changed_literal_constant_names, _name_tokens,
    CoverageSelector,
)

doc = json.loads(zlib.decompress((CAND / "maps/maps.json.z").read_bytes()))
ID = {i: t for i, t in enumerate(doc["test_ids"])}
adt = doc["ast_dialect_tests"]
ecr = doc["evidence_constant_refs"]
vocab = doc["evidence_token_vocab"]
vid = {t: i for i, t in enumerate(vocab)}
functoks = doc["evidence_func_tokens"]
line_maps = doc["files"]  # module -> {'file': [...]} etc.; line maps likely elsewhere

# We'll use a real selector instance for line_maps / helper calls.
from src.input_validator import TestMetadata
TESTS = [
    TestMetadata(number=t["number"], id=t["id"], file=t["file"], seconds=t["seconds"])
    for t in json.loads(Path("/Users/srujansai/Desktop/RWX - Blast Radius/tests.json").read_text())["tests"]
]
sel = CoverageSelector(TESTS, CAND / "maps/maps.json.z", SRC)
lm = sel.line_maps

def literal_repr(v):
    s = ast.dump(v)
    return s[:60]

def narrowed(stem, name):
    full = adt.get(stem, [])
    names = {name}
    covered = sel._symbol_covered_tests(names)
    sym = [i for i in full if i in covered]
    toks = _name_tokens(names)
    tids = {vid[t] for t in toks if t in vid}
    kw = [i for i in full if i < len(functoks) and not tids.isdisjoint(functoks[i])]
    if sym and len(sym) * 2 <= len(full):
        chosen, branch = sym, "HD"
    elif tids and functoks:
        chosen, branch = kw, "HC"
    else:
        chosen, branch = full, "FULL"
    return full, sym, kw, chosen, branch

rows = []
for part in ("dialects", "parsers", "generators"):
    d = SRC / "sqlglot" / part
    for p in sorted(d.glob("*.py")):
        stem = p.stem
        if stem not in adt or not adt[stem]:
            continue
        try:
            tree = ast.parse(p.read_text())
        except Exception:
            continue
        consts = _class_literal_constants(tree)
        for key, dumped in consts.items():
            name = key[-1]
            if name not in ecr and name.upper() != name:
                continue
            full, sym, kw, chosen, branch = narrowed(stem, name)
            dropped = [i for i in full if i not in set(chosen)]
            rows.append((len(dropped), stem, name, branch, len(full), len(sym), len(kw), len(chosen)))

rows.sort(key=lambda r: -r[0])
print(f"{'drop':>5} {'stem':14} {'const':34} {'br':4} {'full':>5} {'sym':>5} {'kw':>5} {'keep':>5}")
for r in rows[:80]:
    print(f"{r[0]:5d} {r[1]:14} {r[2]:34} {r[3]:4} {r[4]:5d} {r[5]:5d} {r[6]:5d} {r[7]:5d}")
print("TOTAL candidates:", len(rows))
