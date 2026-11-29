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

    def test_ordering_of_numbers_and_strings(self):
        self.assertTrue(evaluate_outcome("Lt", "v:23", "v:24"))
        self.assertTrue(evaluate_outcome("LtE", "v:23", "v:24"))
        self.assertTrue(evaluate_outcome("Lt", 'v:"abc"', 'v:"abd"'))
        self.assertFalse(evaluate_outcome("LtE", 'v:"abd"', 'v:"abc"'))

    def test_unknown_operands_are_refused(self):
        self.assertIsNone(evaluate_outcome("Eq", "o:Table", "o:Table"))
        self.assertIsNone(evaluate_outcome("Lt", "o:Table", "v:3"))
        self.assertIsNone(evaluate_outcome("Is", "v:23", "v:23"))


class LexicographicTupleOrderingTests(unittest.TestCase):
    def test_shorter_tuple_decided_by_first_differing_element(self):
        # (23, 8, 0) < (23, 12) is True: the second element decides even
        # though the left tuple is longer. The old all-pairs check refused
        # this pair because the lengths differ.
        self.assertTrue(evaluate_outcome("Lt", "t:[v:23,v:8,v:0]", "t:[v:23,v:12]"))
        self.assertTrue(evaluate_outcome("LtE", "t:[v:23,v:8,v:0]", "t:[v:23,v:12]"))
        self.assertFalse(evaluate_outcome("Gt", "t:[v:23,v:8,v:0]", "t:[v:23,v:12]"))
        self.assertFalse(evaluate_outcome("GtE", "t:[v:23,v:8,v:0]", "t:[v:23,v:12]"))

    def test_equality_boundary_for_lte(self):
        # (23, 12) <= (23, 12) is True because the tuples are equal; the
        # strict < is False at the same boundary.
        self.assertTrue(evaluate_outcome("LtE", "t:[v:23,v:12]", "t:[v:23,v:12]"))
        self.assertFalse(evaluate_outcome("Lt", "t:[v:23,v:12]", "t:[v:23,v:12]"))
        # A strict prefix sorts before the longer tuple under <= and <.
        self.assertTrue(evaluate_outcome("LtE", "t:[v:23]", "t:[v:23,v:12]"))
        self.assertTrue(evaluate_outcome("Lt", "t:[v:23]", "t:[v:23,v:12]"))
        # ...and the longer tuple does not sort before its prefix.
        self.assertFalse(evaluate_outcome("LtE", "t:[v:23,v:12,v:0]", "t:[v:23,v:12]"))
        self.assertFalse(evaluate_outcome("Lt", "t:[v:23,v:12,v:0]", "t:[v:23,v:12]"))

    def test_greater_than(self):
        self.assertTrue(evaluate_outcome("Gt", "t:[v:24,v:1,v:0]", "t:[v:23,v:12]"))
        self.assertTrue(evaluate_outcome("GtE", "t:[v:24,v:1,v:0]", "t:[v:23,v:12]"))
        self.assertFalse(evaluate_outcome("Gt", "t:[v:23,v:12]", "t:[v:24,v:1,v:0]"))
        self.assertTrue(evaluate_outcome("Gt", "t:[v:23,v:12]", "t:[v:23,v:8,v:0]"))
        self.assertTrue(evaluate_outcome("GtE", "t:[v:23,v:12]", "t:[v:23,v:12]"))

    def test_first_differing_element_decides_late_elements_ignored(self):
        # The old all-pairs semantics returned False here because the first
        # pair does not satisfy <; lexicographic comparison decides at the
        # first differing pair and never reaches the rest.
        self.assertTrue(evaluate_outcome("Lt", "t:[v:23,v:12,v:5]", "t:[v:23,v:12,v:9]"))
        self.assertFalse(evaluate_outcome("LtE", "t:[v:23,v:12,v:9]", "t:[v:23,v:12,v:5]"))

    def test_mixed_int_and_float_shared_elements_compare_equal(self):
        self.assertTrue(evaluate_outcome("LtE", "t:[v:23,v:8.0]", "t:[v:23,v:8]"))
        self.assertFalse(evaluate_outcome("Lt", "t:[v:23,v:8.0]", "t:[v:23,v:8]"))

    def test_mismatched_tuple_against_scalar_is_refused(self):
        self.assertIsNone(evaluate_outcome("Lt", "t:[v:23]", "v:23"))
        self.assertIsNone(evaluate_outcome("Lt", "v:23", "t:[v:23]"))

    def test_non_numeric_elements_are_refused(self):
        self.assertIsNone(evaluate_outcome("Lt", 't:[v:23,v:"a"]', "t:[v:23,v:12]"))
        self.assertIsNone(evaluate_outcome("LtE", 't:[v:23,v:12]', 't:[v:23,v:"a"]'))

    def test_unknown_or_opaque_elements_are_refused(self):
        self.assertIsNone(evaluate_outcome("Lt", "t:[v:23,o:Table]", "t:[v:23,v:12]"))
        self.assertIsNone(evaluate_outcome("LtE", "t:[v:23,v:x]", "t:[v:23,v:12]"))

    def test_list_tokens_are_not_tuple_comparisons(self):
        self.assertIsNone(evaluate_outcome("Lt", "l:[v:23,v:8]", "t:[v:23,v:12]"))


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
        (self.root / "sqlglot" / "b.py").write_text(
            "def pick(version):\n"
            "    if version < (23, 12):\n"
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
            },
            "sqlglot/b.py": {
                "2": {
                    "sigs": [[2, "t:[v:23,v:8,v:0]", "t:[v:23,v:12]", True]],
                    "tests": [[0]],
                }
            },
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
                },
                "sqlglot/b.py": {
                    "lines": [[2, [0]]],
                    "spans": [["pick", 1, 2, 3, "function"]],
                    "functions": {"pick": [0]},
                    "file": [0],
                },
            },
            "reverse_imports": {},
            "fixtures": {},
            "source_readers": {},
            "dialect_tests": {},
            "observations_index": {
                "sqlglot/a.py": "observations/sqlglot__a.py.json.z",
                "sqlglot/b.py": "observations/sqlglot__b.py.json.z",
            },
        }
        self.observations_dir = self.root / "observations"
        self.observations_dir.mkdir()
        for path, payload in self.observations.items():
            name = path.replace("/", "__") + ".json.z"
            (self.observations_dir / name).write_bytes(
                zlib.compress(json.dumps(payload).encode())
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

    def changeset(self, path, lines, old_start):
        change = FileChange(
            path=path,
            operation=FileOperation.MODIFIED,
            hunks=[Hunk(
                old_start=old_start,
                old_count=1,
                new_start=old_start,
                new_count=max(1, len([line for line in lines if line.startswith("+")])),
                lines=lines,
            )],
        )
        return ChangeSet(
            commit_id="c1",
            changed_files=[path],
            file_changes={path: change},
            added_lines={path: [old_start]},
            removed_lines={path: [old_start]},
        )

    def analysis(self, changeset):
        from src.change_analysis import analyze_change
        from src.patch_parser import Patch

        patch = Patch(
            commit_id=changeset.commit_id,
            file_changes=[changeset.file_changes[path] for path in sorted(changeset.file_changes)],
        )
        return analyze_change(patch, self.root)

    def rewrite_payload(self, path, payload):
        name = path.replace("/", "__") + ".json.z"
        (self.observations_dir / name).write_bytes(zlib.compress(json.dumps(payload).encode()))

    def test_outcome_preserving_comparison_is_certified(self):
        changeset = self.changeset(
            "sqlglot/a.py", ["-    if mode == Mode.UPPER:", "+    if mode is Mode.UPPER:"], 6
        )
        certificate = self.engine().certify(changeset, self.analysis(changeset))
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.kind, "comparison_outcome")

    def test_tuple_comparison_widening_operator_is_certified(self):
        # < (23, 12) rewritten to <= (23, 12) keeps every recorded outcome
        # because no observed version equals (23, 12) exactly; the observed
        # (23, 8, 0) is a three-tuple and requires lexicographic semantics.
        changeset = self.changeset(
            "sqlglot/b.py", ["-    if version < (23, 12):", "+    if version <= (23, 12):"], 2
        )
        certificate = self.engine().certify(changeset, self.analysis(changeset))
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.kind, "comparison_outcome")

    def test_tuple_comparison_with_changed_outcome_is_refused(self):
        # An observed version of exactly (23, 12) flips False under < to
        # True under <=, so the certificate must refuse.
        self.rewrite_payload(
            "sqlglot/b.py",
            {"2": {"sigs": [[2, "t:[v:23,v:12]", "t:[v:23,v:12]", False]], "tests": [[0]]}},
        )
        changeset = self.changeset(
            "sqlglot/b.py", ["-    if version < (23, 12):", "+    if version <= (23, 12):"], 2
        )
        self.assertIsNone(self.engine().certify(changeset, self.analysis(changeset)))

    def test_tuple_comparison_without_observed_coverage_is_refused(self):
        self.rewrite_payload("sqlglot/b.py", {})
        changeset = self.changeset(
            "sqlglot/b.py", ["-    if version < (23, 12):", "+    if version <= (23, 12):"], 2
        )
        self.assertIsNone(self.engine().certify(changeset, self.analysis(changeset)))

    def test_outcome_changing_comparison_is_refused(self):
        self.rewrite_payload(
            "sqlglot/a.py",
            {"6": {"sigs": [[0, "e:Mode.LOWER", "e:Mode.UPPER", False]], "tests": [[0]]}},
        )
        changeset = self.changeset(
            "sqlglot/a.py", ["-    if mode == Mode.UPPER:", "+    if mode != Mode.UPPER:"], 6
        )
        self.assertIsNone(self.engine().certify(changeset, self.analysis(changeset)))

    def test_missing_observations_are_refused(self):
        self.rewrite_payload("sqlglot/a.py", {})
        changeset = self.changeset(
            "sqlglot/a.py", ["-    if mode == Mode.UPPER:", "+    if mode is Mode.UPPER:"], 6
        )
        self.assertIsNone(self.engine().certify(changeset, self.analysis(changeset)))

    def test_comment_only_change_is_certified(self):
        changeset = self.changeset(
            "sqlglot/a.py",
            ["-    if mode == Mode.UPPER:", "+    # note", "+    if mode == Mode.UPPER:"],
            6,
        )
        certificate = self.engine().certify(changeset, self.analysis(changeset))
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.kind, "ast_identical")

    def test_never_executed_comparison_is_certified(self):
        self.document["files"]["sqlglot/a.py"]["lines"] = []
        self.rewrite_payload("sqlglot/a.py", {})
        changeset = self.changeset(
            "sqlglot/a.py", ["-    if mode == Mode.UPPER:", "+    if mode is Mode.UPPER:"], 6
        )
        certificate = self.engine().certify(changeset, self.analysis(changeset))
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.kind, "never_executed")


if __name__ == "__main__":
    unittest.main()
