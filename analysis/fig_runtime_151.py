"""Run time of version 1.5.1 against area (Figure 2 of the article) and its regression.
Inputs: timing_1.5.1.json (machine A: Linux virtual machine, 2 cores, 8 GB) and timing_1.5.1_colab.json (machine B).
Outputs: Figure_2_runtime_1.5.1.(png|pdf|svg) and runtime_fit_1.5.1.json in this folder."""
import json, pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
A = json.load(open(HERE / "timing_1.5.1.json"))["runs"]; B = json.load(open(HERE / "timing_1.5.1_colab.json"))["runs"]
ORDER = ["torun", "bydgoszcz", "olsztyn", "opole", "rzeszow", "zielona_gora", "brno"]
NAME = {"torun": "Toruń", "bydgoszcz": "Bydgoszcz", "olsztyn": "Olsztyn", "opole": "Opole", "rzeszow": "Rzeszów", "zielona_gora": "Zielona Góra", "brno": "Brno"}
CB = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00", "#000000"]; MK = ["o", "s", "D", "^", "v", "P", "X"]
plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})

site = {s: next(v for k, v in A.items() if k.startswith(s + "_")) for s in ORDER}
ex = [v for k, v in A.items() if k.startswith("example_9km2_run")]
ex_km2 = ex[0]["area_km2"]; ex_s = float(np.mean([v["seconds"] for v in ex]))
xs = np.array([site[s]["area_km2"] for s in ORDER] + [ex_km2]); ys = np.array([site[s]["seconds"] for s in ORDER] + [ex_s])
sc = np.array([site[s]["scenes"] for s in ORDER] + [ex[0]["scenes"]])
b1, b0 = np.polyfit(xs, ys, 1)
fit = dict(machine="A (Linux virtual machine, 2 cores, 8 GB)", n=int(len(xs)), intercept_min=round(b0 / 60, 2), slope_s_per_km2=round(float(b1), 2),
           r_time_area=round(float(np.corrcoef(xs, ys)[0, 1]), 2), r_time_scenes=round(float(np.corrcoef(sc, ys)[0, 1]), 2),
           minutes={NAME[s]: round(site[s]["seconds"] / 60, 1) for s in ORDER}, example_9km2_mean_min=round(ex_s / 60, 1),
           range_seven_areas_min=[round(min(site[s]["seconds"] for s in ORDER) / 60, 1), round(max(site[s]["seconds"] for s in ORDER) / 60, 1)])
json.dump(fit, open(HERE / "runtime_fit_1.5.1.json", "w"), indent=1, ensure_ascii=False)

fig, ax = plt.subplots(figsize=(4.6, 2.6))
for i, s in enumerate(ORDER):
    ax.scatter(site[s]["area_km2"], site[s]["seconds"] / 60, color=CB[i], marker=MK[i], s=26, label=NAME[s], zorder=3)
    vb = [r["seconds"] / 60 for r in B if r["site"] == s and r["valid"]]
    ax.scatter([site[s]["area_km2"]] * len(vb), vb, facecolor="none", edgecolor=CB[i], marker=MK[i], s=22, lw=0.7, zorder=2)
ax.scatter(ex_km2, ex_s / 60, color="0.5", marker="o", s=18, label=f"Toruń centre, {ex_km2:.1f} km²", zorder=3)
xx = np.array([0, 200]); ax.plot(xx, (b0 + b1 * xx) / 60, color="0.4", lw=0.8, ls="--", label=f"fit, machine A: {b0 / 60:.1f} min + {b1:.1f} s/km²")
ax.scatter([], [], facecolor="none", edgecolor="0.3", marker="o", s=22, lw=0.7, label="machine B (single runs)")
ax.set_xlabel("Area [km²]"); ax.set_ylabel("Run time, nine epochs [min]"); ax.set_xlim(0, 200); ax.set_ylim(0, 26)
ax.legend(fontsize=6.5, frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1.0))
fig.tight_layout(); [fig.savefig(HERE / f"Figure_2_runtime_1.5.1.{e}", dpi=300) for e in ("png", "pdf", "svg")]
print(fit)
