# Adversarial Attack B — Python Static Analysis & NameRTS Limitations

## 1. Parsing, Binding & Runtime Failure Modes
- **Parsing (`M2`/`M3`):** A unified diff hunk shows only `+/-` lines + 3 context lines—it is **not** a complete Python file! Running `ast.parse` on a raw diff fragment fails on multiline expressions, decorators above the hunk, nested closures, `async def`, type annotations, and imports inside functions (`THEORETICAL FAILURE`). *Correction:* `M2` must map hunk line numbers onto the **full pinned `eb11aec` AST** (`symbol_spans.json`), never `ast.parse` raw diff fragments, and escalate to Tier 3/4 if a hunk adds new unindexed syntax.
- **Binding:** Shadowed variables, `from x import y as z` aliases, `from x import *` wildcard imports, conditional `if sys.version_info:` definitions, and inherited class attributes break naive name-matching (`HIGH-CONFIDENCE RISK`).
- **Runtime:** `getattr`/`setattr`, monkey patching, descriptors (`@property`), callbacks, and shared mutable dicts (`sqlglot` dialect `TRANSFORMS`) cannot be proven complete statically (`HIGH-CONFIDENCE RISK`).

## 2. Challenging NameRTS Suitability for `sqlglot`
- [NameRTS](https://arxiv.org/html/2605.25356v1) achieved `99.6%` commit safety across 10 projects—meaning **`0.4%` failed** (miss rate > 0!). Under RWX, `1` missed commit = `+300.0 s`.
- **Critical Flaw in `N=500` Pruning:** `sqlglot` has ubiquitous core symbols (`exp.Expression`, `Parser`, `Generator`, `TRANSFORMS`) referenced by `>500` functions. Pruning high-degree names without preserving coverage hits would cause catastrophic misses (`HIGH-CONFIDENCE RISK`).
- **Comment-Only Edits (`RSK-009`):** `NameRTS` ignores comments via bytecode checksums, violating RWX's explicit rule that comment-only edits are not promised harmless (`VERIFIED` rule).
