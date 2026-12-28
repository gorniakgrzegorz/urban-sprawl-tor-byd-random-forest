# Analysis scripts for the sensitivity study

Scripts and result files behind the manuscript "Land Cover Rewind: an open tool for reconstructing built-up land from the Landsat archive and assessing the sensitivity of relative growth". They use the `landcoverrewind` package from the neighbouring `aplikacja` folder.

## Order of execution

| Step | Script | Output |
|---|---|---|
| 1 | `python run_site.py <site>` for torun, bydgoszcz, olsztyn, opole, rzeszow, zielona_gora, brno | `out/<site>/{gotowy,lokalny}.npz` and pipeline outputs (directory names: gotowy = pretrained, lokalny = local) |
| 2 | `python fetch_masks.py <sites…>` | `out/<site>/masks.npz` (IO LULC 2017, 2024 and ESA WorldCover 2021 built-up fractions) |
| 3 | `python eval_series.py` | `series_eval.json`: per-epoch confusion matrices, PA, UA, F1 and block-bootstrap CIs against WSF Evolution and series A |
| 4 | `python sens2.py` | `sensitivity2.json`: threshold, mask, rule and teacher variants, two no-change maps, change metrics with CIs, paired bootstrap of the F1 difference |
| 5 | `python ablation.py` | `ablation.json`: retrained models with feature subsets |
| 6 | `python a6.py` | `a6.json`: cloud-limit test and repeated runs on a 9.1 km² area |
| 7 | `python bdot_eval.py` | `bdot_eval.json`: agreement of the 2020 and 2025 epochs with the official topographic database BDOT10k (six Polish sites) for all variants, paired bootstrap against mask M, building-footprint area inside built-up pixels, provenance of the reference objects |
| 8 | `python sdg_sites.py` | `out_sdg/sdg_summary.json` and `out_sdg/sdg_distance.json` (copies in this folder), cell layers and figures: SDG indicator 11.3.1 for Toruń and Bydgoszcz from the series (pretrained model) and the GUS NSP 2011/2021 1 km grids (`data/nsp/`). The city area is the rasterised boundary of the 30 m series (polygonised), not the official boundary polygon. `sdg_distance.json`: median distance of cell centroids from the centroid of the city polygon for cells with a growing and a declining population (cells >= 99% inside the city, >= 100 inhabitants in 2011, population in 2021; |PGR| >= 0.0013 per year) |
| 9 | `python results2.py` | `results.json` and Figures 2–4 |

`sens.py` holds the series rule used by the other scripts. `eq_compare.json` records the bit-identical comparison of versions 1.1.0 and 1.2.0.

## Input data not included

Place them under `data/`: `wsf_evolution/WSFevolution_v1_<lon>_<lat>.tif` (DLR, CC BY 4.0; tiles 14–22° E, 48–52° N), `series_A/*.tif` and `boundaries/*.gpkg` (reference implementation, Zenodo 10.5281/zenodo.24155226 and 10.5281/zenodo.24076776). `nsp/nsp_2011_wycinek_oba_miasta.gpkg` and `nsp/nsp_2021_wycinek_oba_miasta.gpkg` are the GUS census 1 km grids cut to the two cities (fields `code`, `tot`; Geostatistics Portal resources 18337 and 24532). `bdot10k/<TERYT>/` holds the unzipped county SHP exports of BDOT10k (schema 2021, export of 3 October 2026; counties 0461, 0463, 0809, 0862, 1609, 1661, 1816, 1863, 2814, 2862) from https://opendata.geoportal.gov.pl/bdot10k/schemat2021/SHP/<voivodeship>/<TERYT>_SHP.zip (GUGiK, free use). Landsat, IO LULC and ESA WorldCover are read from Microsoft Planetary Computer by the package.

## Note on versions

The site runs reported in the manuscript were produced with landcoverrewind 1.1.0 (Polish file names); these scripts are adapted to the 1.2.0 names. Version 1.2.0 reproduces the 1.1.0 outputs bit for bit in the tested epochs 1990 and 2025 (`eq_compare.json`), and `sens2.py` asserts that the series recomputed with 1.2.0 equal the stored 1.1.0 series for all seven sites.

Version 1.3.0 adds the `population` module and `pipeline.run_sdg`; the modules that compute the series (`data`, `features`, `model`, `series`) are identical to 1.2.0, so the series outputs are unchanged. `sdg_sites.py` requires 1.3.0.

IO LULC years: the variant names and the mask keys use "2024" (e.g. `IO 2024 >=5/9`, `io2024`), because the runs requested the year 2024; the Planetary Computer collection io-lulc-annual-v02 ends with the 2023 map, which is what a 2024 search returns. All these masks are therefore built from the IO LULC 2017 and 2023 maps (checked: identical arrays). Version 1.3.0 selects maps by their start year and requests 2023.

## Version 1.4.0 additions

