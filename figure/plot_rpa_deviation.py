"""Bar plot: deviation of the RPA lattice parameters of ../table.csv from experiment (zero-point vibration and thermal
expansion removed). Left out: rows without such an experimental value."""
import csv, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

XLABEL = "Deviation of the RPA lattice parameter from experiment (%)\n(experiment without zero-point vibration and thermal expansion)"
MEANLABEL = "± mean absolute deviation ({mad} %)"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 11})
all_rows = list(csv.DictReader(open("../table.csv")))
params = {}
for r in all_rows: params.setdefault(r["crystal"], []).append(r["lattice_parameter"])
rows = [r for r in all_rows if r["deviation_percent"]]
cubic = [r for r in rows if params[r["crystal"]] == ["a"]]
noncubic = [r for r in rows if params[r["crystal"]] != ["a"]]
sub = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
def label(r):
    name = {"black_P": "black P", "PbO_litharge": "PbO (litharge)"}.get(r["crystal"], r["crystal"]).translate(sub)
    return name if r in cubic else f"{name}, ${r['lattice_parameter']}$"
ordered = cubic + noncubic
values = [float(r["deviation_percent"]) for r in ordered]
mean_abs = sum(abs(v) for v in values) / len(values)
fig, ax = plt.subplots(figsize=(6.5, 11.5))
y = list(range(len(ordered)))[::-1]
ax.barh(y, values, color=["#1f5fa8" if r in cubic else "#c4622d" for r in ordered], height=0.7, zorder=3)
ax.axvline(0, color="black", lw=0.8, zorder=4)
for s in (-mean_abs, mean_abs): ax.axvline(s, color="gray", ls="--", lw=0.8, zorder=2)
ax.axhline(len(noncubic) - 0.5, color="black", lw=0.6)
ax.set_yticks(y); ax.set_yticklabels([label(r) for r in ordered], fontsize=9)
ax.set_ylim(-0.8, len(ordered) - 0.2)
ax.set_xlim(-2, 2)
ax.xaxis.set_major_locator(MultipleLocator(1)); ax.xaxis.set_minor_locator(MultipleLocator(0.1))
ax.set_xlabel(XLABEL)
ax.grid(axis="x", which="major", color="0.85", zorder=0)
ax.text(-1.95, len(ordered) - 0.9, f"cubic ({len(cubic)})", fontsize=9, va="center")
ax.text(-1.95, len(noncubic) - 1.1, f"non-cubic ({len(noncubic)})", fontsize=9, va="center")
ax.legend(handles=[plt.Line2D([], [], color="gray", ls="--", lw=0.8, label=MEANLABEL.replace("{mad}", f"{mean_abs:.2f}"))],
          loc="upper center", bbox_to_anchor=(0.5, -0.06), frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=9)
fig.tight_layout()
fig.savefig("rpa_lattice_constant_deviation.png", dpi=200); fig.savefig("rpa_lattice_constant_deviation.pdf")
print(f"{len(ordered)} lattice parameters, mean absolute deviation {mean_abs:.3f} %")
