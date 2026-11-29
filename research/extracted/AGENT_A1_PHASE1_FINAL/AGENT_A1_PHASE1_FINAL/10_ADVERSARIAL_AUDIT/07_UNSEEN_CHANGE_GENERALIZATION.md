# Adversarial Attack F — Unseen-Change Generalization

| Structural Change | Required Info | Expected Behavior | Blind Spot | Fallback Needed? | Lawful Generalization Test |
| --- | --- | --- | --- | --- | --- |
| **Function impl edit** | Enclosing span + cov + NameRTS | Select covering + referencing tests | Unexecuted branch in function | Union enclosing function cov | LOCO + `eb11aec` mutation |
| **Signature change** | Caller `co_names` + AST | Select all callers | Keyword-arg / `*args` forwarding | Tier 3 if `*args`/`**kwargs` | Synthetic signature mutation |
| **Class method edit** | Class hierarchy + method name | Select subclass & caller tests | `super()` / MRO override | Disable `sure-attr` pruning | `EXP-D02` |
| **Inheritance edit** | Base class list | Select all subclasses | Mixin / metaclass `__init_subclass__` | Tier 4 on metaclass | Synthetic MRO mutation |
| **Import edit** | Reverse import graph | Select importers + transitive | Re-export alias in `__init__.py` | Tier 3 reverse-import closure | `ADV-06` |
| **Shared variable edit** | `SharedVariable` NameRTS + cov | Select all readers | Mutated dict/list in-place | Never prune shared vars | `ADV-05` |
| **Global-state edit** | Module top-level span | Tier 3 (`collection_cov` + imports) | Cross-test side effects | Tier 3/4 | `EXP-D08` |
| **Multi-file change** | Union across files | Bitwise OR of all file impacts | Cross-file emergent interaction | Tier 4 if `>5` core files | `B-IN-05` |
| **Module addition** | New file path | Tier 3/4 (or test-only if `tests/`) | Dynamic plugin discovery | Tier 4 if in `sqlglot/` | `B-IN-06` |
| **Module deletion** | Old `eb11aec` dependents | Full reverse-import closure | String-based `importlib` | Tier 4 if dynamic import | `ADV-04` |
| **Rename** | Old + new path | Query old path + Tier 3/4 | Broken external references | Tier 3/4 | `ADV-03` |
| **Refactor** | Moved symbol spans | Union old + new enclosures | Split across files | Tier 3/4 | Synthetic refactor |
| **Cross-module dep** | `Visible[t]` + transitive BFS | Full transitive closure | Alias chains | Unlimited BFS w/ `visited` | `EXP-F04` |
| **Decorator change** | Enclosing + `collection_cov` | Select decorated callers | Import-time registration | Tier 3 (`collection_cov`) | `EXP-D04` |
| **Dynamic ref** | `getattr`/`importlib` flag | `M3` flags `DYNAMIC_META` | Computed string key | Tier 4 | `ADV-10` |
| **Outside coverage** | NameRTS + reverse-import | Static fallback catches | Completely dead code vs new branch | Enclosing function + Tier 3 | `ADV-09` |
