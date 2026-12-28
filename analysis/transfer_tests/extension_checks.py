"""Extension checks of December 2026 for groups of areas evaluated with fetch_masks.py and sens2.py:
(1) 60 combinations of threshold x extent mask x accumulation against WSF Evolution,
(2) comparison of the series, WSF Evolution and GISD30 (Zhang et al., 2022, doi:10.5194/essd-14-1831-2022),
(3) feature-set variants: models refitted on the stored training points of the pretrained model,
(4) all 16 variants and two no-change maps against both references, with 1990 areas and new built-up area,
(5) paired block bootstrap (1000 resamples) of the mean per-epoch F1 difference between the series and each no-change map,
(6) confidence interval of the default growth difference for block sizes of 17, 33 and 65 pixels (1000 resamples).
Usage: python extension_checks.py <out_dir> <wsf_dir> <gisd30_tile_dir> <label>=<eval_out_dir> [...]
<eval_out_dir> holds <site>/gotowy.npz, masks.npz, gotowy/cache/features_*.npy, lokalny/local_model_binary.joblib."""
import sys, json, glob, pathlib, itertools, numpy as np, pandas as pd, joblib, rasterio
from rasterio.warp import reproject, Resampling
from sklearn.ensemble import RandomForestClassifier
REPO = pathlib.Path(__file__).resolve().parents[2]   # repository root
sys.path.insert(0, str(REPO / "analysis")); sys.path.insert(0, str(REPO / "aplikacja"))
import common
from sens import series_from, f1
from landcoverrewind import model, pipeline
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); common.REF = pathlib.Path(sys.argv[2]); GISD = pathlib.Path(sys.argv[3])
groups = dict(a.split("=", 1) for a in sys.argv[4:])
EPW = [1985, 1990, 1995, 2000, 2005, 2010, 2015]
CODE = {1985: 1, 1990: 2, 1995: 3, 2000: 4, 2005: 5, 2010: 6, 2015: 7, 2020: 8}   # GISD30: 0 pervious, 1 before 1985, 2 = 1985-1990 ... 8 = 2015-2020
SETS = {"all 18 (default)": list(range(18)), "no GLCM texture": [i for i in range(18) if i not in (12, 13)], "no spring features": list(range(14)),
        "18 + NDVI amplitude": list(range(19)), "summer bands + indices only": list(range(12))}
rf_pre, _ = model.load(pipeline.PRETRAINED[0])
z = np.load(REPO / "aplikacja" / "models" / "rf_pretrained_2025_binary_points.npz")
RF = {n: RandomForestClassifier(n_estimators=300, max_features=4, min_samples_leaf=1, n_jobs=-1, random_state=42, oob_score=True).fit(z["X"][:, i], z["y"]) for n, i in SETS.items()}
print({n: round(r.oob_score_, 4) for n, r in RF.items()}, flush=True)

def gisd_on_grid(s):
    dst = np.zeros(s["shape"], "uint8"); used = []
    for f in sorted(GISD.glob("*.tif")):
        tmp = np.zeros(s["shape"], "uint8")
        with rasterio.open(f) as src:   # 0 (pervious) declared as nodata so that the warper leaves it at 0
            reproject(rasterio.band(src, 1), tmp, dst_transform=s["tr"], dst_crs=s["crs"], resampling=Resampling.nearest, src_nodata=0, dst_nodata=0)
        if tmp.any(): used.append(f.name)
        dst = np.where(dst > 0, dst, tmp)
    return dst, used

def ev(B, R, m):
    a = lambda X, t: X[t][m].sum() * 0.09
    return dict(mean_f1=100 * float(np.mean([f1(B[t], R[t], m) for t in EPW])), f1_first=100 * float(f1(B[1985], R[1985], m)),
                growth_map=100 * (a(B, 2015) / a(B, 1990) - 1), growth_ref=100 * (a(R, 2015) / a(R, 1990) - 1),
                new_map_ha=a(B, 2015) - a(B, 1990), new_ref_ha=a(R, 2015) - a(R, 1990), change_f1=100 * float(f1(B[2015] & ~B[1990], R[2015] & ~R[1990], m)))

fact, prod, feat, var, pair, blk = [], [], [], [], [], []
NBOOT = 1000

