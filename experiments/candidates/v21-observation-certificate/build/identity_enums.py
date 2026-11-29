"""Record which enum classes compare by identity.

The recorded observations keep enum members as ``e:Class.MEMBER``. Comparing
two such members with ``==`` is only the same as comparing them with ``is``
when the enum uses the default identity equality, so the certificate needs to
know which enums qualify.
"""

from __future__ import annotations

import argparse
import ast
import json
import zlib
from pathlib import Path


ENUM_BASES = {"Enum", "IntEnum", "StrEnum", "Flag", "IntFlag", "ReprEnum"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--map", type=Path, required=True)
    options = parser.parse_args()

    identity_enums: set[str] = set()
    for path in sorted((options.source_root / "sqlglot").rglob("*.py")):
        try:
            tree = ast.parse(path.read_bytes(), filename=str(path))
        except (OSError, SyntaxError, UnicodeDecodeError):
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue
            bases = [base.id for base in node.bases if isinstance(base, ast.Name)]
            if not bases or not any(base in ENUM_BASES for base in bases):
                continue
            defines_equality = any(
                isinstance(child, ast.FunctionDef) and child.name == "__eq__"
                for child in node.body
            )
            value_bases = [base for base in bases if base not in ENUM_BASES]
            if defines_equality or value_bases:
                continue
            identity_enums.add(node.name)

    document = json.loads(zlib.decompress(options.map.read_bytes()))
    document["identity_enums"] = sorted(identity_enums)
    options.map.write_bytes(zlib.compress(json.dumps(document, separators=(",", ":")).encode(), 9))
    print(f"identity enums: {sorted(identity_enums)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
