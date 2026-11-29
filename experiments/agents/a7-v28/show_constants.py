"""Show exact class-level constant definitions for chosen stems to design mutations."""
import ast, json, sys, zlib
from pathlib import Path

SRC = Path("/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot")
CAND = Path("/Users/srujansai/Desktop/RWX - Blast Radius/experiments/candidates/v28-dialect-precision")
sys.path.insert(0, str(CAND))
for n in list(sys.modules):
    if n == "src" or n.startswith("src."):
        del sys.modules[n]
from src.coverage_selector import _class_literal_constants

doc = json.loads(zlib.decompress((CAND / "maps/maps.json.z").read_bytes()))
adt = doc["ast_dialect_tests"]
ecr = doc["evidence_constant_refs"]

WANT = {"duckdb", "snowflake", "bigquery", "postgres", "presto", "mysql", "tsql", "hive", "spark", "clickhouse", "oracle", "trino"}
for part in ("dialects", "parsers", "generators"):
    d = SRC / "sqlglot" / part
    for p in sorted(d.glob("*.py")):
        stem = p.stem
        if stem not in WANT or not adt.get(stem):
            continue
        tree = ast.parse(p.read_text())
        consts = _class_literal_constants(tree)
        lines = p.read_text().splitlines()
        interesting = []
        for key, dumped in consts.items():
            name = key[-1]
            # find source line
            for ln, text in enumerate(lines, 1):
                if text.strip().startswith(name + " ") and "=" in text:
                    interesting.append((ln, name, text.strip()[:90]))
                    break
        print(f"\n### {part}/{p.name}  ast_dialect_tests={len(adt[stem])}")
        for ln, name, text in interesting[:40]:
            print(f"  L{ln:5} {text}")
