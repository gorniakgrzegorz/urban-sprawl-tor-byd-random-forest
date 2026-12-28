
"""Run Land Cover Rewind for one North American square in both modes; store probabilities, series, time and peak memory."""
import sys, json, time, pathlib, resource, numpy as np
REPO = pathlib.Path(sys.argv[3]); sys.path.insert(0, str(REPO/"aplikacja"))
from odc.geo.geom import box
from landcoverrewind import pipeline, EPOCHS, __version__
name, defs, out = sys.argv[1], json.load(open(sys.argv[2])), pathlib.Path(sys.argv[4])/sys.argv[1]
b = defs["sites"][name]["bbox"]; geom = box(*b, "EPSG:4326")
modes = sys.argv[5:] or ["pretrained", "local"]
for m in modes:
    t0 = time.time(); (out/m).mkdir(parents=True, exist_ok=True)
    if m != modes[0] and not (out/m/"cache").exists():
        (out/m/"cache").symlink_to(out/modes[0]/"cache")
    w = pipeline.run(geom, EPOCHS, m, 0.65, str(out/m), None, 70, log=lambda x: print("  ", x, flush=True))
    gb = w["geobox"]
    np.savez_compressed(out/f"{m}.npz", **{f"p{t}": np.nan_to_num(w["P"][t], nan=-1).astype("float16") for t in w["P"]},
                        **{f"b{t}": w["B"][t] for t in w["B"]}, M=w["M"], obszar=w["area"],
                        transform=np.array(tuple(gb.affine)[:6]), shape=np.array(gb.shape))
    json.dump(dict(version=__version__, crs=str(gb.crs), time_s=round(time.time()-t0,1), skipped=w.get("skipped", []),
                   peak_rss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2), km2=float(w["area"].sum()*900/1e6)),
              open(out/f"{m}.json","w"))
    print(name, m, "done", round(time.time()-t0), "s", flush=True)