def block_stats(X, R, m, ids, k):
    return {t: (np.bincount(ids, (X[t] & R[t])[m], k), np.bincount(ids, (X[t] & ~R[t])[m], k), np.bincount(ids, (~X[t] & R[t])[m], k)) for t in EPW}

def mean_f1_sel(st, sel):
    f = lambda a, b, c: 2 * a / (2 * a + b + c) if a else 0.0
    return float(np.mean([f(*(v[sel].sum() for v in st[t])) for t in EPW]))

def paired_ci(B, N, R, m, shape, size=33, seed=42):
    ids = common.block_ids(shape, size)[m]; k = ids.max() + 1; used = np.unique(ids)
    sb, sn = block_stats(B, R, m, ids, k), block_stats(N, R, m, ids, k); rng = np.random.default_rng(seed)
    d = []
    for _ in range(NBOOT):
        sel = rng.choice(used, used.size); d.append(100 * (mean_f1_sel(sb, sel) - mean_f1_sel(sn, sel)))
    return 100 * (mean_f1_sel(sb, used) - mean_f1_sel(sn, used)), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))

def growth_ci(B, R, m, shape, size, seed=42):
    ids = common.block_ids(shape, size)[m]; k = ids.max() + 1; used = np.unique(ids); rng = np.random.default_rng(seed)
    a = [np.bincount(ids, X[t][m], k) for X in (B, R) for t in (1990, 2015)]; d = []
    for _ in range(NBOOT):
        sel = rng.choice(used, used.size); b0, b1, r0, r1 = (x[sel].sum() for x in a); d.append(100 * (b1 / b0 - 1) - 100 * (r1 / r0 - 1))
    return float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)), int(used.size)
