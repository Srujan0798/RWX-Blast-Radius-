"""MODULE — Impact certificates.

A coverage map says which test executed which line. It cannot say whether a
change can change what a test observes. This module closes that gap with
certificates: a certificate is a machine-checked proof that a source change
cannot change the outcome of any test in the corpus, so the safe selection for
such a change is the empty set.

Three certificates are implemented here, each one refusing whenever its
preconditions do not hold:

``ast_identical``
    The pre-image and post-image of the file have identical ASTs. Comments,
    formatting and blank lines are the only possible differences, and Python
    gives them no runtime meaning.

``never_executed``
    The changed statement is a comparison inside a function, and no test ever
    executed that line. A comparison that never runs cannot steer a test.

``comparison_outcome``
    The change only rewrites a comparison, and for every test that executed
    it the comparison keeps the same outcome. The operand values come from
    the recorded observations of the pinned corpus, so the proof is about the
    values the tests actually saw, not about a guess.

The observations are produced at build time by ``build/collect_observations.py``
and shipped per source file, so the runtime only loads the files a change
actually touches.
"""

from __future__ import annotations

import ast
import json
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any


SINGLETON_TOKENS = {"v:null", "v:true", "v:false"}

OPERATOR_NAMES = ["Eq", "NotEq", "Lt", "LtE", "Gt", "GtE", "Is", "IsNot", "In", "NotIn"]


@dataclass
class Certificate:
    kind: str
    detail: dict[str, Any]


def _token_value(token: str) -> Any:
    if token == "v:null":
        return None
    if token == "v:true":
        return True
    if token == "v:false":
        return False
    if token.startswith("v:"):
        body = token[2:]
        try:
            return json.loads(body)
        except (ValueError, TypeError):
            return None
    if token.startswith("t:[") and token.endswith("]"):
        inner = token[3:-1]
        if not inner:
            return ()
        return tuple(_token_value(part) for part in _split_tokens(inner))
    if token.startswith("l:[") and token.endswith("]"):
        inner = token[3:-1]
        if not inner:
            return []
        return [_token_value(part) for part in _split_tokens(inner)]
    return None


def _split_tokens(text: str) -> list[str]:
    parts: list[str] = []
    depth = 0
    current: list[str] = []
    in_string = False
    escaped = False
    for character in text:
        if in_string:
            current.append(character)
            if escaped:
                escaped = False
            elif character == "\\":
                escaped = True
            elif character == '"':
                in_string = False
            continue
        if character == '"':
            in_string = True
            current.append(character)
            continue
        if character in "([{":
            depth += 1
        elif character in ")]}":
            depth -= 1
        if character == "," and depth == 0:
            parts.append("".join(current))
            current = []
            continue
        current.append(character)
    if current:
        parts.append("".join(current))
    return parts


def _is_none_token(token: str) -> bool:
    return token == "v:null"


def _is_provably_not_none(token: str) -> bool:
    if token.startswith("o:"):
        return True
    if token.startswith("e:"):
        return True
    if token.startswith("y:"):
        return True
    if token.startswith("v:"):
        return token != "v:null"
    if token.startswith("t:[") or token.startswith("l:[") or token.startswith("d:{") :
        return True
    return False


def _is_opaque(token: str) -> bool:
    return token.startswith("o:")


def _is_singleton(token: str) -> bool:
    if token in SINGLETON_TOKENS:
        return True
    return token.startswith("e:") and "!" not in token


def _numeric(token: str) -> float | int | None:
    if not token.startswith("v:"):
        return None
    body = token[2:]
    try:
        return int(body)
    except ValueError:
        pass
    try:
        return float(body)
    except ValueError:
        return None


def _string(token: str) -> str | None:
    if not token.startswith("v:"):
        return None
    try:
        value = json.loads(token[2:])
    except (ValueError, TypeError):
        return None
    return value if isinstance(value, str) else None


def evaluate_outcome(operator_name: str, left: str, right: str) -> bool | None:
    """Evaluate a comparison outcome from canonical operand tokens.

    ``None`` means the tokens do not determine the outcome, in which case the
    caller must refuse the certificate instead of assuming.
    """

    if operator_name == "Eq":
        return _equality(left, right)
    if operator_name == "NotEq":
        outcome = _equality(left, right)
        return None if outcome is None else not outcome
    if operator_name == "Is":
        return _identity(left, right)
    if operator_name == "IsNot":
        outcome = _identity(left, right)
        return None if outcome is None else not outcome
    if operator_name in {"Lt", "LtE", "Gt", "GtE"}:
        return _ordering(operator_name, left, right)
    if operator_name in {"In", "NotIn"}:
        outcome = _membership(left, right)
        return None if outcome is None else (outcome if operator_name == "In" else not outcome)
    return None


