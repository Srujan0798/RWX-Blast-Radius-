#!/usr/bin/env python3
"""Compute scoring economics for RWX Blast Radius + generate 2 charts (English labels)."""
import math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ACCENT = "#1B6B7A"; DARK = "#162235"; GRAY = "#7C8894"; MIST = "#A9C4CC"
OUT = "/home/z/my-project/scripts/assets"
os.makedirs(OUT, exist_ok=True)

print("=== SCORING ECONOMICS (all inputs verified from official pages) ===")
full_total = 1614.1; n = 30
full_avg = full_total / n
print(f"Baseline total {full_total}s over {n} commits -> avg per-commit cost {full_avg:.1f}s (3 workers)")
print()
print("Break-even table: per-commit cost = b + 2k ; savings = 53.8 - cost ; p*(miss) = savings/300")
for b, k in [(6, 1), (10, 2), (20, 4), (40, 8)]:
    cost = b + 2 * k
    d = full_avg - cost
    p = d / 300.0
    label = f"{p*100:.1f}%" if p > 0 else "never (costlier than baseline)"
    print(f"  busiest={b:>2}s workers={k} -> cost {cost:>5.1f}s  savings {d:>6.1f}s  break-even miss-rate {label}")

print()
print("Optimal worker count k* ~ sqrt(T/2), cost = T/k + 2k:")
for T in [8, 18, 32, 50]:
    k = math.sqrt(T / 2.0)
    kf = max(1, min(8, round(k)))
    cost_best = T / kf + 2 * kf
    cost_1 = T + 2
    print(f"  T={T:>2}s -> k*={k:.2f} -> k={kf}  cost {cost_best:.1f}s (1 worker would cost {cost_1:.1f}s)")

print()
print("Wall-clock budget: practice batch 180s / 30 commits = %.1f s/commit ; final 270s / 45 = %.1f s/commit" % (180/30, 270/45))

# ---------------- Chart 1: leaderboard ----------------
entries = [
    ("1273141592655", 24.7, ACCENT),
    ("041212", 160.2, ACCENT),
    ("32@GMUNVIS", 185.6, ACCENT),
    ("642696", 216.4, ACCENT),
    ("RWX official baseline\n(run everything, 3 workers)", 1614.1, GRAY),
]
labels = [e[0] for e in entries]; vals = [e[1] for e in entries]; cols = [e[2] for e in entries]

fig, ax = plt.subplots(figsize=(8.6, 3.8), dpi=160, constrained_layout=True)
bars = ax.barh(labels, vals, color=cols, height=0.62)
for b, v in zip(bars, vals):
    ax.text(v + 22, b.get_y() + b.get_height() / 2, f"{v:.1f}s", va="center", fontsize=10, color=DARK)
ax.set_xlabel("Score (seconds, lower is better)", fontsize=10)
ax.set_title("Practice leaderboard snapshot - top entries vs official baseline (retrieved 2026-11-21 07:04 UTC)", fontsize=10.5)
ax.set_xlim(0, 1850)
ax.tick_params(axis="y", labelsize=9)
ax.spines[["top", "right"]].set_visible(False)
fig.savefig(f"{OUT}/leaderboard.png")
plt.close(fig)

# ---------------- Chart 2: sprint timeline ----------------
phases = [
    ("P0 Ignition", 0, 2),
    ("P1 Ground Truth", 2, 6),
    ("P2 Core Engine", 6, 14),
    ("P3 Unseen Hardening", 14, 22),
    ("P4 Economy & Freeze", 22, 28),
    ("P5 Submission Lock", 28, 32.83),
]
DEADLINE = 32.83  # Sun Nov 22, 21:30 IST = 16:00 UTC
fig, ax = plt.subplots(figsize=(8.6, 3.2), dpi=160, constrained_layout=True)
shades = [DARK, "#1B6B7A", "#2A8496", "#3D9BAB", "#5FB3C0", "#8FCBD4"]
for i, (name, s, e) in enumerate(phases):
    ax.barh(i, e - s, left=s, color=shades[i], height=0.58)
    ax.text((s + e) / 2, i, f"{e - s:.0f}h", va="center", ha="center", color="white", fontsize=9)
for g, gl in [(6, "G1"), (22, "G2"), (28, "G3")]:
    ax.axvline(g, color=GRAY, linestyle="--", linewidth=0.9)
    ax.text(g, 5.75, gl, color=DARK, fontsize=8.5, ha="center")
ax.axvline(DEADLINE, color="#B03A2E", linestyle="-", linewidth=1.4)
ax.text(DEADLINE, 2.7, " FINAL CUTOFF\n Sun Nov 22\n 21:30 IST / 16:00 UTC", color="#B03A2E", fontsize=8.5, va="center")
ax.set_yticks(range(len(phases)), [p[0] for p in phases], fontsize=9)
ax.set_xlabel("Hours from T0 (Sat Nov 21, 12:40 IST)", fontsize=10)
ax.set_xlim(0, 36.5); ax.set_ylim(-0.6, 6.1)
ax.spines[["top", "right"]].set_visible(False)
fig.savefig(f"{OUT}/sprint_timeline.png")
plt.close(fig)

print("\nCharts written to", OUT)
