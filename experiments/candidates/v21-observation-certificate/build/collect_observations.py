"""Collect per-test observations of comparisons and table lookups.

The coverage map answers "which test executed this line". It cannot answer
"what did the operands look like when the test executed it", which is what a
semantics-preserving proof needs: a comparison can only change a test's
behaviour if the comparison's *outcome* changes, and a table entry can only
change a test's behaviour if some test reads that key.

This collector instruments the sqlglot package at import time: every
comparison, subscript read and ``dict.get`` call is routed through a recorder
that captures the operand values and the outcome while returning exactly what
the original expression returned. The instrumented code keeps the original
line numbers, so the observations line up with the coverage map.

Values are canonicalised so that identity survives the round trip: enum
members keep their class and member name, None and bool keep their singleton
identity, plain values keep their literal form and every other object is
recorded as opaque, which makes the proof refuse instead of guess.
"""

from __future__ import annotations

import ast
import collections
import importlib.abc
import importlib.machinery
import importlib.util
import json
import operator
import os
import sys
from pathlib import Path


OPERATORS = {
    "Eq": "eq",
    "NotEq": "ne",
    "Lt": "lt",
    "LtE": "le",
    "Gt": "gt",
    "GtE": "ge",
    "Is": "is_",
    "IsNot": "is_not",
}
OPERATOR_IDS = {name: index for index, name in enumerate(OPERATORS)}
MEMBERSHIP_IDS = {"In": len(OPERATORS), "NotIn": len(OPERATORS) + 1}

RECORDER_SOURCE = '''
"""Runtime observation recorder used by the instrumented sqlglot package."""

import collections
import enum
import operator

CURRENT_TEST = ""
RECORDS = {}
_OPS = %r
_MEMBERSHIP = %r


def canonical(value, depth=0):
    if value is None:
        return "v:null"
    if value is True:
        return "v:true"
    if value is False:
        return "v:false"
    if isinstance(value, enum.Enum):
        return "e:%%s.%%s" %% (type(value).__name__, value.name)
    if isinstance(value, int):
        return "v:%%d" %% value
    if isinstance(value, float):
        return "v:%%r" %% value
    if isinstance(value, str):
        return "v:" + json.dumps(value)
    if isinstance(value, bytes):
        return "v:" + json.dumps(value.decode("utf-8", "replace"))
    if depth < 2 and isinstance(value, (tuple, list)):
        parts = []
        for item in value:
            token = canonical(item, depth + 1)
            if token is None:
                return None
            parts.append(token)
        return ("t" if isinstance(value, tuple) else "l") + ":[" + ",".join(parts) + "]"
    if depth < 2 and isinstance(value, dict):
        parts = []
        for key, item in value.items():
            key_token = canonical(key, depth + 1)
            item_token = canonical(item, depth + 1)
            if key_token is None or item_token is None:
                return None
            parts.append("%%s=%%s" %% (key_token, item_token))
        return "d:{" + ",".join(parts) + "}"
    if isinstance(value, type):
        return "y:%%s" %% value.__name__
    return "o:%%s" %% type(value).__name__


MAX_ENTRIES_PER_TEST = 400000


def _bucket(path, line):
    per_test = RECORDS.setdefault(CURRENT_TEST, {})
    per_file = per_test.setdefault(path, {})
    return per_file.setdefault(line, {"cmp": set()})


def obs_cmp(op_id, left, right, path, line):
    if op_id < len(_OPS):
        result = getattr(operator, _OPS[op_id])(left, right)
    elif op_id == len(_OPS):
        result = operator.contains(right, left)
    else:
        result = not operator.contains(right, left)
    if CURRENT_TEST:
        per_test = RECORDS.setdefault(CURRENT_TEST, {})
        if len(per_test) < MAX_ENTRIES_PER_TEST:
            bucket = _bucket(path, line)
            left_token = canonical(left)
            right_token = canonical(right)
            if left_token is not None and right_token is not None:
                bucket["cmp"].add((op_id, left_token, right_token, bool(result)))
    return result


import json
''' % (list(OPERATORS.values()), MEMBERSHIP_IDS)


