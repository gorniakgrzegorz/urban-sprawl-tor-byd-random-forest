"""Four-class land cover maps as homogeneous polygons in a GeoPackage.

Each polygon is one connected patch of pixels of a single class (4-connectivity: pixels joined by
an edge), so polygon outlines follow pixel edges and class areas equal the raster areas exactly.
No smoothing or minimum mapping unit is applied.

A finished run can be vectorised afterwards:
  python -m landcoverrewind.vector --results DIR [--out land_cover_4class.gpkg] [--epochs 1990 2025]
"""
from __future__ import annotations
import pathlib
import re
import numpy as np

FILE_NAME = "land_cover_4class.gpkg"
CLASSES = {1: ("built-up", "zabudowa"), 2: ("trees and forest", "lasy i drzewa"), 3: ("water", "wody"),
           4: ("other", "pozostałe")}


def polygons(a, transform, crs, epoch=None, nodata=0):
    """Polygons of connected same-class pixels of the class raster `a` (values 1-4, `nodata` skipped).

    Returns a GeoDataFrame with the columns epoch, class, name_en, name_pl, area_ha, geometry,
    sorted by class and decreasing area. `crs` must be projected in metres for area_ha to be valid.
    """
    import geopandas as gpd
    from rasterio.features import shapes
    from shapely.geometry import shape
    a = np.ascontiguousarray(a, dtype="uint8")
    rec = [(int(v), shape(g)) for g, v in shapes(a, mask=a != nodata, connectivity=4, transform=transform)]
    g = gpd.GeoDataFrame({"class": [v for v, _ in rec]}, geometry=[s for _, s in rec], crs=crs)
    g.insert(0, "epoch", epoch)
    g["name_en"] = g["class"].map(lambda c: CLASSES.get(c, ("", ""))[0])
    g["name_pl"] = g["class"].map(lambda c: CLASSES.get(c, ("", ""))[1])
    g["area_ha"] = (g.geometry.area / 1e4).round(4)
    g = g.sort_values(["class", "area_ha"], ascending=[True, False], kind="stable").reset_index(drop=True)
    return g[["epoch", "class", "name_en", "name_pl", "area_ha", "geometry"]]


def write_gpkg(maps, transform, crs, path, area=None, log=print):
    """Write one layer `land_cover_<epoch>` per map of `maps` ({epoch: class raster}) to the GeoPackage `path`.

    `area` (bool raster) limits the polygons to the study area. An existing file is replaced.
    Returns {layer name: number of polygons}; epochs without any valid pixel are skipped.
    """
    path = pathlib.Path(path)
    if path.exists():
        path.unlink()
    layers = {}
    for t in sorted(maps):
        a = maps[t] if area is None else np.where(area, maps[t], 0)
        g = polygons(a, transform, crs, epoch=int(t))
        if g.empty:
            log(f"  land cover polygons {t}: no valid pixels, layer skipped")
            continue
        name = f"land_cover_{t}"
        g.to_file(path, layer=name, driver="GPKG", mode="a" if path.exists() else "w")
        layers[name] = len(g)
        log(f"  land cover polygons {t}: {len(g)} polygons")
    return layers


def from_results(results, out=None, epochs=None, log=print):
    """Vectorise the land_cover_4class_<epoch>.tif rasters of a finished run folder."""
    import rasterio
    results = pathlib.Path(results)
    files = {int(m.group(1)): p for p in sorted(results.glob("land_cover_4class_*.tif"))
             if (m := re.fullmatch(r"land_cover_4class_(\d{4})\.tif", p.name))}
    if epochs:
        files = {t: p for t, p in files.items() if t in set(epochs)}
    if not files:
        raise FileNotFoundError(f"no land_cover_4class_<epoch>.tif in {results}")
    maps, transform, crs = {}, None, None
    for t, p in files.items():
        with rasterio.open(p) as d:
            maps[t] = d.read(1)
            if transform is None:
                transform, crs = d.transform, d.crs
            elif d.transform != transform or d.crs != crs or maps[t].shape != next(iter(maps.values())).shape:
                raise ValueError(f"{p.name} is on a different grid than the other rasters")
    return write_gpkg(maps, transform, crs, pathlib.Path(out) if out else results / FILE_NAME, log=log)


if __name__ == "__main__":
    import argparse
    import sys
    ap = argparse.ArgumentParser(description="Land cover rasters of a finished run as homogeneous polygons (GeoPackage)")
    ap.add_argument("--results", required=True, help="folder with land_cover_4class_<epoch>.tif")
    ap.add_argument("--out", default=None, help=f"output GeoPackage (default: RESULTS/{FILE_NAME})")
    ap.add_argument("--epochs", nargs="+", type=int, default=None, help="epochs to vectorise (default: all)")
    args = ap.parse_args()
    try:
        from_results(args.results, args.out, args.epochs)
    except (FileNotFoundError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
