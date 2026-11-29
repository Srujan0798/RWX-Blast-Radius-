"""Source relations derived from the pinned sqlglot tree.

Two relations are needed to scope a class-level change precisely:

``attribute_readers``
    Where an upper-case class constant is *read* at run time.  A capability
    flag (``INDEX_OFFSET``, ``WEEK_OFFSET``, ...) can only change behaviour
    through the code that reads it, so the tests that execute those reader
    lines are the only ones that can observe a change of its value.

``class_construction_sites``
    Where a class is *instantiated*.  A change to a class attribute that is
    consumed when the class is created (for example ``arg_types``) can only be
    observed by code that builds an instance of that class.

Both relations are derived from the pinned source tree alone: they contain no
patch identifiers, no edit kinds and no test outcomes.
"""

from __future__ import annotations

import re
from pathlib import Path


# Only upper-case attribute names are indexed: in sqlglot those are the
# class-level constants (dialect capability flags) we scope by consumer.
_ATTRIBUTE_READ = re.compile(r"\.\s*([A-Z][A-Z0-9_]*)\b")

# Instantiation sites of a class-like name: ``Foo(`` or ``exp.Foo(``.
_CLASS_CALL = re.compile(r"(?:\bexp\.|\b)([A-Z][A-Za-z0-9_]*)\s*\(")

# ``class Foo(`` is a definition, not an instantiation.
_CLASS_DEFINITION = re.compile(r"^\s*class\s+([A-Z][A-Za-z0-9_]*)\b")


def build_source_relations(
    source_root: Path,
) -> tuple[dict[str, dict[str, list[int]]], dict[str, list[tuple[str, int]]]]:
    """Return ``(attribute_readers, class_construction_sites)`` for the pinned tree."""
    readers: dict[str, dict[str, list[int]]] = {}
    sites: dict[str, list[tuple[str, int]]] = {}
    for path in sorted(source_root.rglob("*.py")):
        relative = path.relative_to(source_root).as_posix()
        if relative.startswith("tests/"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for match in _ATTRIBUTE_READ.finditer(line):
                readers.setdefault(match.group(1), {}).setdefault(relative, []).append(number)
            definition = _CLASS_DEFINITION.match(line)
            if definition is not None:
                continue
            for match in _CLASS_CALL.finditer(line):
                sites.setdefault(match.group(1), []).append((relative, number))
    return readers, sites
