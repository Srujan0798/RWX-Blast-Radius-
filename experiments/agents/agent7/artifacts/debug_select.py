import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, "/app")

from src.input_validator import InputValidator
from src.patch_parser import parse_all_patches
from src.changeset import build_all_changesets
from src.coverage_selector import CoverageSelector

D = Path("/data")
D.mkdir(exist_ok=True)
shutil.copy("/artifacts/tests.json", D / "tests.json")
commits = D / "commits"
shutil.rmtree(commits, ignore_errors=True)
commits.mkdir(parents=True)

mid = sys.argv[1]
shutil.copy(f"/artifacts/patches/{mid}.patch", commits / f"{mid}.patch")

validator = InputValidator()
result = validator.validate_all()
patches = parse_all_patches(commits)
changesets = build_all_changesets(patches)
selector = CoverageSelector(validator.tests, Path("/app/maps/maps.json.z"))
cs = changesets[mid]
decision = selector.select_tests(cs)
print("commit", mid)
print("parse_status", cs.parse_status)
print("parse_errors", cs.parse_errors)
print("parse_warnings", cs.parse_warnings)
print("changed_paths", cs.get_all_changed_paths())
print("analysis_status", decision.analysis_status)
print("fallback_level", decision.fallback_level)
print("uncertainty_level", decision.uncertainty_level)
print("selected_count", len(decision.selected_test_numbers))
print("total_tests", len(validator.tests))