- `accuracy_demo.py` → `accuracy_demo.json`: error-adjusted built-up area of the 2025 epoch in the six Polish areas with `landcoverrewind.accuracy` (stratified sample of 600 pixels, at least 100 per class, seed 42, reference labels from BDOT10k built-up, transport areas and squares; comparison with the full BDOT10k reference area; empirical coverage of the 95% interval over 200 further samples). Uses `bdot_ref.py` (reference construction of `bdot_eval.py`; BDOT10k county exports in `data/bdot10k`, not redistributed).
- `multiscale_demo.py` → `multiscale_demo.json`: agreement of new built-up land 1990–2015 with WSF Evolution in blocks of 1, 3, 10 and 33 pixels and for the whole area.
- `memory_run.py` → `memory_run_9km2.json`, `memory_run_torun_city.json`: wall time and peak resident memory of the command line (nine epochs, default settings) on a Linux machine with 2 cores and 8 GB of memory; polygon export of the finished runs timed separately.

## Version 1.5.1 additions (checks after the internal reviews of 1 December 2026)

- `eq_compare_1.5.0_1.5.1.json`: run of the example area (9.1 km², nine epochs) with versions 1.5.0 and 1.5.1; all 28 rasters, the polygons and the metrics table are identical; 1.5.1 adds nine `clear_observations_<epoch>.tif` rasters.
- `review_checks.py` → `review_checks.json`: for run folders of version 1.5.1, the distribution of clear summer observations per pixel, F1 against WSF Evolution by classes of that number, the partition of the 2025 built-up area lying outside the BDOT10k reference, and a stratified sample of the 1990–2015 change map for photointerpretation (with a blind copy).
- `sdg_thresholds.py` → `sdg_thresholds.json`: sensitivity of the cell-level SDG 11.3.1 results to the three thresholds of the population module.
- `review_checks_colab.ipynb`: Google Colab notebook that runs the seven areas with version 1.5.1 (repeated timing, progress bars), reads WSF Evolution and the reference series A from the authors' Google Earth Engine assets on the grid of each area (DLR tiles for areas outside the asset), downloads BDOT10k and runs `review_checks.py` (option `--wsf-grid`).
- `timing_1.5.1.json`: wall time and peak resident memory of the 1.5.1 command line on a Linux machine with 2 cores and 8 GB of memory; polygon export of the finished runs timed separately.
- `review_checks_7sites.json`: results of `review_checks.py` for the seven areas (version 1.5.1, epochs 1985–2025), with the provenance of every part in `_provenance`; `series_a_check_1.5.1.json`: side check against series A read from the Earth Engine assets (stack v3), which differ from the deposited series A rasters used in the article (see `_note`).
- `timing_1.5.1_colab.json`: three timed runs per area on a Google Colab machine (2 CPUs, 13.6 GB); three runs that skipped the 2025 epoch are marked invalid.
- `fig_runtime_151.py`: Figure 2 of the article (`Figure_2_runtime_1.5.1.*`) and the regression of run time against area for version 1.5.1 (`runtime_fit_1.5.1.json`) from the two timing files.
- `bdot_state_check_colab.ipynb`: Google Colab notebook that compares the class of the series with the class read from BDOT10k (built-up areas, transport areas and squares) in the five most recent epochs (2005–2025) of the six Polish areas: a simple random sample of 100 pixels per area and epoch with Wilson intervals, the same measures for all pixels, and the share of new built-up land between consecutive epochs that lies in the BDOT10k built-up class today. It reuses finished runs of version 1.5.1 and downloads the county BDOT10k files.
- `bdot_state_check.json`: results of `bdot_state_check_colab.ipynb` of 8 December 2026 for the six Polish areas (3000 sampled pixels, all-pixel comparison, new built-up land of consecutive epochs against BDOT10k), with settings, library versions and the version years of the BDOT10k objects.

## Correction of the Rzeszów reference and transfer tests (28 December 2026)

- The WSF Evolution reference of the Rzeszów square was read from one tile (22_50) of the four that the square lies on (20_48, 20_50, 22_48, 22_50). The Rzeszów rows evaluated against WSF Evolution were recomputed with all four tiles in `sensitivity2.json`, `series_eval.json`, `ablation.json`, `multiscale_demo.json` and the derived values in `results.json`. The series itself and all rows of the other six areas are unchanged. Place every tile that intersects an area under `data/wsf_evolution/`; `common.wsf_on_grid` mosaics all tiles found there.
- `transfer_tests/squares_urban_cores.json`, `transfer_tests/squares_urban_fringe.json`: ten 10 × 10 km squares in Phoenix, Raleigh, Minneapolis, Calgary and Ottawa. `select_fringe_squares.py` holds the rule for the fringe squares (largest new built-up area 1990–2015 in WSF Evolution among the 24 squares around the urban-core square).
- `transfer_tests/run_square.py` runs the tool for one square in both modes and stores the probabilities; `evaluate_squares.py` runs `fetch_masks.py` and `sens2.py` unchanged on these runs.
- `transfer_tests/extension_checks.py`: 60 combinations of threshold, mask and accumulation; comparison of the series, WSF Evolution and GISD30 (Zhang et al., 2022, https://doi.org/10.5194/essd-14-1831-2022; data: https://doi.org/10.5281/zenodo.5220816); all 16 variants and two no-change maps against both products; paired block bootstrap of the series against each no-change map; block-size check of the growth-difference interval. Feature-set models are refitted on `aplikacja/models/rf_pretrained_2025_binary_points.npz`.
- `transfer_tests/results/`: result tables for the seven European areas and the ten North American squares, `sdg_variants.csv` (SDG indicator 11.3.1 for 12 series variants in Toruń and Bydgoszcz) and Figure 6 of the article.
