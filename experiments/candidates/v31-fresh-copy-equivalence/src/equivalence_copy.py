from __future__ import annotations

import ast
import copy


_ALIAS = "sqlglot.expressions.alias_"
_TABLE = "sqlglot.expressions.table_"


def _imports(tree: ast.AST) -> dict[str, str]:
    names: dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.level == 0:
            for alias in node.names:
                names[alias.asname or alias.name] = f"{node.module}.{alias.name}"
        elif isinstance(node, ast.Import):
            for alias in node.names:
                names[alias.asname or alias.name.split(".")[0]] = alias.name
    return names


def _qualified_name(node: ast.AST, imports: dict[str, str]) -> str | None:
    if isinstance(node, ast.Name):
        return imports.get(node.id)
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
        owner = imports.get(node.value.id)
        return f"{owner}.{node.attr}" if owner else None
    return None


def _calls(tree: ast.AST) -> dict[tuple[int, int], ast.Call]:
    return {
        (node.lineno, node.col_offset): node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
    }


def _copy_keyword(node: ast.Call) -> ast.keyword | None:
    return next((keyword for keyword in node.keywords if keyword.arg == "copy"), None)


def _normalized(tree: ast.AST) -> str:
    clone = copy.deepcopy(tree)
    for node in ast.walk(clone):
        if isinstance(node, ast.Call):
            keyword = _copy_keyword(node)
            if keyword is not None and isinstance(keyword.value, ast.Constant):
                if isinstance(keyword.value.value, bool):
                    keyword.value.value = True
    return ast.dump(clone, include_attributes=False)


def prove_fresh_copy_equivalent(path: str, pre_source: str, post_source: str) -> bool:
    try:
        pre_tree = ast.parse(pre_source, filename=path)
        post_tree = ast.parse(post_source, filename=path)
    except SyntaxError:
        return False

    pre_calls = _calls(pre_tree)
    post_calls = _calls(post_tree)
    if pre_calls.keys() != post_calls.keys() or _normalized(pre_tree) != _normalized(post_tree):
        return False

    changed: list[tuple[ast.Call, ast.Call]] = []
    for key, pre_call in pre_calls.items():
        post_call = post_calls[key]
        pre_keyword = _copy_keyword(pre_call)
        post_keyword = _copy_keyword(post_call)
        if pre_keyword is None or post_keyword is None:
            continue
        if not (
            isinstance(pre_keyword.value, ast.Constant)
            and isinstance(post_keyword.value, ast.Constant)
            and isinstance(pre_keyword.value.value, bool)
            and isinstance(post_keyword.value.value, bool)
        ):
            return False
        if pre_keyword.value.value != post_keyword.value.value:
            changed.append((pre_call, post_call))

    if len(changed) != 1:
        return False
    pre_call, _ = changed[0]
    imports = _imports(pre_tree)
    if _qualified_name(pre_call.func, imports) != _ALIAS or not pre_call.args:
        return False
    fresh = pre_call.args[0]
    return isinstance(fresh, ast.Call) and _qualified_name(fresh.func, imports) == _TABLE
