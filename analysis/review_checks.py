"""Checks added after the internal reviews of 1 December 2026 (Land Cover Rewind 1.5.1 run folders).

For every site folder RUNS/<site>/ written by the command line or the app (GeoTIFF outputs and metadata.json):
  obs     distribution of the number of clear summer observations per pixel and the observation days per epoch
  wsf     F1 of the series and of the single-epoch detection (p >= threshold) against WSF Evolution, for all
          pixels and by classes of the number of clear summer observations (epochs 1985-2015)
  bdot    partition of the built-up area of the 2025 epoch that lies outside the BDOT10k reference
          (built-up areas, transport areas and squares; 5-of-9 rule on a 10 m sub-grid):
          by reference fraction of the pixel, by position (edge or interior of the series patches)
          and by BDOT10k land cover class
  sample  stratified sample of the 1990-2015 change map for photointerpretation (landcoverrewind.accuracy)

    python review_checks.py --runs RUNS --sites torun bydgoszcz [--wsf DIR] [--bdot DIR] [--out review_checks.json]

Inputs not redistributed: WSF Evolution tiles (DLR) in --wsf, unzipped BDOT10k county SHP exports in --bdot/<TERYT>/.
"""
import argparse, glob, json, pathlib, sys
import numpy as np, rasterio
from affine import Affine
from rasterio.warp import reproject, Resampling
from scipy import ndimage as ndi

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "aplikacja"))
EP = [1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025]
COUNTIES = {"torun": ["0463"], "bydgoszcz": ["0461"], "olsztyn": ["2862", "2814"], "opole": ["1661", "1609"],
            "rzeszow": ["1863", "1816"], "zielona_gora": ["0862", "0809"]}
REF_LAYERS = ("PTZB", "PTKM", "PTPL")  # built-up areas, transport areas, squares
OBS_CLASSES = ((0, 2), (3, 5), (6, 9), (10, 10 ** 6))  # clear summer observations per pixel


def read(path):
    with rasterio.open(path) as d:
        return d.read(1), d.transform, d.crs


def load_run(folder):
    folder = pathlib.Path(folder)
    meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    s = dict(meta=meta, B={}, P={}, N={})
    for t in EP:
        f = folder / f"built_up_{t}.tif"
        if not f.exists():
            continue
        b, s["tr"], s["crs"] = read(f)
        s["B"][t] = b == 1
        s["area"] = read(folder / f"land_cover_4class_{t}.tif")[0] > 0
        p = read(folder / f"built_up_probability_{t}.tif")[0].astype("float32")
        s["P"][t] = np.where(p == 255, np.nan, p / 100)
        n = folder / f"clear_observations_{t}.tif"
        if n.exists():
            s["N"][t] = read(n)[0]
    s["shape"] = s["area"].shape
    return s


def f1(x, y, m):
    x, y = x[m], y[m]
    tp = int((x & y).sum()); fp = int((x & ~y).sum()); fn = int((~x & y).sum())
    return dict(f1=round(2 * tp / (2 * tp + fp + fn), 4) if tp else 0.0, pa=round(tp / (tp + fn), 4) if tp + fn else None,
                ua=round(tp / (tp + fp), 4) if tp + fp else None, n=int(m.sum()), ref_ha=round((tp + fn) * 0.09, 1))


def obs(s):
    out = {}
    for t, n in s["N"].items():
        v = n[s["area"]]
        d = s["meta"].get("observation_days", {}).get(str(t), {})
        out[t] = dict(median=float(np.median(v)), p5=float(np.percentile(v, 5)), p95=float(np.percentile(v, 95)),
                      share_le2=round(float((v <= 2).mean()), 4), share_le5=round(float((v <= 5).mean()), 4),
                      days_found=d.get("found"), days_with_data=d.get("with_data"), scenes=len(s["meta"]["scenes"].get(str(t), [])))
    return out


