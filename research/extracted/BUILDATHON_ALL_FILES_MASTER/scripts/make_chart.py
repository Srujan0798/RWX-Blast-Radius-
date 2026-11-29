"""Figure 1: weighted track scorecard bar chart (DM-1 derived colors)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

tracks = [
    ("RWX - Blast Radius", 81.5),
    ("Databricks - Shopping Sessions", 64.5),
    ("Builders - Mech Royale", 50.0),
]
labels = [t[0] for t in tracks][::-1]
values = [t[1] for t in tracks][::-1]
colors = ["#8C97A3", "#8C97A3", "#1B6B7A"]  # primary track highlighted

fig, ax = plt.subplots(figsize=(7.6, 3.0), dpi=200, constrained_layout=True)
bars = ax.barh(labels, values, color=colors, height=0.58)
for b, v in zip(bars, values):
    ax.text(v + 1.2, b.get_y() + b.get_height() / 2, f"{v:.1f}",
            va="center", ha="left", fontsize=11, color="#162235",
            fontweight="bold")
ax.set_xlim(0, 100)
ax.set_xlabel("Weighted total (out of 100)", fontsize=10, color="#162235")
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(axis="both", labelsize=10, colors="#162235")
ax.xaxis.grid(True, linestyle=":", linewidth=0.6, color="#C8DDE2")
ax.set_axisbelow(True)
fig.savefig("/home/z/my-project/scripts/report_build/scorecard.png")
print("chart saved")
