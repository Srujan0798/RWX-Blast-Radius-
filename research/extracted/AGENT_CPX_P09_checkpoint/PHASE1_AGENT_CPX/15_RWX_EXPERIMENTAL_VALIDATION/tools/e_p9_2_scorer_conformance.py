"""E-P9-2 Scorer conformance corpus (Phase 1 part).
Builds adversarial stdout cases, each with the verdict expected from the SCORING.md text alone,
runs our ref_scorer on them, and writes the corpus so Phase 2 can diff ref_scorer vs the kit's score.py
(score.py is NOT executed here: P02 boundary). Also checks duration rounding on the sample tests.json."""
import json, os, sys, math, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "08_RWX_OFFICIAL_INTELLIGENCE", "tools"))
from ref_scorer import parse_stdout, Rejected, duration_ms
C = ["a", "b"]; N = set(range(10))
L = lambda c, w: json.dumps({"commit": c, "workers": w})
ok_b = L("b", [])
cases = [  # (name, bytes, expected code or "ok")
 ("valid_minimal", (L("a", []) + "\n" + ok_b + "\n").encode(), "ok"),
 ("valid_no_trailing_newline", (L("a", [[1]]) + "\n" + ok_b).encode(), "ok"),
 ("valid_any_order", (ok_b + "\n" + L("a", [[2, 1]]) + "\n").encode(), "ok"),
 ("valid_float_whole", b'{"commit":"a","workers":[[3.0]]}\n' + ok_b.encode() + b"\n", "ok"),
 ("valid_exponent_whole", b'{"commit":"a","workers":[[1e0]]}\n' + ok_b.encode() + b"\n", "ok"),
 ("valid_8_plus_empties", (L("a", [[i] for i in range(8)] + [[], []]) + "\n" + ok_b + "\n").encode(), "ok"),
 ("valid_key_order_swapped", b'{"workers":[],"commit":"a"}\n' + ok_b.encode() + b"\n", "ok"),
 ("valid_whitespace_json", b' { "commit" : "a" , "workers" : [ ] } \n' + ok_b.encode() + b"\n", "ok"),
 ("empty_stdout", b"", "missing_commit"),
 ("only_newline", b"\n", "not_json"),
 ("bom", b"\xef\xbb\xbf" + (L("a", []) + "\n" + ok_b + "\n").encode(), "not_json"),
 ("crlf_line_end", (L("a", []) + "\r\n" + ok_b + "\r\n").encode(), "ok"),
 ("nan", b'{"commit":"a","workers":[[NaN]]}\n', "not_json"),
 ("infinity", b'{"commit":"a","workers":[[Infinity]]}\n', "not_json"),
 ("blank_line_between", (L("a", []) + "\n\n" + ok_b + "\n").encode(), "not_json"),
 ("log_line_on_stdout", (L("a", []) + "\nselected 3 tests\n" + ok_b + "\n").encode(), "not_json"),
 ("extra_key", b'{"commit":"a","workers":[],"x":1}\n', "wrong_shape"),
 ("missing_workers", b'{"commit":"a"}\n', "wrong_shape"),
 ("commit_not_string", b'{"commit":1,"workers":[]}\n', "wrong_shape"),
 ("workers_not_list", b'{"commit":"a","workers":{}}\n', "wrong_shape"),
 ("top_level_list", b'[{"commit":"a","workers":[]}]\n', "wrong_shape"),
 ("unknown_commit", b'{"commit":"z","workers":[]}\n', "unknown_commit"),
 ("commit_with_patch_suffix", b'{"commit":"a.patch","workers":[]}\n', "unknown_commit"),
 ("repeated_commit", (L("a", []) + "\n" + L("a", []) + "\n").encode(), "repeated_commit"),
 ("worker_not_list", b'{"commit":"a","workers":[1]}\n', "wrong_shape"),
 ("bool_test", b'{"commit":"a","workers":[[true]]}\n', "wrong_shape"),
 ("string_test", b'{"commit":"a","workers":[["3"]]}\n', "wrong_shape"),
 ("fraction_test", b'{"commit":"a","workers":[[3.5]]}\n', "wrong_shape"),
 ("null_test", b'{"commit":"a","workers":[[null]]}\n', "wrong_shape"),
 ("nested_list_test", b'{"commit":"a","workers":[[[1]]]}\n', "wrong_shape"),
 ("unknown_test_high", b'{"commit":"a","workers":[[42]]}\n', "unknown_test"),
 ("unknown_test_negative", b'{"commit":"a","workers":[[-1]]}\n', "unknown_test"),
 ("huge_float_1e400", b'{"commit":"a","workers":[[1e400]]}\n', "wrong_shape"),
 ("repeated_test_same_worker", b'{"commit":"a","workers":[[1,1]]}\n', "repeated_test"),
 ("repeated_test_across", b'{"commit":"a","workers":[[1],[1]]}\n', "repeated_test"),
 ("repeated_test_float_alias", b'{"commit":"a","workers":[[1],[1.0]]}\n', "repeated_test"),
 ("nine_workers", (L("a", [[i] for i in range(9)]) + "\n").encode(), "too_many_workers"),
 ("missing_commit", (L("a", []) + "\n").encode(), "missing_commit"),
 ("not_utf8", b"\xff\n", "not_utf8"),
 ("first_error_wins_order", b'{"commit":"z","workers":[[true]]}\n', "unknown_commit"),
 ("huge_int_literal_4301_digits", b'{"commit":"a","workers":[[' + b"1" * 4301 + b']]}\n', "SPEC_AMBIGUOUS"),
]
rows = []; mism = 0
for name, raw, exp in cases:
    try:
        parse_stdout(raw, set(C), N); got = "ok"
    except Rejected as e:
        got = e.code
    agree = (got == exp) if exp != "SPEC_AMBIGUOUS" else None
    if agree is False: mism += 1
    rows.append({"case": name, "sha16": hashlib.sha256(raw).hexdigest()[:16], "bytes": len(raw), "expected_from_spec": exp,
                 "ref_scorer": got, "agree": agree})
