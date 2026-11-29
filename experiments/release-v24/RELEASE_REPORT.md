# RWX Blast Radius — Release Report v24 (2026-11-22)

## Headline
- **Best-known-good: `p12-v24-hybrid`, image `rwx-v24-hybrid` (= `blast-radius-entry`): 124.459 s / 0 missed commits**
- 3/3 constrained official runs byte-identical (output sha1 `78cc3ff2e71923b417230363e48f95405de5201a`); offline prediction matched container exactly.
- Session progression vs the ORIGINAL frozen baseline (v19): 148.440 → 141.051 (v21c) → 132.377 (v22) → 124.459 (v24).

## Architecture
Two sound, conservative equivalence provers (union — fire if either proves; all other rules unchanged):
1. **The lineage's type-index prover** (`src/equivalence.py`): MRO-based; proves `x is None → x == None` when the attribute's type descriptors are all identity-eq types (covers 66ks); proves enum-member flips via MRO `__eq__`/flag checks from `maps/type_index.json.z`.
2. **AST-provenance prover** (`src/equivalence_ast.py`): proves `is↔==` on `self.attr`/enum operands when every assignment/class-body-default/setattr is provably member-typed (covers 2haz and multi-flip files).
Both are conservative: any unresolved fact rejects; union of conservative provers is conservative.
AST-identical changes now select zero tests (source readers dropped; the only true source-reading test parses the AST, which is unchanged).

## Verification (A1/A7)
- 3× official runs byte-identical; entry re-run reproduced frozen hybrid output (G8).
- 13/13 adversarial prover cases (string poisons, custom `__eq__`, setattr poisons, class-body string defaults, chained compares…).
- Commit-shape battery: empty→0, unknown/non-Python files→full-suite fallback, multi-file equivalent+real→per-file sound selection.
- Root unit suite vs hybrid: 85/86 (1 superseded-behavior test — superseded by design).
- **Incident (P12 §9): root `src/` is concurrently rewritten; during the session the official entry image was built twice from transient root states (a SyntaxError, then 416.591 s / 1 miss) while root == 129.379 s lineage minutes earlier. Recovery: restored entry via retag to verified images; RELEASING RULE — always build from a frozen candidate directory, never from live root.**

## Honest gap (§12)
- Measured oracle floor (exactly failing tests, optimally scheduled): 94.351 s.
- 2jrq + 3utz = 50.908 s — measured floor; blocked on execution knowledge (barred).
- Remaining excess on the hybrid = ~30 s across the other 28 commits, each at its verified sound scope.
- §8 — hypotheses evaluated per limitation: (A2/A3) symbol-use index for ktz3 — analyzed, expected broader/equal scope (family evidence negative); (A4) graph-derived expansion — measured regressive earlier; (A5) scheduler — provably optimal over k=1..8 already; (A5) worker-count — verified. No further actionable sound win identified with pinned evidence; investigation status open (not declared exhausted).

## Provenance
- parent (v23, verified): `experiments/candidates/p12-v23-concurrent-frozen/` (129.379 s, E41; root drift incident documented)
- hybrid: `experiments/candidates/p12-v24-hybrid/` (E42; sha256 coverage_selector 0e26dc28, equivalence_ast e8e667c2, equivalence 9cda2af9)
- Ledger: E39 (v22), E40 (v22 hybrid), E41 (v23), E42 (v24).

## Gap table (oracle floor vs hybrid, re-verified from frozen v24 artifacts; correct answers[cid]["failing"] parse)
```
commit  oracle    hybrid    excess  fails
4d63       0.000     8.968    8.968     0
ktz3       0.000     6.965    6.965     0
2qn5       0.000     2.536    2.536     0
5y72       0.000     2.466    2.466     0
535z       2.596     4.995    2.399     1
fryt       0.000     2.173    2.173     0
gbav       0.000     2.144    2.144     0
8y7j       0.000     2.031    2.031     0
bj7g       2.011     2.241    0.230     1
6ze8       2.001     2.186    0.185     1
rszg       5.764     5.775    0.011     3
2jrq      25.454    25.454    0.000     8
2vdj       2.083     2.083    0.000     1
3utz      25.454    25.454    0.000    37
6vvp       2.037     2.037    0.000     1
986c       2.329     2.329    0.000     1
ary6       4.382     4.382    0.000    10
bvw2       2.061     2.061    0.000     1
egys       2.596     2.596    0.000     1
f4bn       2.007     2.007    0.000     1
gbhk       2.061     2.061    0.000     1
j6uz       4.399     4.399    0.000     2
mthh       3.016     3.016    0.000     1
nwnx       2.092     2.092    0.000     1
st8f       2.008     2.008    0.000     1
TOTAL oracle=94.351s hybrid=124.459s excess=30.108s commits=30
```
