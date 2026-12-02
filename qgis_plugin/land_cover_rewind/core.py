"""Pure logic of the Land Cover Rewind QGIS plugin, with no QGIS or Qt imports.

Everything here is standard-library only so it can be unit-tested outside QGIS.
The plugin runs the project's command-line tool (``landcoverrewind_cli.py``) in a
separate process and loads the GeoTIFF results it writes; this module builds that
command, validates the parameters, parses progress and describes the output
layers and their colours.
"""
from __future__ import annotations

import datetime
import json
import os
import re

EPOCHS = [1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025]
MODES = ("pretrained", "local")

# progress lines printed by the CLI look like "[ 42%] epoch 2000 (3/9)"
_PROGRESS_RE = re.compile(r"\[\s*(\d{1,3})\s*%\]\s*(.*)")

# colours of the result maps (RGB), matching the project figures
BUILTUP_CLASSES = [(1, (179, 38, 30), "Built-up / Zabudowa")]
LC4_CLASSES = [
    (1, (179, 38, 30), "Built-up / Zabudowa"),
    (2, (77, 175, 74), "Trees and forest / Lasy i drzewa"),
    (3, (49, 130, 189), "Water / Woda"),
    (4, (255, 232, 166), "Other / Pozostałe"),
]


def parse_progress(line):
    """Return (percent:int, text:str) for a CLI progress line, else (None, stripped line)."""
    m = _PROGRESS_RE.search(line or "")
    if not m:
        return None, (line or "").strip()
    pct = max(0, min(100, int(m.group(1))))
    return pct, m.group(2).strip()


def validate_params(epochs, threshold, max_cloud, mode):
    """Raise ValueError if any parameter is outside the range the CLI accepts."""
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}, got {mode!r}")
    if not epochs:
        raise ValueError("choose at least one epoch")
    year_now = datetime.date.today().year
    bad = [e for e in epochs if e < 1985 or e > year_now]
    if bad:
        raise ValueError(f"epochs {bad} are outside 1985-{year_now} "
                         "(Landsat MSS years 1975 and 1980 are not supported here)")
    if not 0 < float(threshold) < 1:
        raise ValueError("threshold must lie between 0 and 1")
    if not 0 < int(max_cloud) <= 100:
        raise ValueError("maximum cloud cover must lie between 1 and 100")


def normalize_epochs(epochs):
    """Sorted unique list of integer epochs."""
    return sorted({int(e) for e in epochs})


def build_command(interpreter, cli_path, aoi_path, out_dir, epochs,
                  mode="pretrained", threshold=0.65, max_cloud=70, crs=None, lang="pl"):
    """Build the argument list for ``landcoverrewind_cli.py``.

    interpreter: Python executable; cli_path: path to landcoverrewind_cli.py;
    aoi_path: GPKG/GeoJSON/SHP with the area; out_dir: output folder.
    Returns an argument list suitable for QProcess (no shell).
    """
    epochs = normalize_epochs(epochs)
    validate_params(epochs, threshold, max_cloud, mode)
    for label, value in (("interpreter", interpreter), ("cli_path", cli_path),
                         ("aoi_path", aoi_path), ("out_dir", out_dir)):
        if not value:
            raise ValueError(f"{label} is required")
    cmd = [str(interpreter), str(cli_path),
           "--file", str(aoi_path),
           "--out", str(out_dir),
           "--mode", str(mode),
           "--threshold", str(float(threshold)),
           "--max-cloud", str(int(max_cloud)),
           "--lang", str(lang),
           "--epochs", *[str(e) for e in epochs]]
    if crs:
        cmd += ["--crs", str(crs)]
    return cmd


def bbox_geojson(xmin, ymin, xmax, ymax):
    """GeoJSON FeatureCollection (lon/lat, EPSG:4326) with one rectangular polygon.

    Used when the user draws the area of interest on the map canvas.
    """
    xmin, ymin, xmax, ymax = float(xmin), float(ymin), float(xmax), float(ymax)
    if xmax <= xmin or ymax <= ymin:
        raise ValueError("the rectangle is empty (need xmax > xmin and ymax > ymin)")
    ring = [[xmin, ymin], [xmax, ymin], [xmax, ymax], [xmin, ymax], [xmin, ymin]]
    return json.dumps({
        "type": "FeatureCollection",
        "features": [{"type": "Feature", "properties": {},
                      "geometry": {"type": "Polygon", "coordinates": [ring]}}],
    })


