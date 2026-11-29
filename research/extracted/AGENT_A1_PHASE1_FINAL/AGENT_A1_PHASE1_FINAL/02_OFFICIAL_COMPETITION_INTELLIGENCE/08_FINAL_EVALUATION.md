# Final Evaluation & Generalization (`SRC-02`)

- **Unseen Commits (`VERIFIED FACT`):** Final runs on unseen commits (~1.5x practice batch size, 4.5 min cap), explicitly *"including kinds of change not in practice."*
- **Rescoring (`VERIFIED FACT`):** Top 5+ entries are rescored 5 times each, one at a time on one idle machine; that middle total replaces their first score.
- **Tie Rule (`VERIFIED FACT`):** Scores at most `1.0 s` behind the best tie and rank earliest submission first (applied iteratively).
- **Persistence (`VERIFIED FACT`):** Public GitHub repo with every submitted commit must remain accessible until results publish.
