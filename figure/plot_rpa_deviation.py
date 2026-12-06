"""Bar plot: deviation of the RPA lattice constant from experiment for every crystal of ../table.csv."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from matplotlib.patches import Patch

plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 11, "mathtext.fontset": "custom",
                     "mathtext.it": "Liberation Sans:italic", "mathtext.rm": "Liberation Sans"})
rows = list(csv.DictReader(open("../table.csv")))
subscript = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
names, values, measured_only = [], [], []
for r in rows:
    names.append(r["crystal"].translate(subscript))
    if r["deviation_from_static_percent"]:
        values.append(float(r["deviation_from_static_percent"])); measured_only.append(False)
    else:
        values.append(float(r["deviation_from_measured_percent"])); measured_only.append(True)
mean_abs = sum(abs(v) for v, m in zip(values, measured_only) if not m) / sum(not m for m in measured_only)

fig, ax = plt.subplots(figsize=(6.5, 7.0))
y = range(len(names))[::-1]
colors = ["white" if m else "#1f5fa8" for m in measured_only]
ax.barh(list(y), values, color=colors, edgecolor="#1f5fa8", hatch=["//" if m else "" for m in measured_only],
        height=0.7, zorder=3)
ax.axvline(0, color="black", lw=0.8, zorder=4)
for s in (-mean_abs, mean_abs):
    ax.axvline(s, color="gray", ls="--", lw=0.8, zorder=2)
ax.set_yticks(list(y)); ax.set_yticklabels(names)
ax.set_xlim(-1, 1.5)
ax.xaxis.set_major_locator(MultipleLocator(1)); ax.xaxis.set_minor_locator(MultipleLocator(0.1))
ax.set_xlabel("RPA lattice constant: deviation from experiment (%)")
ax.grid(axis="x", which="major", color="0.85", zorder=0)
ax.legend(handles=[Patch(facecolor="#1f5fa8", edgecolor="#1f5fa8", label="experiment without zero-point and thermal expansion"),
                   Patch(facecolor="white", edgecolor="#1f5fa8", hatch="//", label="measured value (no corrected value exists)"),
                   plt.Line2D([], [], color="gray", ls="--", lw=0.8, label=f"± mean absolute deviation ({mean_abs:.2f} %)")],
          loc="upper center", bbox_to_anchor=(0.42, -0.11), frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=9)
fig.tight_layout()
fig.savefig("rpa_lattice_constant_deviation.png", dpi=200)
fig.savefig("rpa_lattice_constant_deviation.pdf")
print(f"mean absolute deviation {mean_abs:.3f} %")
