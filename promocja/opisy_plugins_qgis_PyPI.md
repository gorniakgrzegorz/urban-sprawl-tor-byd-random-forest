# Opisy do katalogów oprogramowania

## plugins.qgis.org (metadata.txt)

Stan na 11 grudnia 2026 r.: strona https://plugins.qgis.org/plugins/land_cover_rewind/ istnieje (Plugin ID 7129), ale pokazuje komunikat „This plugin has no public version yet”. Dopóki wersja nie zostanie zatwierdzona, wtyczka nie pojawia się w menedżerze wtyczek QGIS ani w wynikach wyszukiwania katalogu.

Proponowane pola (zgodne z obecnym metadata.txt, bez zmian merytorycznych):

- description: Reconstruct built-up land and land cover 1985-2025 for any area from the Landsat archive, with a Dynamic World-trained Random Forest. No Google account.
- homepage: https://landcoverrewind.pl/en/qgis-plugin/ (zamiast strony głównej: prowadzi wprost do instrukcji)
- tags: remote sensing, landsat, land cover, built-up, urban sprawl, random forest, change detection, raster, machine learning, time series, sdg 11.3.1, geopackage

## PyPI (pakiet landcoverrewind)

Pakiet nie jest opublikowany w PyPI (strona instaluje go z folderu `aplikacja/` repozytorium). Publikacja doda stronę https://pypi.org/project/landcoverrewind/ z odnośnikiem do projektu.

- summary: Reconstruct built-up land and four-class land cover for 1985-2025 over any area from the Landsat archive (Random Forest, Microsoft Planetary Computer, no Google account).
- project_urls: Homepage = https://landcoverrewind.pl/en/python/, Documentation = https://landcoverrewind.pl/en/app/, Repository = https://github.com/gorniakgrzegorz/urban-sprawl-tor-byd-random-forest, DOI = https://doi.org/10.5281/zenodo.24332551
- keywords: landsat, land cover, built-up, urban sprawl, random forest, remote sensing, change detection, SDG 11.3.1, QGIS, GeoPackage
- classifiers: Topic :: Scientific/Engineering :: GIS; License :: OSI Approved :: MIT License; Intended Audience :: Science/Research

## GitHub (About)

- Description: Built-up land 1985–2025 from the Landsat archive with a Random Forest; Toruń and Bydgoszcz study + Land Cover Rewind tool and QGIS plugin.
- Website: https://landcoverrewind.pl/
- Topics: landsat, land-cover, urban-sprawl, random-forest, remote-sensing, qgis-plugin, change-detection, sdg11, geopackage, planetary-computer, earth-observation, poland
