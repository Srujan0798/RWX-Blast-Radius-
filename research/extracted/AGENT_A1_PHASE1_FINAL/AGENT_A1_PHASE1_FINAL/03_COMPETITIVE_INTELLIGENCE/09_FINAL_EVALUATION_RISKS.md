# Practice vs Final Evaluation Risks (`SRC-02`)

1. **Unseen Edit Types:** Official rules state the final includes *"kinds of change not in practice"* (~1.5x commits, 4.5m cap). Heuristics tuned to the 30 sample commits risk catastrophic `+300 s` penalties.
2. **Comment-Only / Import-Error Traps:** Rules warn comment-only edits can fail tests, and unimportable test files count as failures.
3. **Rescoring & 1.0 s Tie Grouping:** Top 5+ get 5 idle runs; scores within `1.0 s` tie and rank **earliest submission first**—making early, clean, low-variance submissions doubly valuable.