# duration rounding: Python round() (ref_scorer) vs floor(x*1000+0.5) (score.py, read as data)
tests = json.load(open("/tmp/br/kit/sample/tests.json"))["tests"]
diff = [t["number"] for t in tests if duration_ms(t["seconds"]) != math.floor(t["seconds"] * 1000 + 0.5)]
corpus = os.path.join(os.path.dirname(__file__), "..", "evidence", "scorer_corpus"); os.makedirs(corpus, exist_ok=True)
for name, raw, _ in cases: open(os.path.join(corpus, name + ".out"), "wb").write(raw)
res = {"experiment": "E-P9-2", "status": "COMPLETED for ref_scorer vs spec; PLANNED for ref_scorer vs kit score.py (Phase 2)",
       "commits": C, "test_numbers": "0..9", "n_cases": len(cases), "spec_mismatches": mism, "cases": rows,
       "duration_rounding_disagreements_on_sample_tests_json": len(diff),
       "static_diff_vs_score_py_read_as_data": [
         "duration: ref_scorer uses round() (banker's), score.py uses floor(x*1000+0.5); identical on all 1620 sample durations (3 decimals) but could differ on a non-3-decimal value ending in exactly .5 ms",
         "integer literals > 4300 digits: score.py parses them as float (-> inf -> wrong_shape); ref_scorer raises in int() -> not_json; SCORING.md text alone suggests unknown_test. Irrelevant to our product (we never emit such numbers) but a conformance difference: fix ref_scorer to follow score.py in Phase 2",
         "unknown_commit: score.py checks against answers keys, SCORING.md against /data/commits; score.py's report mode refuses to score when they differ, so equivalent in use",
         "CRLF: json.loads treats a trailing \\r as whitespace, so CRLF lines are accepted (verified for ref_scorer; score.py uses the same json.loads, expected identical). Our product still emits LF only"]}
json.dump(res, open(os.path.join(os.path.dirname(__file__), "..", "evidence", "E-P9-2_scorer_conformance.json"), "w"), indent=1)
print(len(cases), "cases; spec mismatches:", mism, "; rounding diffs:", len(diff))
for r in rows:
    if r["agree"] is not True: print(r)