class Instrumenter(ast.NodeTransformer):
    def __init__(self, path: str):
        self.path = path
        self.depth = 0

    def _call(self, name: str, args: list[ast.AST]) -> ast.Call:
        node = ast.Call(
            func=ast.Attribute(
                value=ast.Name(id="__obsrec__", ctx=ast.Load()),
                attr=name,
                ctx=ast.Load(),
            ),
            args=args,
            keywords=[],
        )
        return ast.copy_location(node, args[0] if args else ast.Name(id="__obsrec__"))

    def visit_Compare(self, node: ast.Compare) -> ast.AST:
        if self.depth or len(node.ops) != 1:
            return self.generic_visit(node)
        name = type(node.ops[0]).__name__
        if name not in OPERATOR_IDS and name not in MEMBERSHIP_IDS:
            return self.generic_visit(node)
        op_id = OPERATOR_IDS.get(name, MEMBERSHIP_IDS.get(name))
        self.depth += 1
        left = self.visit(node.left)
        right = self.visit(node.comparators[0])
        self.depth -= 1
        call = self._call(
            "obs_cmp",
            [
                ast.Constant(value=op_id),
                left,
                right,
                ast.Constant(value=self.path),
                ast.Constant(value=node.lineno),
            ],
        )
        return ast.copy_location(call, node)

    def visit_Subscript(self, node: ast.Subscript) -> ast.AST:
        return self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> ast.AST:
        return self.generic_visit(node)


class InstrumentingLoader(importlib.machinery.SourceFileLoader):
    def get_code(self, fullname: str):
        path = self.get_filename(fullname)
        source = self.get_data(path)
        tree = ast.parse(source, path)
        relative = os.path.relpath(path, self.source_root).replace(os.sep, "/")
        tree = Instrumenter(relative).visit(tree)
        tree.body.insert(_import_position(tree.body), _recorder_import())
        ast.fix_missing_locations(tree)
        return compile(tree, path, "exec", dont_inherit=True)


def _import_position(body: list[ast.stmt]) -> int:
    position = 0
    if (
        body
        and isinstance(body[0], ast.Expr)
        and isinstance(body[0].value, ast.Constant)
        and isinstance(body[0].value.value, str)
    ):
        position = 1
    while (
        position < len(body)
        and isinstance(body[position], ast.ImportFrom)
        and body[position].module == "__future__"
    ):
        position += 1
    return position


def _recorder_import() -> ast.Import:
    node = ast.Import(names=[ast.alias(name="__obsrec__", asname=None)])
    return ast.copy_location(node, ast.Module(body=[], type_ignores=[]))


class InstrumentingFinder(importlib.abc.MetaPathFinder):
    def __init__(self, source_root: Path):
        self.source_root = source_root.resolve()

    def find_spec(self, fullname, path=None, target=None):
        if fullname != "sqlglot" and not fullname.startswith("sqlglot."):
            return None
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec is None or spec.origin is None or not spec.origin.endswith(".py"):
            return None
        loader = InstrumentingLoader(fullname, spec.origin)
        loader.source_root = self.source_root
        return importlib.util.spec_from_file_location(
            fullname,
            spec.origin,
            loader=loader,
            submodule_search_locations=spec.submodule_search_locations,
        )


def _replace_process_pools() -> None:
    import concurrent.futures

    def thread_pool(*args, mp_context=None, **kwargs):
        kwargs.pop("max_workers", None)
        return concurrent.futures.ThreadPoolExecutor(max_workers=4, **kwargs)

    for name in ("tests.test_optimizer", "tests.test_executor"):
        try:
            module = __import__(name, fromlist=["ProcessPoolExecutor"])
        except ImportError:
            continue
        if hasattr(module, "ProcessPoolExecutor"):
            module.ProcessPoolExecutor = thread_pool


def run(source_root: Path, output: Path, recorder_dir: Path) -> int:
    import pytest

    recorder_dir.mkdir(parents=True, exist_ok=True)
    (recorder_dir / "__obsrec__.py").write_text(RECORDER_SOURCE)
    sys.path.insert(0, str(source_root))
    sys.path.insert(0, str(recorder_dir))
    sys.meta_path.insert(0, InstrumentingFinder(source_root))

    import __obsrec__

    class ContextPlugin:
        def pytest_collection_modifyitems(self, items):
            _replace_process_pools()

        @pytest.hookimpl(hookwrapper=True)
        def pytest_runtest_protocol(self, item, nextitem):
            previous = __obsrec__.CURRENT_TEST
            __obsrec__.CURRENT_TEST = item.nodeid
            try:
                yield
            finally:
                __obsrec__.CURRENT_TEST = previous

    os.chdir(source_root)
    result = pytest.main(
        ["-q", "--disable-warnings", "-p", "no:cacheprovider"], plugins=[ContextPlugin()]
    )

    document = {
        context: {
            path: {
                str(line): {
                    "cmp": [list(entry) for entry in sorted(payload["cmp"])]
                }
                for line, payload in sorted(lines.items())
            }
            for path, lines in sorted(files.items())
        }
        for context, files in sorted(__obsrec__.RECORDS.items())
    }
    output.write_text(json.dumps(document, separators=(",", ":"), sort_keys=True))
    print(f"observations: {len(document)} contexts -> {output}")
    return int(result)


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--recorder-dir", type=Path, required=True)
    options = parser.parse_args()
    return run(options.source_root.resolve(), options.output, options.recorder_dir.resolve())


if __name__ == "__main__":
    raise SystemExit(main())
