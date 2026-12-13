"""Redraw the two figures on the writeup page (nadeemqasim.github.io/research/nla-reconstruction/) in Source Serif 4.
Fig. 1 reads fve_claims/figures/auroc_plot_data.json (written by plot_auroc.py); fig. 2 recomputes the mean deletion
drops from the scored CSVs via claims_data.load. Needs the Source Serif 4 TTFs (github.com/adobe-fonts/source-serif,
TTF/SourceSerif4-Regular.ttf). Run from the repo root:
    uv run python fve_claims/audit/plot_site_figures.py FONT_DIR OUT_DIR"""
import json, sys
from pathlib import Path

sys.path.insert(0, "fve_claims/audit")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from claims_data import load

font_dir, out = Path(sys.argv[1]), Path(sys.argv[2])
for f in font_dir.glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))

INK, GREY, RULE = "#111111", "#6b6b69", "#d9d7d7"
plt.rcParams.update({
    "font.family": "Source Serif 4", "font.size": 11,
    "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.edgecolor": GREY, "axes.spines.top": False, "axes.spines.right": False,
})
DPI = 220

# ---- Figure 1: AUROC by position (values from the saved bootstrap results) ----
res = json.load(open("fve_claims/figures/auroc_plot_data.json"))["results"]
COLORS = {"7B": "#2878B5", "27B": "#D47732"}
keys = ["All claims", "Final explanation sentence", "Elsewhere in explanation"]
labels = ["All claims", "Final explanation\nsentence", "Elsewhere in\nexplanation"]

fig, ax = plt.subplots(figsize=(9, 3.45))
fig.subplots_adjust(left=.17, right=.99, top=.97, bottom=.2)
ax.spines["left"].set_visible(False)
ax.axvline(.5, color="#82909C", ls=(0, (4, 4)), lw=1.3, zorder=0)
for model, offset in [("7B", -.14), ("27B", .14)]:
    for j, key in enumerate(keys):
        r = res[model][key]
        v, (lo, hi) = r["auroc"], r["ci95"]
        yy = len(keys) - 1 - j + offset
        ax.errorbar(v, yy, xerr=[[v - lo], [hi - v]], fmt="o", color=COLORS[model], capsize=4,
                    markersize=7, elinewidth=2, label=model if j == 0 else None)
        ax.text(hi + .012, yy, f"{v:.3f}", va="center", color=COLORS[model], fontsize=10.5)
ax.set_yticks(range(len(labels)), labels[::-1])
ax.tick_params(axis="y", length=0, pad=12)
ax.set_xlim(.35, .88)
ax.set_xticks([.4, .5, .6, .7, .8])
ax.set_ylim(-.6, len(labels) - .4)
ax.set_xlabel("AUROC  ·  0.5 = chance")
ax.grid(axis="x", color=RULE, lw=.8)
ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper right", ncol=2)
fig.savefig(out / "fig-summary.png", dpi=DPI, facecolor="white")
plt.close(fig)

# ---- Figure 2: mean deletion drop by position (computed from the scored CSVs) ----
BLUE, RED = "#3B7DD8", "#C0504D"
panels = [("27B", "27B (Qwen3.6-27B, layer 42)"), ("7B", "7B (Qwen2.5-7B, layer 20)")]
groups = [(True, "claim in final sentence\n(about the activation's token)"), (False, "claim elsewhere")]
fig, axes = plt.subplots(1, 2, figsize=(9, 3.4))
fig.subplots_adjust(left=.07, right=.99, top=.9, bottom=.19, wspace=.16)
summary = {}
for ax, (model, title) in zip(axes, panels):
    s = load(model)
    summary[model] = {}
    for i, (flag, _) in enumerate(groups):
        g = s[s.final_sentence == flag]
        for k, (truth, color, name) in enumerate([("true", BLUE, "true claims"), ("false", RED, "false claims")]):
            d = g[g.truth == truth].deletion * 100
            x = i + (k - .5) * .36
            ax.bar(x, d.mean(), width=.36, color=color, label=name if i == 0 else None)
            ax.text(x, d.mean(), f"{d.mean():.1f}\n(n={len(d)})", ha="center", va="bottom", fontsize=8.5,
                    linespacing=0.95)
            summary[model][f"{'final' if flag else 'elsewhere'}_{truth}"] = [round(d.mean(), 3), len(d)]
    ax.set_title(title, fontsize=10.5)
    ax.set_xticks([0, 1], [lab for _, lab in groups], fontsize=9.5)
    ax.tick_params(axis="x", length=0)
    ax.tick_params(axis="y", labelsize=9)
    ax.margins(y=.18)
    ax.set_ylim(bottom=0)
axes[0].set_ylabel("mean FVE drop when claim deleted (pp)", fontsize=9)
axes[0].legend(frameon=False, loc="upper right", fontsize=9.5)
fig.savefig(out / "fig-position.png", dpi=DPI, facecolor="white")
plt.close(fig)
print(json.dumps(summary, indent=1))
