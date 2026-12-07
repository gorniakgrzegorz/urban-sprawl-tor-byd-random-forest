"""Figure 5 of the manuscript: SDG indicator 11.3.1 in Torun and Bydgoszcz (2011-2021) from the Land Cover Rewind
series and the GUS NSP 1 km grids. Maps carry geographic coordinates (ETRS89; degrees, minutes, seconds), a scale bar and a north arrow.
Usage: python fig_sdg_cities.py RUN_DIR_TORUN RUN_DIR_BYDGOSZCZ OUT_STEM"""
import sys, json, pathlib, numpy as np
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "aplikacja"))
import rasterio, geopandas as gpd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter, MultipleLocator
from rasterio import features as rf
from shapely.geometry import shape
from shapely.ops import unary_union
from pyproj import Transformer
from landcoverrewind import population, viz
TO_GEO = Transformer.from_crs(2180, 4258, always_xy=True)

NSP = str(ROOT.parent / "dane_nsp" / "nsp_{}_wycinek_oba_miasta.gpkg")
AXIS_LIMIT = {"Toruń": 8.0, "Bydgoszcz": 5.0}  # %/year
EPOCHS = (1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025)
run = {"Toruń": pathlib.Path(sys.argv[1]), "Bydgoszcz": pathlib.Path(sys.argv[2])}
stem = sys.argv[3]
pop = population.read_population([NSP.format(2011), NSP.format(2021)], ["tot", "tot"], "code")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})
fig, axes = plt.subplots(2, 2, figsize=(7.2, 6.6), gridspec_kw=dict(width_ratios=[1.12, 1]))
summary = {}
for row, (name, d) in enumerate(run.items()):
    B = {}
    for t in EPOCHS:
        with rasterio.open(d / f"built_up_{t}.tif") as src:
            a = src.read(1); tr = src.transform; nod = src.nodata
        B[t] = a == 1; area = a != nod if nod is not None else np.ones(a.shape, bool)
    geom = unary_union([shape(g) for g, v in rf.shapes(area.astype("uint8"), mask=area, transform=tr) if v == 1])
    cells, s = population.sdg_11_3_1(B, area, tr, "EPSG:2180", pop, (2011, 2021), "linear", area_geom=geom)
    summary[name] = s
    c = cells.copy(); c["cls"] = viz.sdg_classes(c)
    m, p = axes[row]
    for i, col in enumerate(viz.SDG_COLORS):
        sub = c[c.cls == i]
        if len(sub): sub.plot(ax=m, color=col, edgecolor="#9e9e9e" if i == 6 else "white", linewidth=0.3)
    gpd.GeoSeries([geom], crs=2180).boundary.plot(ax=m, color="black", linewidth=0.8)
    x0, y0, x1, y1 = c.total_bounds; pad = 1500
    m.set_xlim(x0 - pad, x1 + pad); m.set_ylim(y0 - pad, y1 + pad); m.set_aspect("equal")
    # frame in geographic coordinates (ETRS89, EPSG:4258): degrees, minutes, seconds
    xa, xb = m.get_xlim(); ya, yb = m.get_ylim()
    xs = np.linspace(xa, xb, 400); ys = np.linspace(ya, yb, 400)
    lon_b, _ = TO_GEO.transform(xs, np.full_like(xs, ya)); _, lat_l = TO_GEO.transform(np.full_like(ys, xa), ys)
    def dms(v, hemi):
        sec = int(round(v * 3600)); return f"{sec // 3600}°{sec % 3600 // 60:02d}′{sec % 60:02d}″{hemi}"
    def ticks(vals, step_min):
        k = np.arange(np.ceil(vals.min() * 60 / step_min), np.floor(vals.max() * 60 / step_min) + 1)
        return k * step_min / 60
    lt, pt = ticks(lon_b, 5), ticks(lat_l, 3)
    m.set_xticks(np.interp(lt, lon_b, xs)); m.set_xticklabels([dms(v, "E") for v in lt])
    m.set_yticks(np.interp(pt, lat_l, ys)); m.set_yticklabels([dms(v, "N") for v in pt], rotation=90, va="center")
    m.tick_params(direction="in", length=3, labelsize=6)
    m.set_xlabel(""); m.set_ylabel("")
    for sp in m.spines.values(): sp.set_linewidth(0.6)
    # scale bar and north arrow in the lower left corner, inside the frame
    bx, by = xa + 0.03 * (xb - xa), ya + 0.04 * (yb - ya)
    m.plot([bx, bx + 2000], [by, by], color="black", lw=2.5, solid_capstyle="butt")
    m.text(bx + 1000, by + 0.015 * (yb - ya), "2 km", ha="center", va="bottom", fontsize=6.5)
    m.annotate("", xy=(0.045, 0.24), xytext=(0.045, 0.15), xycoords="axes fraction",
               arrowprops=dict(arrowstyle="-|>", color="black", lw=0.8))
    m.text(0.045, 0.245, "N", transform=m.transAxes, ha="center", va="bottom", fontsize=7)
    m.set_title(f"({'ac'[row]}) {name}", loc="left", fontsize=8.5)
    full = c[c.cls < 6].dropna(subset=["pgr", "lcr"])
    lim = AXIS_LIMIT[name]  # axis ranges stated in the figure caption
    p.axhline(0, color="#999", lw=0.6); p.axvline(0, color="#999", lw=0.6)
    xx = np.linspace(0, lim, 10); p.plot(xx, xx, ls="--", color="#555", lw=0.8, label="LCRPGR = 1")
    p.scatter(full.pgr * 100, full.lcr * 100, s=9, c=[viz.SDG_COLORS[k] for k in full.cls], edgecolor="none", zorder=3)
    p.set_xlim(-lim, lim); p.set_ylim(-lim * 0.05, lim)
    p.set_xlabel("Population growth rate PGR [%/year]"); p.set_ylabel("Land consumption rate LCR [%/year]")
    p.legend(loc="upper left", fontsize=7, frameon=False); p.set_title(f"({'bd'[row]}) {name}", loc="left", fontsize=8.5)
    for sp in ("top", "right"): p.spines[sp].set_visible(False)
    summary[name]["points_outside_axes"] = int(((full.pgr.abs() * 100 > lim) | (full.lcr * 100 > lim)).sum())
L = viz.SDG_TEXT["en"]["cls"]
fig.legend(handles=[Patch(fc=viz.SDG_COLORS[i], ec="#9e9e9e", label=L[i]) for i in range(7)], loc="lower center", ncol=2, fontsize=7, frameon=False)
fig.subplots_adjust(left=0.065, right=0.985, top=0.96, bottom=0.185, hspace=0.32, wspace=0.24)
for ext in ("png", "pdf", "svg", "eps"): fig.savefig(f"{stem}.{ext}", dpi=300)
json.dump(summary, open(f"{stem}.json", "w"), indent=1)
print(json.dumps({k: {q: v[q] for q in ("population_t0", "population_t1", "built_t0_ha", "built_t1_ha", "lcrpgr", "cells_full", "cells_below_min_pop", "cells_with_ratio", "points_outside_axes")} for k, v in summary.items()}, indent=1))
