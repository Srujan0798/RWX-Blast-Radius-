"""Boundary-case tests for ref_scorer.py, each traced to a SCORING.md sentence."""
from ref_scorer import *
C = {"a", "b"}; N = set(range(10))
D = {0: 0, 1: 31, 2: 600, 3: 21454, 4: 1, 5: 5, 6: 0, 7: 2000, 8: 100, 9: 100}
def rej(raw, code):
    try: parse_stdout(raw, C, N)
    except Rejected as e: assert e.code == code, (raw, e.code, code); return
    raise AssertionError(f"accepted but expected {code}: {raw!r}")
ok = lambda raw: parse_stdout(raw, C, N)
# valid forms
assert ok(b'{"commit":"a","workers":[]}\n{"commit":"b","workers":[[1,2],[]]}\n') == {"a": [], "b": [[1, 2]]}
assert ok(b'{"commit":"b","workers":[[3.0]]}\n{"commit":"a","workers":[]}') == {"b": [[3]], "a": []}  # any order, no trailing newline, 3.0==3
# rejections in documented order
rej(b'\xef\xbb\xbf{"commit":"a","workers":[]}\n{"commit":"b","workers":[]}\n', "not_json")   # BOM
rej(b'{"commit":"a","workers":[[NaN]]}\n', "not_json")
rej(b'{"commit":"a","workers":[]}\n\n{"commit":"b","workers":[]}\n', "not_json")             # blank line is a line
rej(b'{"commit":"a","workers":[],"x":1}\n', "wrong_shape")
rej(b'{"commit":"z","workers":[]}\n', "unknown_commit")
rej(b'{"commit":"a","workers":[]}\n{"commit":"a","workers":[]}\n', "repeated_commit")
rej(b'{"commit":"a","workers":[[true]]}\n', "wrong_shape")
rej(b'{"commit":"a","workers":[["3"]]}\n', "wrong_shape")
rej(b'{"commit":"a","workers":[[3.5]]}\n', "wrong_shape")
rej(b'{"commit":"a","workers":[[42]]}\n', "unknown_test")
rej(b'{"commit":"a","workers":[[1],[1]]}\n', "repeated_test")
rej(b'{"commit":"a","workers":[[0],[1],[2],[3],[4],[5],[6],[7],[8]]}\n', "too_many_workers")
assert ok(b'{"commit":"a","workers":[[0],[1],[2],[3],[4],[5],[6],[7],[],[]]}\n{"commit":"b","workers":[]}\n')["a"].__len__() == 8  # empties dropped first
rej(b'{"commit":"a","workers":[]}\n', "missing_commit")
rej(b'\xff\n', "not_utf8")
# cost rules
assert commit_cost_ms([], D) == 0
assert commit_cost_ms([[0]], D) == 2000                      # zero-ms test still costs the worker
assert commit_cost_ms([[3], [1, 2]], D) == 21454 + 4000
assert commit_cost_ms([[3, 6, 0]], D) == 21454 + 2000        # zero-ms tests ride free
assert commit_cost_ms([[3], [7, 2, 8, 9]], D) == 21454 + 4000  # non-busiest worker capacity is free
sim, m = simulated_ms({"a": [], "b": [[1]]}, {"a": [2], "b": [1]}, D)
assert (sim, m) == (300_000 + 2031, 1)                       # own cost still counts on a miss
# final score rounding: floor((us + 50000)/100000)/10, middle of 3
assert submission_score([131_449_999, 1, 999_999_999]) == 131.4
assert submission_score([131_450_000, 1, 999_999_999]) == 131.5    # half rounds up
assert submission_score([10, 20, 30]) == 0.0
print("all ref_scorer tests passed")
