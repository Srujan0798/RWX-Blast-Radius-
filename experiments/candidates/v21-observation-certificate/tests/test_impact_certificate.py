import json
from pathlib import Path
import tempfile
import unittest
import zlib

from src.changeset import ChangeSet
from src.impact_certificate import evaluate_outcome
from src.input_validator import TestMetadata
from src.patch_parser import FileChange, FileOperation, Hunk


class OutcomeEvaluationTests(unittest.TestCase):
    def test_identity_and_equality_agree_for_enum_members(self):
        self.assertTrue(evaluate_outcome("Is", "e:Mode.UPPER", "e:Mode.UPPER"))
        self.assertTrue(evaluate_outcome("Eq", "e:Mode.UPPER", "e:Mode.UPPER"))
        self.assertFalse(evaluate_outcome("Is", "e:Mode.UPPER", "e:Mode.LOWER"))
        self.assertFalse(evaluate_outcome("Eq", "e:Mode.UPPER", "e:Mode.LOWER"))

    def test_none_comparisons(self):
        self.assertTrue(evaluate_outcome("Is", "v:null", "v:null"))
        self.assertTrue(evaluate_outcome("Eq", "v:null", "v:null"))
        self.assertFalse(evaluate_outcome("Is", "v:null", "o:Table"))
        self.assertFalse(evaluate_outcome("Is", "v:null", "v:23"))
        self.assertIsNone(evaluate_outcome("Eq", "o:Table", "v:null"))

    def test_ordering_of_numbers_and_tuples(self):
        self.assertTrue(evaluate_outcome("Lt", "v:23", "v:24"))
        self.assertTrue(evaluate_outcome("LtE", "v:23", "v:24"))
        self.assertTrue(evaluate_outcome("LtE", "t:[v:23,v:11]", "t:[v:23,v:12]"))
        self.assertFalse(evaluate_outcome("Lt", "t:[v:23,v:12]", "t:[v:23,v:12]"))

    def test_unknown_operands_are_refused(self):
        self.assertIsNone(evaluate_outcome("Eq", "o:Table", "o:Table"))
        self.assertIsNone(evaluate_outcome("Lt", "o:Table", "v:3"))
        self.assertIsNone(evaluate_outcome("Is", "v:23", "v:23"))


class CertificateEngineTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        (self.root / "sqlglot").mkdir()
        (self.root / "sqlglot" / "a.py").write_text(
            "class Mode:\n"
            "    UPPER = 1\n"
            "\n"
            "\n"
            "def check(mode, version):\n"
            "    if mode == Mode.UPPER:\n"
            "        return 1\n"
            "    return 0\n"
        )
        self.tests = [
            TestMetadata(number=10, id="tests/test_a.py::test_a", file="tests/test_a.py", seconds=1),
        ]
        self.map_path = self.root / "maps.json.z"
        self.observations = {
            "sqlglot/a.py": {
                "6": {
                    "sigs": [[0, "e:Mode.UPPER", "e:Mode.UPPER", True]],
                    "tests": [[0]],
                }
            }
        }
        self.document = {
            "source_commit": "eb11aec4be8cb2122afe713a4816662c3f0fb2fa",
            "test_ids": [test.id for test in self.tests],
            "files": {
                "sqlglot/a.py": {
                    "lines": [[6, [0]]],
                    "spans": [["check", 5, 6, 7, "function"]],
                    "functions": {"check": [0]},
                    "file": [0],
                }
            },
            "reverse_imports": {},
            "fixtures": {},
            "source_readers": {},
            "dialect_tests": {},
            "observations_index": {"sqlglot/a.py": "observations/sqlglot__a.py.json.z"},
        }
        self.observations_dir = self.root / "observations"
        self.observations_dir.mkdir()
        (self.observations_dir / "sqlglot__a.py.json.z").write_bytes(
            zlib.compress(json.dumps(self.observations["sqlglot/a.py"]).encode())
        )

    def tearDown(self):
        self.tempdir.cleanup()

    def engine(self):
        from src.impact_certificate import CertificateEngine, ObservationStore

        self.map_path.write_bytes(zlib.compress(json.dumps(self.document).encode()))
        store = ObservationStore(self.map_path)
        line_maps = {
            path: {int(line): indexes for line, indexes in item["lines"]}
            for path, item in self.document["files"].items()
        }
        return CertificateEngine(
            line_maps,
            self.document["test_ids"],
            store,
            self.root,
        )

    def changeset(self, lines):
        change = FileChange(
            path="sqlglot/a.py",
            operation=FileOperation.MODIFIED,
            hunks=[Hunk(
                old_start=6,
                old_count=1,
                new_start=6,
                new_count=max(1, len([line for line in lines if line.startswith("+")])),
                lines=lines,
            )],
        )
        return ChangeSet(
            commit_id="c1",
            changed_files=["sqlglot/a.py"],
            file_changes={"sqlglot/a.py": change},
            added_lines={"sqlglot/a.py": [6]},
            removed_lines={"sqlglot/a.py": [6]},
        )

    def analysis(self, changeset):
        from src.change_analysis import analyze_change
        from src.patch_parser import Patch

        patch = Patch(
            commit_id=changeset.commit_id,
            file_changes=[changeset.file_changes[path] for path in sorted(changeset.file_changes)],
        )
        return analyze_change(patch, self.root)

    def test_outcome_preserving_comparison_is_certified(self):
        changeset = self.changeset(["-    if mode == Mode.UPPER:", "+    if mode is Mode.UPPER:"])
        certificate = self.engine().certify(changeset, self.analysis(changeset))
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.kind, "comparison_outcome")

    def test_outcome_changing_comparison_is_refused(self):
        self.observations["sqlglot/a.py"]["6"]["sigs"] = [[0, "e:Mode.LOWER", "e:Mode.UPPER", False]]
        (self.observations_dir / "sqlglot__a.py.json.z").write_bytes(
            zlib.compress(json.dumps(self.observations["sqlglot/a.py"]).encode())
        )
        changeset = self.changeset(["-    if mode == Mode.UPPER:", "+    if mode != Mode.UPPER:"])
        self.assertIsNone(self.engine().certify(changeset, self.analysis(changeset)))

    def test_missing_observations_are_refused(self):
        (self.observations_dir / "sqlglot__a.py.json.z").write_bytes(zlib.compress(b"{}"))
        changeset = self.changeset(["-    if mode == Mode.UPPER:", "+    if mode is Mode.UPPER:"])
        self.assertIsNone(self.engine().certify(changeset, self.analysis(changeset)))

    def test_comment_only_change_is_certified(self):
        changeset = self.changeset(["-    if mode == Mode.UPPER:", "+    # note", "+    if mode == Mode.UPPER:"])
        certificate = self.engine().certify(changeset, self.analysis(changeset))
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.kind, "ast_identical")

    def test_never_executed_comparison_is_certified(self):
        self.document["files"]["sqlglot/a.py"]["lines"] = []
        (self.observations_dir / "sqlglot__a.py.json.z").write_bytes(zlib.compress(b"{}"))
        changeset = self.changeset(["-    if mode == Mode.UPPER:", "+    if mode is Mode.UPPER:"])
        certificate = self.engine().certify(changeset, self.analysis(changeset))
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.kind, "never_executed")


if __name__ == "__main__":
    unittest.main()
