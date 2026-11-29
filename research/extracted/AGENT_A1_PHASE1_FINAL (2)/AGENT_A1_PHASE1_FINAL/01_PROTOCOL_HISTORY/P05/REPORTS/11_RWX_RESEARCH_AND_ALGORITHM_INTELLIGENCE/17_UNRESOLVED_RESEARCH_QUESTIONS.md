# Unresolved Research Questions

1. **Exact scorer Python version:** The online P05 sources do not establish the precise Python interpreter version in the official Docker image. This is critical to bytecode analysis.
2. **Allowed runtime metadata:** Official rules mention coverage/import/fixture maps and allow baseline test execution during build. They do not clearly establish whether per-test accessed-name sets, invocation probes or NameRTS critical-function metadata are permitted. Seek organizer clarification.
3. **Actual sqlglot dynamic patterns:** Dynamic import, monkey patch, registries, reflective access, external callbacks and shared state must be inspected in the pinned base commit.
4. **Test identifier granularity:** Confirm how `tests.json` numbers test cases, parametrized nodes, files, fixtures and setup/teardown.
5. **Patch-to-element mapping:** Establish exact handling for deletes, additions, renames, moves, file-level metadata and generated files.
6. **NameRTS repository pin:** The public repository branch must be pinned to a commit if any controlled local comparison is attempted.
7. **NameRTS artifact permissions:** The paper uses runtime-observed information. Determine what can be legally precomputed from the baseline under the competition's anti-lookup rule.
8. **Coverage overhead:** Measure exact build-time and storage impact in the competition environment.
9. **Coverage misses:** Understand whether tests have nondeterministic behavior, subprocesses, imports before tracer activation, or unrecorded child processes.
10. **External callback handling:** Determine whether sqlglot uses callback/visitor/plugin behavior that creates non-obvious dependencies.
11. **Worker duration semantics:** Determine whether recorded duration predicts actual per-worker elapsed time and how worker isolation affects setup/import cost.
12. **CPU accounting:** Reconfirm exactly which process trees and user/system times are aggregated by the scorer before optimizing worker count.
13. **LPT assumptions:** Validate actual worker behavior; the classical bound covers a different objective than RWX's combined score.
14. **Formal safety claim:** No candidate method currently has a proven end-to-end soundness guarantee for arbitrary Python changes in sqlglot. Keep claims empirical until demonstrated.
15. **MIT release and third-party licenses:** If source is reused, confirm compatibility of copied code and dependencies with the required public release and preserve notices.
