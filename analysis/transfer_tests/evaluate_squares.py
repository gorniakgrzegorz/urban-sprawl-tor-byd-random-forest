
"""Run analysis/fetch_masks.py and analysis/sens2.py of the repository, unchanged, on the North American squares.
Only paths are redirected: common.OUT -> folder with the runs, common.REF -> folder with the WSF Evolution tiles."""
import sys, os, json, pathlib, runpy
repo, runs, wsf, work = (pathlib.Path(a) for a in sys.argv[1:5]); step = sys.argv[5]; sites = sys.argv[6:]
ev = work/"out"; ev.mkdir(parents=True, exist_ok=True)
for s in sites:   # layout expected by the scripts (names of version 1.1.0: gotowy = pretrained, lokalny = local)
    d = ev/s; d.mkdir(exist_ok=True)
    for a, b in (("gotowy", "pretrained"), ("lokalny", "local")):
        for suf in ("", ".npz"):
            if not (d/(a+suf)).exists(): (d/(a+suf)).symlink_to(runs/s/(b+suf))
        m = json.load(open(runs/s/(b+".json")))
        json.dump(dict(crs=m["crs"], czas_s=m["time_s"], pominiete=m["skipped"]), open(d/(a+".json"), "w"))
sys.path.insert(0, str(repo/"analysis")); sys.path.insert(0, str(repo/"aplikacja"))
import common
common.OUT = ev; common.REF = wsf
os.chdir(work)
if step == "masks":
    sys.argv = ["fetch_masks.py"] + sites
    runpy.run_path(str(repo/"analysis"/"fetch_masks.py"), run_name="__main__")
else:
    runpy.run_path(str(repo/"analysis"/"sens2.py"), run_name="__main__")