def wsf_on_grid(s, wsf_dir):
    dst = np.zeros(s["shape"], "int32")
    for f in sorted(glob.glob(str(pathlib.Path(wsf_dir) / "WSFevolution_v1_*.tif"))):
        tmp = np.zeros(s["shape"], "int32")
        with rasterio.open(f) as src:
            reproject(rasterio.band(src, 1), tmp, dst_transform=s["tr"], dst_crs=s["crs"], resampling=Resampling.nearest,
                      src_nodata=None, dst_nodata=0)
        dst = np.where(dst > 0, dst, tmp)
    return dst


def wsf(s, wsf_dir, grid=None):
    """grid: optional .npy with the WSF Evolution first-detection year already on the site grid (e.g. read from a Google Earth Engine asset)."""
    w = np.load(grid) if grid and pathlib.Path(grid).exists() else wsf_on_grid(s, wsf_dir)
    assert w.shape == s["shape"], ("WSF grid shape", w.shape, s["shape"])
    thr = s["meta"]["threshold"]; out = {}
    for t in [e for e in EP if e <= 2015 and e in s["B"]]:
        ref = (w > 0) & (w <= t); a = s["area"]
        raw = np.nan_to_num(s["P"][t], nan=0) >= thr
        r = dict(series=f1(s["B"][t], ref, a), single_epoch=f1(raw, ref, a), by_clear_observations={})
        if t in s["N"]:
            for lo, hi in OBS_CLASSES:
                m = a & (s["N"][t] >= lo) & (s["N"][t] <= hi)
                if m.sum() >= 1000:
                    r["by_clear_observations"][f"{lo}-{hi if hi < 10 ** 6 else 'max'}"] = dict(
                        share_of_area=round(float(m.sum() / a.sum()), 4), series=f1(s["B"][t], ref, m), single_epoch=f1(raw, ref, m))
        out[t] = r
    return out


def frac(geoms, s):
    from rasterio import features
    H, W = s["shape"]; tr = s["tr"] * Affine.scale(1 / 3)
    if len(geoms) == 0:
        return np.zeros((H, W), "float32")
    r = features.rasterize(((g, 1) for g in geoms), out_shape=(3 * H, 3 * W), transform=tr, fill=0, dtype="uint8")
    return (r.reshape(H, 3, W, 3).sum(axis=(1, 3)) / 9.0).astype("float32")


def bdot_layers(site, s, bdot_dir):
    """Fraction of each 30 m pixel inside every BDOT10k land cover layer (OT_PT*_A)."""
    import geopandas as gpd
    from shapely.geometry import box
    H, W = s["shape"]; tr = s["tr"]
    bounds = (tr.c, tr.f - 30 * H, tr.c + 30 * W, tr.f)
    b2180 = gpd.GeoSeries([box(*bounds)], crs=s["crs"]).to_crs(2180).total_bounds
    out = {}
    for c in COUNTIES[site]:
        for f in glob.glob(str(pathlib.Path(bdot_dir) / c / "**" / "*__OT_PT*_A.shp"), recursive=True):
            code = f.split("__OT_")[1][:4]
            g = gpd.read_file(f, bbox=tuple(b2180))
            if len(g):
                g = g.set_crs(2180, allow_override=True).to_crs(s["crs"])
                out[code] = np.maximum(out.get(code, 0), frac(list(g.geometry), s))
    return out


