# IR-011 Shopping Sessions artefacts — VERIFIED FACT (acquired, not run)

- Downloaded: rules.md, generator.zip (Rust source), dev-answer.zip (user_daily.csv 3.5 MB, campaign_daily.csv 0.95 MB), starter-duckdb.zip.
- rules.md sections: input files, CSV dialect, timestamps (three forms F1/F2/F3 with exact validity rules), linked IDs, event ordering, clicks, outputs, generator.
- Not yet done: build the generator (no Rust toolchain checked in the sandbox yet), run the 36 fixtures, `make check-dev`. All planned for P09. **No correctness or speed claim is made.**
