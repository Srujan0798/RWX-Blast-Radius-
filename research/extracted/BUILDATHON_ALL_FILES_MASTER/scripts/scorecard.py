"""Weighted track scorecard per Section 8 of the selection protocol.
Weights: first-place path 25%, time-to-competitive 20%, generalization 20%,
seven-modes usefulness 15%, hardware/runtime feasibility 10%, long-term value 10%.
Each criterion scored 1-10 with evidence recorded in the report."""

W = [0.25, 0.20, 0.20, 0.15, 0.10, 0.10]
CRITERIA = [
    "Credible first-place path",
    "Time to valid competitive solution",
    "Generalization to unseen evaluation",
    "Direct usefulness of the seven modes",
    "Hardware and runtime feasibility",
    "Long-term technical value",
]

TRACKS = {
    "RWX Blast Radius":    [8.0, 8.0, 7.5, 9.0, 9.0, 8.0],
    "Databricks Sessions": [3.0, 7.0, 7.0, 8.0, 8.0, 9.0],
    "Builders Mech Royale":[3.0, 6.0, 5.0, 5.0, 7.0, 6.0],
}

print(f"{'Criterion':<40}" + "".join(f"{t:>24}" for t in TRACKS))
print("-" * (40 + 24 * len(TRACKS)))
for i, c in enumerate(CRITERIA):
    row = f"{c:<40}"
    for t, s in TRACKS.items():
        row += f"{s[i]:>8} x {W[i]:<4} = {s[i]*W[i]:>5.2f}"
    print(row)
print("-" * (40 + 24 * len(TRACKS)))
totals = {}
for t, s in TRACKS.items():
    total = sum(si * wi for si, wi in zip(s, W)) * 10  # scale to /100
    totals[t] = total
    print(f"{'WEIGHTED TOTAL ' + t:<40}{total:>48.2f} / 100")

order = sorted(totals, key=totals.get, reverse=True)
print("\nRanking:", " > ".join(f"{t} ({totals[t]:.1f})" for t in order))