def project_dir(cli_path):
    """Folder that holds landcoverrewind_cli.py (and the landcoverrewind package)."""
    return os.path.dirname(os.path.abspath(cli_path)) if cli_path else ""


def requirements_path(cli_path):
    """Path to requirements.txt next to the CLI, if the CLI path is known (may not exist)."""
    d = project_dir(cli_path)
    return os.path.join(d, "requirements.txt") if d else ""


def dedupe(seq):
    """De-duplicated list keeping first-seen order; empty/None entries dropped."""
    out = []
    for x in seq:
        if x and x not in out:
            out.append(x)
    return out


def find_cli(search_dirs):
    """Return the first existing landcoverrewind_cli.py under the given directories, else None.

    Looks in each directory itself and in an ``aplikacja`` subfolder (the repo layout).
    """
    for d in search_dirs:
        if not d:
            continue
        for cand in (os.path.join(d, "landcoverrewind_cli.py"),
                     os.path.join(d, "aplikacja", "landcoverrewind_cli.py")):
            if os.path.isfile(cand):
                return cand
    return None


def result_layers(out_dir, epochs):
    """Describe the GeoTIFFs a finished run writes, those that exist on disk.

    Returns a list of dicts: {path, kind, year, title}. kind is one of
    'built_up', 'land_cover_4class', 'first_detection'.
    """
    epochs = normalize_epochs(epochs)
    out = []
    for y in epochs:
        p = os.path.join(out_dir, f"built_up_{y}.tif")
        if os.path.isfile(p):
            out.append(dict(path=p, kind="built_up", year=y, title=f"Built-up {y}"))
    for y in epochs:
        p = os.path.join(out_dir, f"land_cover_4class_{y}.tif")
        if os.path.isfile(p):
            out.append(dict(path=p, kind="land_cover_4class", year=y, title=f"Land cover {y}"))
    fd = os.path.join(out_dir, "first_detection_epoch.tif")
    if os.path.isfile(fd):
        out.append(dict(path=fd, kind="first_detection", year=None, title="First detection epoch"))
    return out


VECTOR_FILE = "land_cover_4class.gpkg"


def vector_layers(out_dir, epochs):
    """Describe the polygon layers of land_cover_4class.gpkg (written by landcoverrewind 1.5.0 and newer).

    Returns a list of dicts {path, layer, kind, year, title} for the requested epochs that exist in
    the file; an empty list when the file is missing (older tool, or a run with --no-vector).
    A GeoPackage is an SQLite database, so the layer names are read with the standard library.
    """
    import sqlite3
    path = os.path.join(out_dir, VECTOR_FILE)
    if not os.path.isfile(path):
        return []
    try:
        con = sqlite3.connect(path)
        try:
            names = {r[0] for r in con.execute("SELECT table_name FROM gpkg_contents")}
        finally:
            con.close()
    except sqlite3.Error:
        return []
    out = []
    for y in normalize_epochs(epochs):
        name = f"land_cover_{y}"
        if name in names:
            out.append(dict(path=path, layer=name, kind="land_cover_polygons", year=y,
                            title=f"Land cover polygons {y}"))
    return out


_FAILED_EPOCH_RE = re.compile(r"epoch (\d{4}) could not be computed")
_MISSING_EPOCHS_RE = re.compile(r"warning: epochs \[([\d,\s]+)\] could not be computed")


def failed_epochs(log_text):
    """Epochs the tool reported as not computed (landcoverrewind 1.5.1 stops on the first one).

    Returns a sorted list of years found in the log, empty when the run failed for another reason.
    """
    text = log_text or ""
    years = {int(y) for y in _FAILED_EPOCH_RE.findall(text)}
    for group in _MISSING_EPOCHS_RE.findall(text):
        years.update(int(y) for y in re.findall(r"\d{4}", group))
    return sorted(years)
