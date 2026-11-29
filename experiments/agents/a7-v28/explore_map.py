"""Read-only exploration of v28 map structure for red-team planning."""
import json, zlib, sys
from pathlib import Path

CAND = Path("/Users/srujansai/Desktop/RWX - Blast Radius/experiments/candidates/v28-dialect-precision")
doc = json.loads(zlib.decompress((CAND / "maps/maps.json.z").read_bytes()))
print("KEYS:", sorted(doc.keys()))
for k in ("test_ids", "files", "reverse_imports", "fixtures", "source_readers",
          "dialect_tests", "ast_dialect_tests", "evidence_token_vocab",
          "evidence_func_tokens", "evidence_constant_refs"):
    v = doc.get(k)
    if isinstance(v, dict):
        print(f"{k}: dict len={len(v)} sample keys={list(v)[:8]}")
    elif isinstance(v, list):
        print(f"{k}: list len={len(v)} sample={v[:5]}")
    else:
        print(f"{k}: {type(v)} = {v}")

print("\n=== ast_dialect_tests stems (count) ===")
adt = doc.get("ast_dialect_tests", {})
for stem, tests in sorted(adt.items(), key=lambda kv: -len(kv[1])):
    print(f"  {stem:16s} {len(tests)}")

print("\n=== evidence_constant_refs names ===")
ecr = doc.get("evidence_constant_refs", {})
for name, refs in sorted(ecr.items()):
    print(f"  {name:28s} refs={len(refs)} sample={refs[:2]}")

print("\n=== evidence_token_vocab size / func_tokens coverage ===")
voc = doc.get("evidence_token_vocab", [])
ft = doc.get("evidence_func_tokens", [])
print("vocab", len(voc), "func_tokens len", len(ft), "test_ids len", len(doc.get("test_ids", [])))