def _equality(left: str, right: str) -> bool | None:
    if _is_opaque(left) or _is_opaque(right):
        return None
    if _is_none_token(left) or _is_none_token(right):
        if _is_none_token(left) and _is_none_token(right):
            return True
        other = right if _is_none_token(left) else left
        if _is_provably_not_none(other):
            return False
        return None
    if "!" in left or "!" in right:
        return None
    if left == right:
        return True
    left_number = _numeric(left)
    right_number = _numeric(right)
    if left_number is not None and right_number is not None:
        return left_number == right_number
    left_string = _string(left)
    right_string = _string(right)
    if left_string is not None and right_string is not None:
        return left_string == right_string
    return None


def _identity(left: str, right: str) -> bool | None:
    if left == right and _is_singleton(left):
        return True
    if _is_none_token(left) and _is_none_token(right):
        return True
    if _is_none_token(left) or _is_none_token(right):
        other = right if _is_none_token(left) else left
        if _is_provably_not_none(other):
            return False
        return None
    return None


def _ordering(operator_name: str, left: str, right: str) -> bool | None:
    left_number = _numeric(left)
    right_number = _numeric(right)
    if left_number is not None and right_number is not None:
        if operator_name == "Lt":
            return left_number < right_number
        if operator_name == "LtE":
            return left_number <= right_number
        if operator_name == "Gt":
            return left_number > right_number
        return left_number >= right_number
    left_string = _string(left)
    right_string = _string(right)
    if left_string is not None and right_string is not None:
        if operator_name == "Lt":
            return left_string < right_string
        if operator_name == "LtE":
            return left_string <= right_string
        if operator_name == "Gt":
            return left_string > right_string
        return left_string >= right_string
    left_tuple = _token_value(left) if left.startswith("t:[") else None
    right_tuple = _token_value(right) if right.startswith("t:[") else None
    if isinstance(left_tuple, tuple) and isinstance(right_tuple, tuple):
        return _tuple_ordering(operator_name, left_tuple, right_tuple)
    return None


def _tuple_ordering(
    operator_name: str,
    left_tuple: tuple,
    right_tuple: tuple,
) -> bool | None:
    """Lexicographic ordering over fully observed numeric tuples.

    Mirrors CPython tuple comparison: the first pair of elements that differs
    decides the result (through the operator's strict direction), and when one
    tuple is a prefix of the other the shorter one sorts first. Lengths may
    differ — ``(23, 8, 0) < (23, 12)`` is decided by the second element, not by
    a length precondition. Any element that is unknown (unparseable, opaque)
    or non-numeric makes the outcome unprovable, so the caller must refuse.
    """

    shared = min(len(left_tuple), len(right_tuple))
    for index in range(shared):
        left_item = left_tuple[index]
        right_item = right_tuple[index]
        if left_item is None or right_item is None:
            return None
        if not isinstance(left_item, (int, float)) or not isinstance(right_item, (int, float)):
            return None
        if left_item == right_item:
            continue
        if operator_name in {"Lt", "LtE"}:
            return bool(left_item < right_item)
        return bool(left_item > right_item)
    if operator_name == "Lt":
        return len(left_tuple) < len(right_tuple)
    if operator_name == "LtE":
        return len(left_tuple) <= len(right_tuple)
    if operator_name == "Gt":
        return len(left_tuple) > len(right_tuple)
    return len(left_tuple) >= len(right_tuple)


def _membership(left: str, right: str) -> bool | None:
    if right.startswith("t:[") or right.startswith("l:["):
        container = _token_value(right)
        if container is None:
            return None
        for item in container:
            if item is None:
                return None
            outcome = _equality(left, item if isinstance(item, str) else f"v:{item}")
            if outcome is None:
                return None
            if outcome:
                return True
        return False
    return None


