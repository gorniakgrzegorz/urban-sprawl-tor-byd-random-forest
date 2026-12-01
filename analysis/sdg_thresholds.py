"""Sensitivity of the cell-level SDG 11.3.1 results to the three thresholds of the population module.

Varies, one at a time around the defaults (0.99, 100, 0.0013): the minimum share of the cell inside the area,
the minimum population at t0 and the |PGR| below which the population counts as stable. Run folders of the
command line (built_up_<epoch>.tif) for Torun and Bydgoszcz, GUS NSP 2011 and 2021 1 km grids.

    python sdg_thresholds.py RUNS [--nsp DIR] [--out sdg_thresholds.json]
"""
import sys, json, pathlib, argparse, numpy as np, rasterio
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "aplikacja"))
from landcoverrewind import population
from rasterio import features as rf
from shapely.geometry import shape
from shapely.ops import unary_union

ap = argparse.ArgumentParser(); ap.add_argument("runs"); ap.add_argument("--nsp", default=str(ROOT.parent / "dane_nsp"))
ap.add_argument("--out", default="sdg_thresholds.json"); a = ap.parse_args()
NSP = str(pathlib.Path(a.nsp) / "nsp_{}_wycinek_oba_miasta.gpkg")
pop = population.read_population([NSP.format(2011), NSP.format(2021)], ["tot", "tot"], "code")
DEFAULT = dict(full_cover=0.99, min_pop=100, stable_pgr=0.0013)
GRID = dict(full_cover=[0.90, 0.95, 0.99, 1.0], min_pop=[50, 100, 200], stable_pgr=[0.0005, 0.0013, 0.0025])
res = {}
for site in ("torun", "bydgoszcz"):
    d = pathlib.Path(a.runs) / site; B = {}
    for t in (1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025):
        with rasterio.open(d / f"built_up_{t}.tif") as s:
            b = s.read(1); tr = s.transform; crs = str(s.crs)
        B[t] = b == 1
    with rasterio.open(d / "land_cover_4class_2025.tif") as s:
        area = s.read(1) > 0
    geom = unary_union([shape(g) for g, v in rf.shapes(area.astype("uint8"), mask=area, transform=tr) if v == 1])
    rows = []
    for key, values in GRID.items():
        for v in values:
            p = dict(DEFAULT, **{key: v})
            population.STABLE_PGR = p["stable_pgr"]
            cells, s = population.sdg_11_3_1(B, area, tr, crs, pop, (2011, 2021), "linear", full_cover=p["full_cover"],
                                             area_geom=geom, min_pop=p["min_pop"])
            rows.append(dict(varied=key, **p, cells_full=s["cells_full"], cells_below_min_pop=s["cells_below_min_pop"],
                             cells_with_ratio=s["cells_with_ratio"], cells_ratio_above_1_pct=s["cells_ratio_above_1_pct"],
                             new_built_in_declining_cells_pct=s["new_built_in_declining_cells_pct"],
                             lcrpgr=s.get("lcrpgr"), lcr=s.get("lcr"), pgr=s.get("pgr"),
                             population_t0=s["population_t0"], population_t1=s["population_t1"],
                             built_t0_ha=s["built_t0_ha"], built_t1_ha=s["built_t1_ha"]))
    population.STABLE_PGR = DEFAULT["stable_pgr"]
    res[site] = rows
    for r in rows:
        print(site, r["varied"], r["full_cover"], r["min_pop"], r["stable_pgr"], "| cells", r["cells_full"], "ratio", r["cells_with_ratio"],
              ">1:", r["cells_ratio_above_1_pct"], "% declining share:", r["new_built_in_declining_cells_pct"], "% LCRPGR", r["lcrpgr"])
json.dump(res, open(a.out, "w"), indent=1)
