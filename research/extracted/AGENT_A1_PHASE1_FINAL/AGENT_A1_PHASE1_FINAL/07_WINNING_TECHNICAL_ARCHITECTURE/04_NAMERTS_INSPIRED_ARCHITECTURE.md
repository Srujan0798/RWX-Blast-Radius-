# Architecture C — NameRTS-Inspired Dependency Graph

- **Reference:** [NameRTS (arXiv:2605.25356)](https://arxiv.org/html/2605.25356v1) (`RESEARCH RESULT`: `69.90%` test-file skip, `45.59%` time cut, `99.6%` commit safety across 500 Python commits).
- **RWX Adaptation (`ARCHITECTURE HYPOTHESIS`):**
  1. **Clean-Room MIT Implementation:** Re-implement Algorithm 1 & 2 from the paper using Python `ast` + `dis.hasname` (`co_names` excludes local `co_varnames`) to avoid Apache-2.0 relicensing friction.
  2. **Test-ID Granularity:** Index individual test functions from `/data/tests.json` rather than whole test files.
  3. **Build-Time Critical-Function Traces:** Collect top-$N$ ($N=500$) critical-function invocations per test **at build time** on `eb11aec` (zero runtime instrumentation overhead!).
  4. **Incompatibility / Gap:** NameRTS ignores comments in bytecode checksums; RWX warns comment-only edits can fail tests (`VERIFIED FACT`), requiring Arch E's guard.
