"""Choose one 10 x 10 km square at the urban fringe of each city from WSF Evolution, before any run of the tool.
Rule: of the 24 squares of a 5 x 5 grid of 10 x 10 km squares centred on the urban-core square (that square excluded),
take the one with the largest area of new built-up land in 1990-2015 (first-settlement year > 1990 and <= 2015).
Usage: python select_fringe_squares.py squares_urban_cores.json <wsf_dir> squares_urban_fringe.json
Missing WSF Evolution tiles are downloaded from the DLR geoservice into <wsf_dir>."""
import sys, os, json, math, datetime, urllib.request, numpy as np, rasterio
from rasterio.windows import from_bounds
old = json.load(open(sys.argv[1]))["sites"]; W = sys.argv[2].rstrip("/") + "/"


def tile(lon, lat): return (int(math.floor(lon / 2) * 2), int(math.floor(lat / 2) * 2))


def get(t):
    f = f"{W}WSFevolution_v1_{t[0]}_{t[1]}.tif"
    if not os.path.exists(f):
        u = f"https://download.geoservice.dlr.de/WSF_EVO/files/WSFevolution_v1_{t[0]}_{t[1]}/WSFevolution_v1_{t[0]}_{t[1]}.tif"
        urllib.request.urlretrieve(u, f + ".part"); os.replace(f + ".part", f)
    return f


def read(b):
    out = None
    for t in {tile(x, y) for x in (b[0], b[2]) for y in (b[1], b[3])}:
        with rasterio.open(get(t)) as src:
            a = src.read(1, window=from_bounds(*b, transform=src.transform), boundless=True, fill_value=0); res = src.res
        out = a if out is None else np.where(out > 0, out, a[:out.shape[0], :out.shape[1]])
    return out, res


sel, rows = {}, []
for name, s in old.items():
    lon, lat = s["centre_lon"], s["centre_lat"]; dy = 0.045; dx = dy / math.cos(math.radians(lat)); best = None
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i == 0 and j == 0: continue
            c = (lon + 2 * dx * i, lat + 2 * dy * j); b = (c[0] - dx, c[1] - dy, c[0] + dx, c[1] + dy)
            a, res = read(b); px = res[0] * res[1] * 111.32e3 * 110.57e3 * math.cos(math.radians(c[1])) / 1e4
            new = float(((a > 1990) & (a <= 2015)).sum() * px); b90 = float(((a > 0) & (a <= 1990)).sum() * px); b15 = float(((a > 0) & (a <= 2015)).sum() * px)
            rows.append((name, i, j, round(new), round(b90), round(b15)))
            if best is None or new > best[0]: best = (new, i, j, c, b, b90, b15)
    new, i, j, c, b, b90, b15 = best
    sel[name + "_fringe"] = dict(centre_lon=round(c[0], 6), centre_lat=round(c[1], 6), bbox=[round(v, 6) for v in b], offset_squares_east=i, offset_squares_north=j,
                                 wsf_new_ha_1990_2015=round(new), wsf_built_ha_1990=round(b90), wsf_built_ha_2015=round(b15))
json.dump(dict(written_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), sites=sel, candidates=rows), open(sys.argv[3], "w"), indent=1)