class ObservationStore:
    """Per source file observation payloads, loaded on demand."""

    def __init__(self, map_path: Path):
        self.map_path = map_path
        self.index: dict[str, str] = {}
        self.cache: dict[str, dict[str, Any]] = {}
        document = json.loads(zlib.decompress(map_path.read_bytes()))
        self.index = document.get("observations_index", {})

    def for_file(self, path: str) -> dict[str, Any]:
        if path in self.cache:
            return self.cache[path]
        relative = self.index.get(path)
        payload: dict[str, Any] = {}
        if relative:
            target = self.map_path.parent / relative
            if target.exists():
                payload = json.loads(zlib.decompress(target.read_bytes()))
        self.cache[path] = payload
        return payload


class CertificateEngine:
    def __init__(
        self,
        line_maps: dict[str, dict[int, list[int]]],
        test_ids: list[str],
        observations: ObservationStore,
        source_root: Path | None = None,
    ):
        self.line_maps = line_maps
        self.test_ids = test_ids
        self.observations = observations
        self.source_root = source_root

    def certify(self, changeset, analysis) -> Certificate | None:
        paths = sorted(changeset.get_all_changed_paths())
        if not paths:
            return None
        analyses_by_path = {item.path: item for item in analysis.file_analyses}
        details: list[dict[str, Any]] = []
        kinds: set[str] = set()
        for path in paths:
            if not path.endswith(".py"):
                return None
            item = analyses_by_path.get(path)
            if item is None or item.pre_ast is None or item.post_ast is None:
                return None
            result = self._certify_file(path, changeset, item)
            if result is None:
                return None
            kinds.add(result.kind)
            details.append(result.detail)
        if len(kinds) != 1:
            return None
        return Certificate(kind=next(iter(kinds)), detail={"files": details})

    def _certify_file(self, path: str, changeset, item) -> Certificate | None:
        if item.ast_identical:
            return Certificate(
                kind="ast_identical",
                detail={"path": path, "reason": "pre and post ASTs are identical"},
            )
        changed_lines = self._changed_lines(changeset, path)
        if not changed_lines:
            return None
        if len(changed_lines) != 1:
            return None
        line = next(iter(changed_lines))
        pre_comparisons = self._comparisons_at(item.pre_ast, line)
        post_comparisons = self._comparisons_at(item.post_ast, line)
        if len(pre_comparisons) != 1 or len(post_comparisons) != 1:
            return None
        pre_compare = pre_comparisons[0]
        post_compare = post_comparisons[0]
        if not self._change_is_confined(item.pre_ast, item.post_ast, pre_compare, post_compare):
            return None
        if not self.line_maps.get(path, {}).get(line, []):
            return self._certify_never_executed(path, item, line, pre_compare, post_compare)
        return self._certify_comparison_outcome(path, item, line, pre_compare, post_compare)

    def _changed_lines(self, changeset, path: str) -> set[int]:
        change = changeset.file_changes.get(path)
        if change is None:
            return set()
        lines: set[int] = set()
        for hunk in change.hunks:
            old_line = hunk.old_start
            for raw_line in hunk.lines:
                if raw_line.startswith("-"):
                    lines.add(old_line)
                    old_line += 1
                elif raw_line.startswith("+"):
                    continue
                else:
                    old_line += 1
        return lines

    @staticmethod
    def _comparisons_at(tree: ast.AST, line: int) -> list[ast.Compare]:
        found = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Compare) and node.lineno == line:
                found.append(node)
        return found

    @staticmethod
    def _change_is_confined(
        pre_ast: ast.AST,
        post_ast: ast.AST,
        pre_compare: ast.Compare,
        post_compare: ast.Compare,
    ) -> bool:
        pre_dump = ast.dump(_blank_compare(pre_ast, pre_compare))
        post_dump = ast.dump(_blank_compare(post_ast, post_compare))
        return pre_dump == post_dump

    def _certify_never_executed(
        self,
        path: str,
        item,
        line: int,
        pre_compare: ast.Compare,
        post_compare: ast.Compare,
    ) -> Certificate | None:
        if not self._inside_function(item.pre_ast, line):
            return None
        statement = self._statement_at(item.pre_ast, line)
        post_statement = self._statement_at(item.post_ast, line)
        if statement is None or post_statement is None:
            return None
        if not isinstance(statement, ast.If) or not isinstance(post_statement, ast.If):
            return None
        if statement.test is not pre_compare or post_statement.test is not post_compare:
            return None
        if len(statement.test.ops) != 1:
            return None
        return Certificate(
            kind="never_executed",
            detail={
                "path": path,
                "line": line,
                "reason": "the comparison never executed in any test",
            },
        )

    def _certify_comparison_outcome(
        self,
        path: str,
        item,
        line: int,
        pre_compare: ast.Compare,
        post_compare: ast.Compare,
    ) -> Certificate | None:
        if len(pre_compare.ops) != 1 or len(post_compare.ops) != 1:
            return None
        pre_operator = type(pre_compare.ops[0]).__name__
        post_operator = type(post_compare.ops[0]).__name__
        if pre_operator not in {"Eq", "NotEq", "Lt", "LtE", "Gt", "GtE", "Is", "IsNot"}:
            return None
        if post_operator not in {"Eq", "NotEq", "Lt", "LtE", "Gt", "GtE", "Is", "IsNot"}:
            return None
        operands_pre = [pre_compare.left, *pre_compare.comparators]
        operands_post = [post_compare.left, *post_compare.comparators]
        if len(operands_pre) != len(operands_post):
            return None
        replacements: list[str | None] = []
        for pre_operand, post_operand in zip(operands_pre, operands_post):
            if ast.dump(pre_operand) == ast.dump(post_operand):
                replacements.append(None)
                continue
            if isinstance(pre_operand, ast.Constant) and isinstance(post_operand, ast.Constant):
                token = _constant_token(post_operand.value)
                if token is None:
                    return None
                replacements.append(token)
                continue
            return None
        coverage = set(self.line_maps.get(path, {}).get(line, []))
        payload = self.observations.for_file(path)
        per_line = payload.get(str(line), {})
        signatures = per_line.get("sigs", [])
        test_groups = per_line.get("tests", [])
        if not signatures or len(signatures) != len(test_groups):
            return None
        observed_tests: set[int] = set()
        checked = 0
        for signature, tests in zip(signatures, test_groups):
            op_id, left_token, right_token, outcome = signature
            if not isinstance(outcome, bool):
                return None
            if op_id < len(OPERATOR_NAMES) and OPERATOR_NAMES[op_id] != pre_operator:
                return None
            new_left = replacements[0] if replacements[0] is not None else left_token
            if len(replacements) > 1:
                new_right = replacements[1] if replacements[1] is not None else right_token
            else:
                new_right = right_token
            new_outcome = evaluate_outcome(post_operator, new_left, new_right)
            if new_outcome is None:
                return None
            if new_outcome != outcome:
                return None
            observed_tests.update(int(index) for index in tests)
            checked += 1
        if not checked:
            return None
        if coverage and not coverage.issubset(observed_tests):
            return None
        return Certificate(
            kind="comparison_outcome",
            detail={
                "path": path,
                "line": line,
                "operator": f"{pre_operator}->{post_operator}",
                "observations": checked,
                "tests": len(observed_tests),
                "reason": "every observed comparison keeps its outcome",
            },
        )

    @staticmethod
    def _inside_function(tree: ast.AST, line: int) -> bool:
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for statement in node.body:
                    for child in ast.walk(statement):
                        if getattr(child, "lineno", None) == line:
                            return True
        return False

    @staticmethod
    def _statement_at(tree: ast.AST, line: int) -> ast.stmt | None:
        best: ast.stmt | None = None
        for node in ast.walk(tree):
            if isinstance(node, ast.stmt) and getattr(node, "lineno", None) == line:
                if best is None or node.lineno >= best.lineno:
                    if isinstance(node, (ast.If, ast.While, ast.Assign, ast.AnnAssign, ast.Return, ast.Expr)):
                        best = node
        return best


def _constant_token(value: Any) -> str | None:
    if value is None:
        return "v:null"
    if value is True:
        return "v:true"
    if value is False:
        return "v:false"
    if isinstance(value, int):
        return f"v:{value}"
    if isinstance(value, float):
        return f"v:{value!r}"
    if isinstance(value, str):
        return "v:" + json.dumps(value)
    return None


class _BlankTransformer(ast.NodeTransformer):
    def __init__(self, lineno: int, col_offset: int):
        self.lineno = lineno
        self.col_offset = col_offset

    def visit_Compare(self, node: ast.Compare) -> ast.AST:
        if node.lineno == self.lineno and node.col_offset == self.col_offset:
            return ast.copy_location(ast.Constant(value=True), node)
        return self.generic_visit(node)


def _blank_compare(tree: ast.AST, target: ast.Compare) -> ast.AST:
    import copy

    clone = copy.deepcopy(tree)
    return _BlankTransformer(target.lineno, target.col_offset).visit(clone)
