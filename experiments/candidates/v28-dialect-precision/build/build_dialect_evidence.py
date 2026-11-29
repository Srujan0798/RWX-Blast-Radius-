"""Build compact, source-derived AST-dialect evidence into the candidate map.

Reads the pinned sqlglot source (read-only) and maps/maps.json.z, then writes
maps/maps.json.z with three extra deterministic fields:

  evidence_token_vocab   sorted list of semantic tokens from dialect constant names
  evidence_func_tokens   test-id index -> sorted list of vocab token ids present in
                         that test function's source
  evidence_constant_refs constant name -> sorted [[path, line], ...] of source lines
                         that READ the constant (ast.Load)

No product code reads source files at runtime; the selector consults this map.
Usage: python3 build/build_dialect_evidence.py
"""

from __future__ import annotations

import ast
import json
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAND = HERE.parent
SOURCE = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
sys.path.insert(0, str(CAND))

from src.coverage_selector import _class_literal_constants, _name_tokens


def functions_by_name(tree: ast.AST, source: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name not in result:
            segment = ast.get_source_segment(source, node)
            if segment is not None:
                result[node.name] = segment.lower()
    return result


def main() -> None:
    map_path = CAND / "maps" / "maps.json.z"
    document = json.loads(zlib.decompress(map_path.read_bytes()))
    test_ids: list[str] = document["test_ids"]

    constant_names: set[str] = set()
    for directory in ("dialects", "parsers", "generators"):
        for path in (SOURCE / "sqlglot" / directory).glob("*.py"):
            try:
                tree = ast.parse(path.read_bytes(), filename=str(path))
            except (OSError, SyntaxError, UnicodeDecodeError):
                continue
            constant_names.update(key[-1] for key in _class_literal_constants(tree))

    vocab = sorted(_name_tokens(constant_names))
    token_id = {token: index for index, token in enumerate(vocab)}

    functions: dict[str, dict[str, str]] = {}
    for relative in {tid.split("::", 1)[0] for tid in test_ids}:
        path = SOURCE / relative
        try:
            source = path.read_text(errors="ignore")
            tree = ast.parse(source, filename=relative)
        except (OSError, SyntaxError, UnicodeDecodeError):
            continue
        functions[relative] = functions_by_name(tree, source)

    func_tokens: list[list[int]] = []
    for tid in test_ids:
        relative, _, tail = tid.partition("::")
        function = tail.split("::")[-1].split("[", 1)[0]
        haystack = functions.get(relative, {}).get(function, "")
        func_tokens.append(
            sorted(
                token_id[token]
                for token, index in token_id.items()
                if token in haystack
            )
        )

    refs: dict[str, set[tuple[str, int]]] = {name: set() for name in constant_names}
    source_files = []
    for path in SOURCE.rglob("*.py"):
        relative = path.relative_to(SOURCE).as_posix()
        if relative.startswith("tests/") or "__pycache__" in relative:
            continue
        source_files.append((relative, path))
    source_files.sort()
    for relative, path in source_files:
        try:
            tree = ast.parse(path.read_bytes(), filename=relative)
        except (OSError, SyntaxError, UnicodeDecodeError):
            continue
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Attribute, ast.Name)):
                continue
            if not isinstance(node.ctx, ast.Load):
                continue
            if isinstance(node, ast.Attribute) and node.attr in refs:
                refs[node.attr].add((relative, node.lineno))
            elif isinstance(node, ast.Name) and node.id in refs:
                refs[node.id].add((relative, node.lineno))
    evidence_refs = {
        name: [[path, line] for path, line in sorted(locations)]
        for name, locations in sorted(refs.items())
    }

    document["evidence_token_vocab"] = vocab
    document["evidence_func_tokens"] = func_tokens
    document["evidence_constant_refs"] = evidence_refs

    map_path.write_bytes(zlib.compress(json.dumps(document, separators=(",", ":")).encode()))
    print(
        f"wrote evidence: vocab={len(vocab)} tests={len(func_tokens)} "
        f"constants={len(evidence_refs)} map_bytes={map_path.stat().st_size}"
    )


if __name__ == "__main__":
    main()