def bdot(site, s, bdot_dir, epoch=2025):
    L = bdot_layers(site, s, bdot_dir)
    if not L:
        return dict(error="no BDOT10k layers found")
    ref_frac = np.clip(sum(L.get(k, 0) for k in REF_LAYERS), 0, 1)
    cover = np.clip(sum(L.values()), 0, 1)
    ok = s["area"] & (cover >= 0.99)
    ref = ref_frac >= 5 / 9 - 1e-6
    B = s["B"][epoch] & ok
    surplus = B & ~ref
    ha = lambda m: round(float(m.sum()) * 0.09, 1)
    eroded = ndi.binary_erosion(s["B"][epoch], structure=np.ones((3, 3), bool)) & ok
    edge = B & ~eroded
    n9 = np.rint(ref_frac * 9).astype(int)
    r = dict(evaluated_ha=ha(ok), series_ha=ha(B), reference_ha=ha(ref & ok), ratio=round(B.sum() / max((ref & ok).sum(), 1), 3),
             surplus_ha=ha(surplus), missed_ha=ha(ref & ok & ~B),
             # (a) how much of the surplus is partly built-up in the reference (1-4 of 9 sub-pixels) and how much is not at all
             surplus_by_reference_subpixels={str(k): ha(surplus & (n9 == k)) for k in range(5)},
             # (b) position: pixels on the edge of the series patches (removed by a one-pixel erosion) or in their interior
             surplus_edge_ha=ha(surplus & edge), surplus_interior_ha=ha(surplus & ~edge),
             series_edge_share=round(float(edge.sum() / max(B.sum(), 1)), 4),
             eroded_series_ha=ha(eroded), eroded_ratio=round(eroded.sum() / max((ref & ok).sum(), 1), 3),
             eroded_f1=f1(eroded, ref, ok)["f1"], series_f1=f1(s["B"][epoch], ref, ok)["f1"],
             # (c) land cover of the surplus area in BDOT10k: area inside each layer, summed over the surplus pixels
             surplus_area_by_bdot_class_ha={k: round(float((v * surplus).sum()) * 0.09, 1) for k, v in sorted(L.items())})
    tot = sum(r["surplus_area_by_bdot_class_ha"].values())
    r["surplus_area_by_bdot_class_pct"] = {k: round(100 * v / tot, 1) for k, v in r["surplus_area_by_bdot_class_ha"].items()} if tot else {}
    return r


def sample(folder, out, t0=1990, t1=2015, n=600, min_n=100, seed=42):
    from landcoverrewind import accuracy
    accuracy.main(["sample", "--results", str(folder), "--t0", str(t0), "--t1", str(t1), "--n", str(n), "--min-n", str(min_n),
                   "--seed", str(seed), "--out", str(out)])
    # copy for the interpreter without the map class, in random order (the full file is the key)
    import geopandas as gpd
    g = gpd.read_file(out, layer="sample")
    blind = g[["id", "ref", "geometry"]].sample(frac=1, random_state=seed).reset_index(drop=True)
    blind.to_file(str(out).replace(".gpkg", "_BLIND.gpkg"), driver="GPKG", layer="sample")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", required=True); ap.add_argument("--sites", nargs="+", required=True)
    ap.add_argument("--wsf"); ap.add_argument("--bdot")
    ap.add_argument("--wsf-grid", help="folder with <site>_wsf.npy: WSF Evolution on the site grid (takes precedence over --wsf)"); ap.add_argument("--out", default="review_checks.json")
    ap.add_argument("--samples", help="folder for the photointerpretation samples of the 1990-2015 change map")
    a = ap.parse_args()
    res = {}
    for site in a.sites:
        s = load_run(pathlib.Path(a.runs) / site)
        r = dict(software=s["meta"]["software"], area_km2=s["meta"]["area_km2"], clear_observations=obs(s))
        g = pathlib.Path(a.wsf_grid) / f"{site}_wsf.npy" if a.wsf_grid else None
        if a.wsf or (g is not None and g.exists()):
            r["wsf_evolution"] = wsf(s, a.wsf, g)
            r["wsf_source"] = "grid file " + g.name if g is not None and g.exists() else "DLR tiles"
        if a.bdot and site in COUNTIES:
            r["bdot10k_2025"] = bdot(site, s, a.bdot)
        if a.samples:
            pathlib.Path(a.samples).mkdir(parents=True, exist_ok=True)
            sample(pathlib.Path(a.runs) / site, pathlib.Path(a.samples) / f"{site}_change_1990_2015_sample.gpkg")
        res[site] = r
        print(site, "done", flush=True)
    json.dump(res, open(a.out, "w"), indent=1)