for label, d0 in groups.items():
    for d in sorted(pathlib.Path(d0).iterdir()):
        if not (d / "gotowy.json").exists(): continue
        s = d.name; common.OUT = d.parent; st = common.load_site(s, "gotowy"); a = st["area"]
        F = {int(f.split("features_")[1][:4]): np.load(f).astype("float32") for f in glob.glob(str(d / "gotowy/cache/features_*_*.npy"))}
        pp = {t: model.predict(rf_pre, F[t])[list(rf_pre.classes_).index(1)] for t in F}
        mk = np.load(d / "masks.npz"); thr = 5 / 9 - 1e-9
        masks = {"IO 2017|2023 >=5/9": st["M"], "IO 2017|2023 any": (mk["io2017"] > 0) | (mk["io2024"] > 0), "IO 2023 >=5/9": mk["io2024"] >= thr,
                 "WorldCover >=5/9": mk["wc2021"] >= thr, "WorldCover any": mk["wc2021"] > 0, "none": None}
        w = common.wsf_on_grid(st); Wf = {t: (w > 0) & (w <= t) for t in EPW}
        g, used = gisd_on_grid(st); G = {t: (g > 0) & (g <= c) for t, c in CODE.items()}
        B = series_from(pp, 0.65, st["M"]); assert all(np.array_equal(B[t], st["b"][t]) for t in st["b"]), s
        for tau, mk_, mono in itertools.product((0.45, 0.55, 0.65, 0.75, 0.85), masks, (True, False)):
            e = ev(series_from(pp, tau, masks[mk_], mono), Wf, a)
            fact.append(dict(site=s, region=label, tau=tau, mask=mk_, accumulation=mono, **e, growth_err=e["growth_map"] - e["growth_ref"]))
        ha = lambda X, t: X[t][a].sum() * 0.09; gr = lambda X: 100 * (ha(X, 2015) / ha(X, 1990) - 1)
        mf = lambda X, Y: 100 * float(np.mean([f1(X[t], Y[t], a) for t in EPW])); nw = lambda X: X[2015] & ~X[1990]
        prod.append(dict(site=s, region=label, area_km2=a.sum() * 900 / 1e6, built1990_series_ha=ha(B, 1990), built2015_series_ha=ha(B, 2015), built1990_wsf_ha=ha(Wf, 1990), built2015_wsf_ha=ha(Wf, 2015),
            built1990_gisd_ha=ha(G, 1990), built2015_gisd_ha=ha(G, 2015), built2025_series_ha=ha(B, 2025), growth_series=gr(B), growth_wsf=gr(Wf), growth_gisd=gr(G),
            f1_series_wsf=mf(B, Wf), f1_series_gisd=mf(B, G), f1_wsf_gisd=mf(Wf, G), f1_nochangeM_wsf=mf({t: st["M"] for t in EPW}, Wf), f1_nochangeM_gisd=mf({t: st["M"] for t in EPW}, G),
            f1_new_series_wsf=100 * float(f1(nw(B), nw(Wf), a)), f1_new_series_gisd=100 * float(f1(nw(B), nw(G), a)), f1_new_wsf_gisd=100 * float(f1(nw(Wf), nw(G), a)), gisd_tiles=";".join(used)))
        for n, idx in SETS.items():
            p = {}
            for t, Fm in F.items():
                A = Fm[idx].reshape(len(idx), -1).T; ok = np.isfinite(A).all(1); pr = np.full(A.shape[0], np.nan, "float32")
                pr[ok] = RF[n].predict_proba(A[ok])[:, list(RF[n].classes_).index(1)]; p[t] = pr.reshape(Fm.shape[1:])
            e = ev(series_from(p, 0.65, st["M"]), Wf, a); feat.append(dict(site=s, region=label, variant=n, oob=float(RF[n].oob_score_), **e, growth_err=e["growth_map"] - e["growth_ref"]))
        # (4) variants against both references
        rl = joblib.load(d / "lokalny" / "local_model_binary.joblib"); pl = {t: model.predict(rl, F[t])[list(rl.classes_).index(1)] for t in F}
        V = {"default": B}
        for tau in (0.45, 0.55, 0.75, 0.85): V[f"tau = {tau}"] = series_from(pp, tau, st["M"])
        for k_ in ("IO 2017|2023 any", "IO 2023 >=5/9", "WorldCover >=5/9", "WorldCover any", "none"): V[f"mask: {k_}"] = series_from(pp, 0.65, masks[k_])
        V["no accumulation"] = series_from(pp, 0.65, st["M"], False); V["local model"] = series_from(pl, 0.65, st["M"])
        for n, idx in SETS.items():
            if n == "all 18 (default)": continue
            p = {}
            for t, Fm in F.items():
                A = Fm[idx].reshape(len(idx), -1).T; ok = np.isfinite(A).all(1); pr = np.full(A.shape[0], np.nan, "float32")
                pr[ok] = RF[n].predict_proba(A[ok])[:, list(RF[n].classes_).index(1)]; p[t] = pr.reshape(Fm.shape[1:])
            V[f"features: {n}"] = series_from(p, 0.65, st["M"])
        NM = {t: st["M"] for t in EPW}; N15 = {t: B[2015] for t in EPW}
        V["no change: mask M"] = NM; V["no change: 2015 series state"] = N15
        for rname, R in (("WSF", Wf), ("GISD30", G)):
            for vn, X in V.items():
                e = ev(X, R, a); var.append(dict(site=s, region=label, reference=rname, variant=vn, **e, growth_err=e["growth_map"] - e["growth_ref"], built1990_map_ha=ha(X, 1990), built1990_ref_ha=ha(R, 1990)))
            for nn, N in (("mask M", NM), ("2015 series state", N15)):
                dd, lo, hi = paired_ci(B, N, R, a, st["shape"]); pair.append(dict(site=s, region=label, reference=rname, null=nn, d_mean_f1=dd, ci_lo=lo, ci_hi=hi))
        for size in (17, 33, 65):
            lo, hi, nb = growth_ci(B, Wf, a, st["shape"], size); blk.append(dict(site=s, region=label, block_px=size, blocks=nb, ci_lo=lo, ci_hi=hi, growth_err=gr(B) - gr(Wf)))
        print(label, s, "ok", flush=True)
pd.DataFrame(fact).to_csv(out / "factorial_60.csv", index=False); pd.DataFrame(prod).to_csv(out / "three_products.csv", index=False); pd.DataFrame(feat).to_csv(out / "feature_variants.csv", index=False)
pd.DataFrame(var).to_csv(out / "variants_two_references.csv", index=False); pd.DataFrame(pair).to_csv(out / "paired_null.csv", index=False); pd.DataFrame(blk).to_csv(out / "block_size.csv", index=False)
