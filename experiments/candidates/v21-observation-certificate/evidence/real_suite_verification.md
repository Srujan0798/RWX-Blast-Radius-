# Real sqlglot Suite Verification

- Generated: 2026-11-22T13:21:52.592767+00:00
- Pinned checkout: `/private/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot`
- Command: `['python3', '-m', 'pytest', '-q', '--disable-warnings']`
- Per-suite timeout: 1800 seconds
- Parallel jobs: 3
- Known environment failure: `tests/dialects/test_dialect.py::TestDialect::test_lazy_load` fails because this environment has no `python` executable.

| Commit | Exit code | Status | Summary | Failed test IDs | Green apart from known environment failure |
| --- | ---: | --- | --- | --- | --- |
| 2haz | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 75.62s (0:01:15) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| 2qn5 | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 75.73s (0:01:15) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| 4d63 | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 75.62s (0:01:15) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| 5y72 | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 80.71s (0:01:20) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| 66ks | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 80.48s (0:01:20) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| 8y7j | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 80.69s (0:01:20) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| 9u5k | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 88.64s (0:01:28) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| f4xa | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 88.60s (0:01:28) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| fryt | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 88.66s (0:01:28) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| gbav | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 73.27s (0:01:13) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |
| ktz3 | 1 | PASS_WITH_ENVIRONMENT_FAILURE | 1 failed, 1620 passed, 25454 subtests passed in 73.28s (0:01:13) | tests/dialects/test_dialect.py::TestDialect::test_lazy_load | yes |

The known `test_lazy_load` failure is classified as environmental, not as a product failure. Any other failed or errored test is a product failure.
