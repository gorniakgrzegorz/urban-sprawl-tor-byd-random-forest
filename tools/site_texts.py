# -*- coding: utf-8 -*-
"""Teksty nowych elementów podstron landcoverrewind.pl (PL i EN).

Wszystkie liczby pochodzą z treści strony (site_src/pl.html, site_src/en.html)
albo z repozytorium (README wtyczki QGIS, metadata.txt). Nie dopisywać liczb spoza tych źródeł.
"""

SITE = "https://landcoverrewind.pl"
BRAND = "Land Cover Rewind"
DOI_APP = "https://doi.org/10.5281/zenodo.24332551"
REPO = "https://github.com/gorniakgrzegorz/urban-sprawl-tor-byd-random-forest"
QGIS_ZIP = REPO + "/raw/main/qgis_plugin/land_cover_rewind-1.2.0.zip"

# klucz strony -> (ścieżka PL, ścieżka EN, klucz strony nadrzędnej)
PAGES = [
    ("home", "", "en/", None),
    ("app", "aplikacja/", "en/app/", "home"),
    ("qgis", "wtyczka-qgis/", "en/qgis-plugin/", "home"),
    ("python", "python/", "en/python/", "home"),
    ("method", "metoda/", "en/method/", "home"),
    ("sdg", "sdg-11-3-1/", "en/sdg-11-3-1/", "home"),
    ("torun", "torun/", "en/torun/", "home"),
    ("bydgoszcz", "bydgoszcz/", "en/bydgoszcz/", "home"),
    ("figs", "ryciny/", "en/figures/", "home"),
    ("figs_rec", "ryciny/rekonstrukcja-zabudowy/", "en/figures/reconstruction/", "figs"),
    ("figs_sub", "ryciny/suburbanizacja/", "en/figures/suburbanisation/", "figs"),
    ("figs_atlas", "ryciny/atlas/", "en/figures/atlas/", "figs"),
    ("glossary", "slowniczek/", "en/glossary/", "home"),
    ("data", "dane/", "en/data/", "home"),
    ("refs", "bibliografia/", "en/references/", "home"),
]

NAV = ["app", "qgis", "python", "method", "sdg", "torun", "bydgoszcz", "figs", "glossary", "data", "refs"]

T = {
"pl": {
  "home_crumb": "Strona główna",
  "crumbs_label": "Ścieżka nawigacji",
  "nav_label": "Podstrony",
  "skip": "Przejdź do treści",
  "faq_h": "Najczęstsze pytania",
  "more_h": "Zobacz także",
  "footer_nav": "Mapa strony",
  "cards_h": "Co znajduje się na stronie",
  "cards_sub": "każda część projektu ma własną podstronę",
  "figlist_h": "Spis wszystkich rycin",
  "spis": "Spis rycin",
  "zones": {"miasto": "miasto (granice administracyjne)", "strefa_0_2_5": "pierścień 0–2,5 km", "strefa_2_5_5": "pierścień 2,5–5 km"},
  "zone_h": "Strefa", "locale": "pl",
  "nf_title": "Nie znaleziono strony", "nf_text": "Pod tym adresem nie ma strony. Poniżej znajduje się spis podstron.",
  "pages": {
    "home": dict(nav="Strona główna"),
    "app": dict(nav="Aplikacja",
      title="Land Cover Rewind: mapy zabudowy z Landsat od 1985 r.",
      desc="Bezpłatna aplikacja: mapy zabudowy i pokrycia terenu 1985–2025 dla dowolnego obszaru z archiwum Landsat. Bez konta Google, wynik w GeoPackage i GeoTIFF.",
      h1="Land Cover Rewind: aplikacja do odtwarzania zabudowy z archiwum Landsat",
      lead="Land Cover Rewind to bezpłatny, otwarty program (licencja MIT), który dla obszaru wskazanego przez użytkownika odtwarza mapy zabudowy i czterech klas pokrycia terenu w epokach 1985–2025. Kompozyty Landsat klasyfikuje model Random Forest na komputerze użytkownika, bez konta Google. Wynik obejmuje rastry GeoTIFF, poligony w GeoPackage, tabele CSV i animacje GIF.",
      card="Pobranie, uruchomienie w Windows, ograniczenia i porównanie z serią projektu."),
    "qgis": dict(nav="Wtyczka QGIS",
      title="Wtyczka QGIS Land Cover Rewind: zabudowa 1985–2025",
      desc="Wtyczka QGIS (3.34+): mapy zabudowy i pokrycia terenu 1985–2025 dla warstwy poligonowej. Instalacja z pliku ZIP, wyniki jako ostylowane warstwy.",
      h1="Wtyczka QGIS Land Cover Rewind",
      lead="Wtyczka Land Cover Rewind (wersja 1.2.0, QGIS 3.34 lub nowszy) uruchamia procedurę aplikacji dla warstwy poligonowej albo pliku z obszarem i wczytuje do projektu ostylowane warstwy: serię zabudowy, mapy czterech klas pokrycia terenu (rastry i poligony GeoPackage) oraz mapę pierwszej detekcji zabudowy. Dane Landsat są czytane anonimowo, bez konta Google.",
      card="Wymagania, instalacja z pliku ZIP i sześć kroków pracy w QGIS."),
    "python": dict(nav="Python",
      title="Land Cover Rewind w Pythonie: pakiet i wiersz poleceń",
      desc="Mapy zabudowy 1985–2025 z Landsat w Pythonie: instalacja, wiersz poleceń landcoverrewind_cli.py i minimalny skrypt z pipeline.run. Kod MIT.",
      h1="Land Cover Rewind w Pythonie i w wierszu poleceń",
      lead="Całą procedurę Land Cover Rewind można uruchomić skryptem Pythona albo poleceniem landcoverrewind_cli.py, bez interfejsu graficznego. Pakiet ma licencję MIT i czyta dane Landsat anonimowo z Microsoft Planetary Computer. Obszar podaje się jako plik GPKG, GeoJSON lub SHP albo jako prostokąt współrzędnych.",
      card="Instalacja, polecenie CLI i minimalny skrypt."),
    "method": dict(nav="Metoda",
      title="Metoda: mapy zabudowy z Landsat i Random Forest",
      desc="Jak powstają mapy zabudowy 1985–2025: kompozyty Landsat, etykiety Dynamic World 2025, Random Forest, więz zasięgu i reguła nieodwracalności. Osiem kroków.",
      h1="Metoda: od obrazu Landsat do serii map zabudowy 1985–2025",
      lead="Klasyfikator Random Forest jest uczony na etykietach zabudowy z mapy Dynamic World 2025 i klasyfikuje kompozyty Landsat z lat 1985–2025 bez ponownego uczenia. Więz zasięgu i reguła nieodwracalności zabudowy porządkują wynik w jednorodną serię map o pikselu 30 m (seria A).",
      card="Osiem kroków w animacji: obrazy, chmury, próba ucząca, model, więzy serii."),
    "sdg": dict(nav="SDG 11.3.1",
      title="SDG 11.3.1 (LCRPGR): definicja, wyniki, własny obszar",
      desc="Wskaźnik SDG 11.3.1: tempo przyrostu zabudowy wobec tempa zmian ludności. Wyniki dla Torunia i Bydgoszczy 2011–2021 i obliczenie dla własnego obszaru.",
      h1="Wskaźnik SDG 11.3.1: zabudowa a ludność",
      lead="Wskaźnik ONZ SDG 11.3.1 (LCRPGR) to stosunek tempa zajmowania terenu pod zabudowę (LCR) do tempa zmian liczby ludności (PGR). Wartość powyżej 1 oznacza, że zabudowa rośnie szybciej niż liczba mieszkańców. W dekadzie spisowej 2011–2021 w pierścieniach podmiejskich Torunia wskaźnik wyniósł 1,20–1,25, a Bydgoszczy 1,42–1,43.",
      card="Definicja LCRPGR, wyniki 2011–2021 i panel aplikacji dla własnej siatki ludności."),
    "torun": dict(nav="Toruń",
      title="Zabudowa Torunia 1985–2025: mapy i dane z satelitów Landsat",
      desc="Jak rosła zabudowa Torunia i jego strefy podmiejskiej w latach 1985–2025: powierzchnie w hektarach co pięć lat, wskaźnik SDG 11.3.1 i mapy z Landsat.",
      h1="Zabudowa Torunia i strefy podmiejskiej 1985–2025",
      card="Powierzchnia zabudowy co pięć lat w mieście i dwóch pierścieniach, ludność, formy przyrostu."),
    "bydgoszcz": dict(nav="Bydgoszcz",
      title="Zabudowa Bydgoszczy 1985–2025: mapy i dane z satelitów Landsat",
      desc="Jak rosła zabudowa Bydgoszczy i jej strefy podmiejskiej w latach 1985–2025: powierzchnie w hektarach co pięć lat, wskaźnik SDG 11.3.1 i mapy z Landsat.",
      h1="Zabudowa Bydgoszczy i strefy podmiejskiej 1985–2025",
      card="Powierzchnia zabudowy co pięć lat w mieście i dwóch pierścieniach, ludność, formy przyrostu."),
    "figs": dict(nav="Ryciny",
      title="Ryciny: 56 map i wykresów zabudowy Torunia i Bydgoszczy",
      desc="56 rycin projektu z opisami: co przedstawia, jak powstała i co z niej wynika. Rekonstrukcja serii map, suburbanizacja i atlas rycin uzupełniających.",
      h1="Wyniki w rycinach",
      lead="Projekt opisuje 56 rycin w trzech grupach: rekonstrukcja i walidacja serii map zabudowy, suburbanizacja Torunia i Bydgoszczy oraz atlas 25 rycin uzupełniających z notatnika projektu. Każda rycina ma trzy opisy: co przedstawia, jak powstała i co z niej wynika.",
      card="56 rycin z opisami w trzech grupach tematycznych."),
    "figs_rec": dict(nav="Rekonstrukcja zabudowy",
      title="Ryciny: rekonstrukcja i walidacja serii map zabudowy",
      desc="Ryciny o budowie serii map zabudowy 1985–2025: przenoszenie etykiet, obszar badań, zgodność z danymi referencyjnymi, model statyczny, rok pierwszej detekcji.",
      h1="Ryciny: rekonstrukcja i walidacja serii map zabudowy",
      lead="Ryciny tej grupy pokazują, jak z etykiet Dynamic World 2025 i archiwum Landsat powstała seria map zabudowy Torunia i Bydgoszczy oraz jak zgadza się ona z niezależnymi danymi referencyjnymi i z modelem statycznym.",
      card="Przenoszenie etykiet, walidacja, model statyczny, pierwsza detekcja."),
    "figs_sub": dict(nav="Suburbanizacja",
      title="Ryciny: suburbanizacja Torunia i Bydgoszczy 1985–2025",
      desc="Ryciny o suburbanizacji Torunia i Bydgoszczy: pokrycie terenu, epoka pierwszej detekcji, przyrost zabudowy w strefach, przejścia klas, koncentracja.",
      h1="Ryciny: suburbanizacja Torunia i Bydgoszczy",
      lead="Ryciny tej grupy opisują przyrost zabudowy w miastach i pierścieniach podmiejskich w latach 1985–2025: pokrycie terenu w czterech klasach, epokę pierwszej detekcji zabudowy, przejścia między klasami i koncentrację nowej zabudowy.",
      card="Pokrycie terenu, przyrost w strefach, przejścia klas, koncentracja."),
    "figs_atlas": dict(nav="Atlas rycin",
      title="Atlas rycin: kierunki, gradienty i kształt zabudowy",
      desc="25 rycin uzupełniających (A1–A25): kierunki i zasięg ekspansji, odległość od centrum, rozkład przyrostu, kształt płatów, ludność, bariery i walidacja.",
      h1="Atlas rycin uzupełniających (A1–A25)",
      lead="Atlas zawiera 25 rycin roboczych z notatnika projektu, których nie ma w manuskryptach. Pokazują te same serie map w sześciu ujęciach: kierunki i zasięg ekspansji, odległość od centrum, rozkład przyrostu, kształt płatów, związek z ludnością oraz bariery i walidację.",
      card="25 rycin roboczych w sześciu grupach."),
    "glossary": dict(nav="Słowniczek",
      title="Słowniczek: pojęcia map zabudowy i teledetekcji",
      desc="Krótkie definicje pojęć używanych na stronie i w aplikacji Land Cover Rewind: Landsat, piksel 30 m, kompozyt, Random Forest, seria A, F1 i inne.",
      h1="Słowniczek pojęć",
      lead="Słowniczek objaśnia najważniejsze pojęcia używane na stronie i w aplikacji Land Cover Rewind, w jednym lub dwóch zdaniach na pojęcie.",
      card="Definicje pojęć ze strony i z aplikacji."),
    "data": dict(nav="Dane i kod",
      title="Dane, kod i cytowanie: Zenodo, GitHub, DOI",
      desc="Gdzie pobrać kod, rastry GeoTIFF i aplikację Land Cover Rewind (Zenodo, GitHub), jakie dane wejściowe wykorzystano i jak cytować projekt.",
      h1="Dane, kod i cytowanie",
      lead="Kod, tabele wynikowe, rastry GeoTIFF serii zabudowy i kolejne wersje aplikacji są zarchiwizowane w Zenodo z identyfikatorami DOI oraz dostępne w repozytorium GitHub. Kod ma licencję MIT, dane CC BY 4.0.",
      card="Rekordy Zenodo, repozytorium, dane wejściowe, manuskrypty, wzór cytowania."),
    "refs": dict(nav="Bibliografia",
      title="Bibliografia projektu: 100 pozycji z DOI",
      desc="100 pozycji bibliografii projektu w układzie alfabetycznym: literatura metody, opisów rycin i aplikacji, z identyfikatorami DOI i wyszukiwarką.",
      h1="Bibliografia",
      lead="Lista obejmuje 100 pozycji w układzie alfabetycznym: literaturę projektu, opisów rycin i aplikacji. Numery odwołań na podstronach wskazują pozycje tej listy.",
      card="100 pozycji z DOI i wyszukiwarką."),
  },
  "faq": {
    "app": [
      ("Czy Land Cover Rewind jest bezpłatny?", "Tak. Kod ma licencję MIT, modele licencję CC BY 4.0, a kolejne wersje są archiwizowane w Zenodo pod DOI 10.5281/zenodo.24332551."),
      ("Czy potrzebne jest konto Google albo Google Earth Engine?", "Nie. Aplikacja czyta dane Landsat Collection 2 Level 2 anonimowo z katalogu STAC Microsoft Planetary Computer, a model Random Forest działa w scikit-learn na komputerze użytkownika."),
      ("Ile trwają obliczenia?", "Mały obszar (kilka km²) i dwie epoki liczą się zwykle w około minutę. Dziewięć epok dla obszaru 100–176 km² trwało w pomiarach 6–24 minuty, zależnie od komputera i łącza."),
      ("Jakie pliki powstają?", "Mapy GeoTIFF, plik land_cover_4class.gpkg z osobną warstwą poligonów dla każdej epoki, tabele CSV, animacje GIF i wykres. Całość jest pakowana do results.zip."),
      ("Jak dokładne są mapy historyczne?", "Są przybliżeniem. Zgodność serii A projektu z niezależnymi danymi wynosi 62–77% F1, epoka 1985 pomija część zabudowy, a seria nie rejestruje rozbiórek."),
      ("Dla jakich lat można policzyć mapy?", "Dla epok co pięć lat od 1985 do 2025 r. Epoki Landsat MSS 1975 i 1980 (piksel 60 m) nie są obsługiwane."),
      ("Czy wyniki otworzę w QGIS?", "Tak. GeoTIFF i GeoPackage otwierają się w QGIS bezpośrednio, a wtyczka QGIS Land Cover Rewind uruchamia obliczenia i wczytuje ostylowane warstwy."),
    ],
    "sdg": [
      ("Co oznacza LCRPGR większy od 1?", "Powierzchnia zabudowy rośnie szybciej niż liczba ludności. Wartość 1 oznacza jednakowe tempo obu zmian."),
      ("Kiedy wskaźnik jest ujemny?", "Gdy powierzchnia zabudowy rośnie, a liczba ludności maleje. Tak było w granicach Torunia (−3,19) i Bydgoszczy (−0,96) w latach 2011–2021."),
      ("Jak obliczyć SDG 11.3.1 dla własnego obszaru?", "Po obliczeniu serii map w aplikacji Land Cover Rewind należy otworzyć panel „Wskaźnik SDG 11.3.1” i wczytać siatkę ludności z dwóch lat, na przykład dwa pliki GUS z kolumną tot i identyfikatorem code. W wierszu poleceń służy do tego opcja --population."),
      ("Skąd pochodzą dane o ludności?", "Z siatek kilometrowych Narodowych Spisów Powszechnych 2011 i 2021 Głównego Urzędu Statystycznego."),
    ],
  },
  "qgis_body": """
<section><div class="wrap">
<div class="cta badges" style="margin-bottom:34px"><a class="btn-main" href="{zip}">Pobierz wtyczkę (ZIP, wersja 1.2.0)</a><a class="btn-ghost" href="{app}">Aplikacja Land Cover Rewind</a><a class="tekst" href="{repo}/tree/main/qgis_plugin" target="_blank" rel="noopener">Kod wtyczki na GitHubie</a></div>
<div class="cols">
<div class="box"><h2 class="h3">Wymagania</h2>
<ul><li>QGIS 3.34 lub nowszy.</li>
<li>Land Cover Rewind 1.5.0 lub nowszy, jeśli mają powstać warstwy poligonowe (starsze wersje zapisują tylko rastry).</li>
<li>Interpreter Pythona z zainstalowanymi zależnościami pakietu <code>landcoverrewind</code>. W folderze <code>aplikacja/</code> repozytorium:</li></ul>
<pre>python -m venv .venv
source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt</pre>
<ul><li>Ścieżka do pliku <code>landcoverrewind_cli.py</code> (folder <code>aplikacja/</code> repozytorium).</li></ul>
<p>Obliczenia wykonuje narzędzie wiersza poleceń w wybranym interpreterze, więc sam QGIS nie potrzebuje bibliotek naukowych. Python z QGIS nadaje się tylko wtedy, gdy zainstalowano w nim zależności; osobne środowisko wirtualne jest zwykle wygodniejsze.</p></div>
<div class="box"><h2 class="h3">Instalacja</h2>
<ul><li>W QGIS: <i>Wtyczki → Zarządzaj wtyczkami i instaluj → Zainstaluj z pliku ZIP</i>, a następnie wskazanie pobranego pliku, albo</li>
<li>skopiowanie folderu <code>land_cover_rewind</code> do katalogu wtyczek QGIS (<code>…/QGIS3/profiles/default/python/plugins/</code>) i włączenie wtyczki w menedżerze.</li></ul>
<p>Interfejs wtyczki jest polski i angielski, zgodnie z ustawieniem języka QGIS.</p></div>
</div>
<h2 style="margin-top:64px">Jak używać wtyczki</h2>
<div class="steps">
<div class="step"><h3>Otwórz okno wtyczki</h3><p>Menu <i>Raster → Land Cover Rewind</i> albo ikona na pasku narzędzi.</p></div>
<div class="step"><h3>Wskaż obszar</h3><p>Warstwa poligonowa (także tylko zaznaczone obiekty), prostokąt narysowany na mapie albo plik GPKG, GeoJSON lub SHP. Na początek warto wybrać mały obszar: kilka km² i kilka epok liczy się w około minutę, a zużycie pamięci rośnie z powierzchnią.</p></div>
<div class="step"><h3>Ustaw parametry</h3><p>Epoki, tryb (model gotowy albo lokalny), próg zabudowy i największe dopuszczalne zachmurzenie sceny.</p></div>
<div class="step"><h3>Wskaż Pythona i narzędzie</h3><p>Interpreter Pythona i ścieżka do <code>landcoverrewind_cli.py</code>; wtyczka zapamiętuje je między sesjami.</p></div>
<div class="step"><h3>Uruchom obliczenia</h3><p>Po zakończeniu do projektu trafiają ostylowane warstwy: seria zabudowy, mapy czterech klas (rastry i poligony z <code>land_cover_4class.gpkg</code>) oraz mapa pierwszej detekcji. Pełny wynik (GeoTIFF, GeoPackage, wykresy, animacje, <code>metadata.json</code>, <code>results.zip</code>) jest zapisywany w folderze wyjściowym.</p></div>
<div class="step"><h3>Gdy epoki nie da się obliczyć</h3><p>Przebieg zostaje przerwany, a wtyczka podaje rok. Ponowne uruchomienie z tym samym folderem wyjściowym nie liczy gotowych epok od nowa; można też odznaczyć ten rok.</p></div>
</div>
<p class="notka" style="margin-top:34px">Wyniki są przybliżeniem historycznej zabudowy. Dokładność i ograniczenia opisują podstrony <a href="{app}">Aplikacja</a> i <a href="{method}">Metoda</a>. Licencja wtyczki: MIT.</p>
</div></section>""",
  "city": dict(
    lead="Mapy z archiwum Landsat pokazują zabudowę {gen} i strefy podmiejskiej w dziewięciu epokach od 1985 do 2025 r. W granicach miasta seria A projektu wskazuje {a1990} ha zabudowy w 1990 r. i {a2025} ha w 2025 r. W pierścieniach do 5 km od granicy miasta powierzchnia zabudowy wzrosła w latach 1990–2025 {ring_x} raza.",
    h_tab="Powierzchnia zabudowy w strefach [ha]",
    tab_cap="Powierzchnia zabudowy według serii A projektu (Landsat, piksel 30 m), w hektarach. Wartości epoki 1985 są zaniżone przez pominięcia zabudowy w pierwszej epoce, dlatego dynamikę liczymy od 1990 r.",
    h_pop="Zabudowa a liczba ludności",
    pop="W dekadzie spisowej 2011–2021 liczba ludności {gen} malała o {pgr}% rocznie przy rosnącej powierzchni zabudowy, stąd ujemna wartość wskaźnika SDG 11.3.1 w granicach miasta ({lcrpgr}). W pierścieniach 0–2,5 km i 2,5–5 km wskaźnik wyniósł {r1} i {r2}: zabudowa rosła tam szybciej niż liczba ludności. Powierzchnia zabudowy na mieszkańca w obszarze badań wzrosła z {pc0} do {pc1} m².",
    fig_cap="Wskaźnik SDG 11.3.1 w komórkach siatki 1 km w granicach miasta, lata 2011–2021 (wynik aplikacji Land Cover Rewind). {cells}% nowej zabudowy powstało w komórkach o malejącej liczbie ludności.",
    h_form="Gdzie i jak powstawała nowa zabudowa",
    form="{crop}% nowej zabudowy z lat 1990–2025 powstało na uprawach, roślinności trawiastej i glebie odsłoniętej. Zabudowa skokowa, czyli powstająca bez styczności z wcześniejszą, stanowiła {leap}% nowej zabudowy wokół {gen}.",
    caveat="Mapy historyczne są przybliżeniem: zgodność serii A z niezależnymi danymi referencyjnymi wynosi 62,1–76,8% F1.",
    links=[("/#animacje", "Animacje narastania zabudowy 1975–2025"), ("figs_sub", "Ryciny o suburbanizacji"), ("sdg", "Wskaźnik SDG 11.3.1"), ("app", "Te same mapy dla innego obszaru: aplikacja")],
    alt_sdg="Wskaźnik SDG 11.3.1 w siatce 1 km, {nom}, lata 2011–2021",
  ),
  "cities": {
    "torun": dict(key="Toruń", nom="Toruń", gen="Torunia", ring_x="2,10", pgr="0,35", lcrpgr="−3,19", r1="1,20", r2="1,25", pc0="284", pc1="334", cells="35,2", crop="98,5", leap="18,4", img="sdg_torun_pl.jpg"),
    "bydgoszcz": dict(key="Bydgoszcz", nom="Bydgoszcz", gen="Bydgoszczy", ring_x="2,19", pgr="0,77", lcrpgr="−0,96", r1="1,42", r2="1,43", pc0="246", pc1="301", cells="39,7", crop="95,8", leap="20,5", img="sdg_bydgoszcz_pl.jpg"),
  },
},
"en": {
  "home_crumb": "Home",
  "crumbs_label": "Breadcrumb",
  "nav_label": "Pages",
  "skip": "Skip to content",
  "faq_h": "Frequently asked questions",
  "more_h": "See also",
  "footer_nav": "Site map",
  "cards_h": "What is on this site",
  "cards_sub": "each part of the project has its own page",
  "figlist_h": "List of all figures",
  "spis": "List of figures",
  "zones": {"miasto": "city (administrative boundary)", "strefa_0_2_5": "ring 0–2.5 km", "strefa_2_5_5": "ring 2.5–5 km"},
  "zone_h": "Zone", "locale": "en",
  "nf_title": "Page not found", "nf_text": "There is no page at this address. The pages of the site are listed below.",
  "pages": {
    "home": dict(nav="Home"),
    "app": dict(nav="App",
      title="Land Cover Rewind: free built-up maps from Landsat since 1985",
      desc="Free open-source tool: built-up and land cover maps 1985–2025 for any area from the Landsat archive. No Google account; GeoPackage and GeoTIFF output.",
      h1="Land Cover Rewind: a tool for reconstructing built-up land from the Landsat archive",
      lead="Land Cover Rewind is a free, open-source program (MIT licence) that reconstructs built-up land and four-class land cover maps for 1985–2025 over an area chosen by the user. A Random Forest model classifies Landsat composites on the user's computer, with no Google account. The output includes GeoTIFF rasters, GeoPackage polygons, CSV tables and GIF animations.",
      card="Download, running on Windows, limitations and comparison with the project series."),
    "qgis": dict(nav="QGIS plugin",
      title="Land Cover Rewind QGIS plugin: built-up land 1985–2025",
      desc="QGIS plugin (3.34+): built-up and land cover maps 1985–2025 for a polygon layer. Install from ZIP; results load as styled layers. No Google account.",
      h1="Land Cover Rewind QGIS plugin",
      lead="The Land Cover Rewind plugin (version 1.2.0, QGIS 3.34 or newer) runs the tool for a polygon layer or an area file and loads styled layers into the project: the built-up series, four-class land cover maps (rasters and GeoPackage polygons) and the first-detection map. Landsat data are read anonymously, with no Google account.",
      card="Requirements, installation from ZIP and six steps in QGIS."),
    "python": dict(nav="Python",
      title="Land Cover Rewind in Python: package and command line",
      desc="Built-up maps 1985–2025 from Landsat in Python: installation, the landcoverrewind_cli.py command line and a minimal script with pipeline.run. MIT code.",
      h1="Land Cover Rewind in Python and on the command line",
      lead="The whole Land Cover Rewind workflow can be run from a Python script or with the landcoverrewind_cli.py command, without the graphical interface. The package is MIT-licensed and reads Landsat data anonymously from the Microsoft Planetary Computer. The area is given as a GPKG, GeoJSON or SHP file, or as a bounding box.",
      card="Installation, the CLI command and a minimal script."),
    "method": dict(nav="Method",
      title="Method: built-up maps from Landsat and Random Forest",
      desc="How the 1985–2025 built-up maps are made: Landsat composites, Dynamic World 2025 labels, Random Forest, the extent constraint and irreversibility rule.",
      h1="Method: from a Landsat image to a built-up map series, 1985–2025",
      lead="A Random Forest classifier is trained on built-up labels from the Dynamic World 2025 map and classifies Landsat composites from 1985–2025 without retraining. An extent constraint and the rule that built-up land is irreversible turn the result into a consistent 30 m map series (series A).",
      card="Eight animated steps: images, clouds, training sample, model, series constraints."),
    "sdg": dict(nav="SDG 11.3.1",
      title="SDG 11.3.1 (LCRPGR): definition, results, your own area",
      desc="SDG indicator 11.3.1: land consumption rate against population growth rate. Results for Toruń and Bydgoszcz, 2011–2021, and how to compute it for your area.",
      h1="SDG indicator 11.3.1: built-up land and population",
      lead="UN SDG indicator 11.3.1 (LCRPGR) is the ratio of the land consumption rate (LCR) to the population growth rate (PGR). A value above 1 means that built-up land grows faster than population. In the 2011–2021 census decade the indicator was 1.20–1.25 in the suburban rings of Toruń and 1.42–1.43 in those of Bydgoszcz.",
      card="Definition of LCRPGR, results for 2011–2021 and the app panel for your own population grid."),
    "torun": dict(nav="Toruń",
      title="Toruń urban growth 1985–2025: Landsat maps and data",
      desc="How built-up land grew in Toruń (Poland) and its suburban zone, 1985–2025: hectares every five years, SDG indicator 11.3.1 and maps from Landsat.",
      h1="Built-up land in Toruń and its suburban zone, 1985–2025",
      card="Built-up area every five years in the city and two rings, population, growth forms."),
    "bydgoszcz": dict(nav="Bydgoszcz",
      title="Bydgoszcz urban growth 1985–2025: Landsat maps and data",
      desc="How built-up land grew in Bydgoszcz (Poland) and its suburban zone, 1985–2025: hectares every five years, SDG indicator 11.3.1 and maps from Landsat.",
      h1="Built-up land in Bydgoszcz and its suburban zone, 1985–2025",
      card="Built-up area every five years in the city and two rings, population, growth forms."),
    "figs": dict(nav="Figures",
      title="Figures: 56 maps and charts of Toruń and Bydgoszcz",
      desc="56 project figures with descriptions: what each shows, how it was made and what follows from it. Series reconstruction, suburbanisation and a figure atlas.",
      h1="Results in figures",
      lead="The project describes 56 figures in three groups: reconstruction and validation of the built-up map series, suburbanisation of Toruń and Bydgoszcz, and an atlas of 25 supplementary figures from the project notebook. Each figure has three descriptions: what it shows, how it was made and what follows from it.",
      card="56 described figures in three thematic groups."),
    "figs_rec": dict(nav="Reconstruction",
      title="Figures: reconstruction and validation of the built-up series",
      desc="Figures on building the 1985–2025 built-up series: label transfer, study area, agreement with reference data, the static model, year of first detection.",
      h1="Figures: reconstruction and validation of the built-up map series",
      lead="The figures in this group show how the built-up series for Toruń and Bydgoszcz was made from Dynamic World 2025 labels and the Landsat archive, and how it agrees with independent reference data and with a static model.",
      card="Label transfer, validation, static model, first detection."),
    "figs_sub": dict(nav="Suburbanisation",
      title="Figures: suburbanisation of Toruń and Bydgoszcz 1985–2025",
      desc="Figures on the suburbanisation of Toruń and Bydgoszcz: land cover, epoch of first detection, built-up growth by zone, class transitions, concentration.",
      h1="Figures: suburbanisation of Toruń and Bydgoszcz",
      lead="The figures in this group describe built-up growth in the cities and their suburban rings in 1985–2025: four-class land cover, the epoch of first detection, transitions between classes and the concentration of new built-up land.",
      card="Land cover, growth by zone, class transitions, concentration."),
    "figs_atlas": dict(nav="Figure atlas",
      title="Figure atlas: directions, gradients and shape of built-up land",
      desc="25 supplementary figures (A1–A25): directions and reach of expansion, distance from the centre, growth distribution, patch shape, population, barriers.",
      h1="Atlas of supplementary figures (A1–A25)",
      lead="The atlas holds 25 working figures from the project notebook that are not in the manuscripts. They show the same map series from six angles: directions and reach of expansion, distance from the centre, distribution of growth, patch shape, the relation to population, and barriers and validation.",
      card="25 working figures in six groups."),
    "glossary": dict(nav="Glossary",
      title="Glossary: remote sensing and built-up mapping terms",
      desc="Short definitions of the terms used on this site and in the Land Cover Rewind app: Landsat, 30 m pixel, composite, Random Forest, series A, F1 and more.",
      h1="Glossary",
      lead="The glossary explains the main terms used on this site and in the Land Cover Rewind app, in one or two sentences each.",
      card="Definitions of terms used on the site and in the app."),
    "data": dict(nav="Data and code",
      title="Data, code and citation: Zenodo, GitHub, DOI",
      desc="Where to get the code, the GeoTIFF rasters and the Land Cover Rewind app (Zenodo, GitHub), which input data were used and how to cite the project.",
      h1="Data, code and citation",
      lead="The code, result tables, GeoTIFF rasters of the built-up series and every version of the app are archived in Zenodo with DOIs and available in the GitHub repository. The code is MIT-licensed and the data are CC BY 4.0.",
      card="Zenodo records, repository, input data, manuscripts, how to cite."),
    "refs": dict(nav="References",
      title="Project references: 100 items with DOIs",
      desc="The 100 references of the project in alphabetical order: literature for the method, the figure descriptions and the app, with DOIs and a search box.",
      h1="References",
      lead="The list holds 100 items in alphabetical order: literature for the project, the figure descriptions and the app. Reference numbers on the other pages point to items in this list.",
      card="100 items with DOIs and a search box."),
  },
  "faq": {
    "app": [
      ("Is Land Cover Rewind free?", "Yes. The code is MIT-licensed, the models are CC BY 4.0, and every version is archived in Zenodo under DOI 10.5281/zenodo.24332551."),
      ("Do I need a Google account or Google Earth Engine?", "No. The app reads Landsat Collection 2 Level 2 data anonymously from the Microsoft Planetary Computer STAC catalogue, and the Random Forest model runs in scikit-learn on your own computer."),
      ("How long does a run take?", "A small area (a few km²) and two epochs usually take about a minute. Nine epochs for areas of 100–176 km² took 6–24 minutes in the measurements, depending on the computer and the connection."),
      ("Which files does it produce?", "GeoTIFF maps, the land_cover_4class.gpkg file with one polygon layer per epoch, CSV tables, GIF animations and a chart, all packed into results.zip."),
      ("How accurate are the historical maps?", "They are approximations. Agreement of the project's series A with independent data is 62–77% F1, the 1985 epoch misses part of the built-up land, and the series does not record demolitions."),
      ("Which years are covered?", "Epochs every five years from 1985 to 2025. The Landsat MSS epochs 1975 and 1980 (60 m pixel) are not supported."),
      ("Can I open the results in QGIS?", "Yes. GeoTIFF and GeoPackage open in QGIS directly, and the Land Cover Rewind QGIS plugin runs the computation and loads styled layers."),
    ],
    "sdg": [
      ("What does an LCRPGR above 1 mean?", "Built-up land grows faster than population. A value of 1 means that both grow at the same rate."),
      ("When is the indicator negative?", "When built-up land grows while population falls. This was the case within the city limits of Toruń (−3.19) and Bydgoszcz (−0.96) in 2011–2021."),
      ("How can SDG 11.3.1 be computed for another area?", "After the map series has been computed in the Land Cover Rewind app, open the “SDG indicator 11.3.1” panel and load a population grid for two years, for example two Statistics Poland files with the column tot and the identifier code. On the command line the --population option does the same."),
      ("Where do the population data come from?", "From the 1 km grids of the 2011 and 2021 National Censuses published by Statistics Poland (GUS)."),
    ],
  },
  "qgis_body": """
<section><div class="wrap">
<div class="cta badges" style="margin-bottom:34px"><a class="btn-main" href="{zip}">Download the plugin (ZIP, version 1.2.0)</a><a class="btn-ghost" href="{app}">Land Cover Rewind app</a><a class="tekst" href="{repo}/tree/main/qgis_plugin" target="_blank" rel="noopener">Plugin code on GitHub</a></div>
<div class="cols">
<div class="box"><h2 class="h3">Requirements</h2>
<ul><li>QGIS 3.34 or newer.</li>
<li>Land Cover Rewind 1.5.0 or newer for the polygon layers (older versions give rasters only).</li>
<li>A Python interpreter with the <code>landcoverrewind</code> dependencies installed. From the <code>aplikacja/</code> folder of the repository:</li></ul>
<pre>python -m venv .venv
source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt</pre>
<ul><li>The path to <code>landcoverrewind_cli.py</code> (the <code>aplikacja/</code> folder of the repository).</li></ul>
<p>The processing runs in the command-line tool in the interpreter you choose, so QGIS itself does not need the scientific libraries. The QGIS Python can be used only if the dependencies are installed there; a separate virtual environment is usually cleaner.</p></div>
<div class="box"><h2 class="h3">Installation</h2>
<ul><li>In QGIS: <i>Plugins → Manage and Install Plugins → Install from ZIP</i>, then choose the downloaded file, or</li>
<li>copy the <code>land_cover_rewind</code> folder into the QGIS plugins directory (<code>…/QGIS3/profiles/default/python/plugins/</code>) and enable the plugin in the plugin manager.</li></ul>
<p>The plugin interface is in Polish and English and follows the QGIS locale.</p></div>
</div>
<h2 style="margin-top:64px">How to use the plugin</h2>
<div class="steps">
<div class="step"><h3>Open the plugin window</h3><p>Menu <i>Raster → Land Cover Rewind</i>, or the toolbar icon.</p></div>
<div class="step"><h3>Choose the area</h3><p>A polygon layer (optionally selected features only), a rectangle drawn on the map, or a GPKG, GeoJSON or SHP file. Start small: a few km² and a few epochs run in about a minute, and memory use grows with the area.</p></div>
<div class="step"><h3>Set the parameters</h3><p>Epochs, mode (pretrained or local model), the built-up threshold and the maximum scene cloud cover.</p></div>
<div class="step"><h3>Point to Python and the tool</h3><p>The Python interpreter and the path to <code>landcoverrewind_cli.py</code>; the plugin remembers both between sessions.</p></div>
<div class="step"><h3>Run</h3><p>On success, styled layers are added to the project: the built-up series, the four-class maps (rasters and polygons from <code>land_cover_4class.gpkg</code>) and the first-detection map. The full output (GeoTIFFs, GeoPackage, charts, animations, <code>metadata.json</code>, <code>results.zip</code>) is written to the output folder.</p></div>
<div class="step"><h3>If a year cannot be computed</h3><p>The run stops and the plugin names the year. Running again with the same output folder does not recompute finished years; the year can also be unticked.</p></div>
</div>
<p class="notka" style="margin-top:34px">The results approximate historical built-up land. Accuracy and limitations are described on the <a href="{app}">App</a> and <a href="{method}">Method</a> pages. Plugin licence: MIT.</p>
</div></section>""",
  "city": dict(
    lead="Maps from the Landsat archive show built-up land in {nom} (Poland) and its suburban zone in nine epochs from 1985 to 2025. Within the city limits the project's series A gives {a1990} ha of built-up land in 1990 and {a2025} ha in 2025. In the rings up to 5 km from the city boundary, built-up area grew {ring_x}-fold between 1990 and 2025.",
    h_tab="Built-up area by zone [ha]",
    tab_cap="Built-up area from the project's series A (Landsat, 30 m pixel), in hectares. The 1985 values are too low because the first epoch misses part of the built-up land, so growth is measured from 1990.",
    h_pop="Built-up land and population",
    pop="In the 2011–2021 census decade the population of {nom} fell by {pgr}% a year while built-up area grew, hence the negative SDG indicator 11.3.1 within the city limits ({lcrpgr}). In the 0–2.5 km and 2.5–5 km rings the indicator was {r1} and {r2}: built-up land grew faster than population there. Built-up area per inhabitant in the study area rose from {pc0} to {pc1} m².",
    fig_cap="SDG indicator 11.3.1 in 1 km grid cells within the city limits, 2011–2021 (output of the Land Cover Rewind app). {cells}% of new built-up land appeared in cells with a falling population.",
    h_form="Where and how new built-up land appeared",
    form="{crop}% of the new built-up land of 1990–2025 replaced cropland, grassland and bare soil. Leapfrog development, which is new built-up land not adjacent to earlier built-up land, made up {leap}% of the new built-up land around {nom}.",
    caveat="The historical maps are approximations: agreement of series A with independent reference data is 62.1–76.8% F1.",
    links=[("/en/#animacje", "Animations of built-up growth, 1975–2025"), ("figs_sub", "Figures on suburbanisation"), ("sdg", "SDG indicator 11.3.1"), ("app", "The same maps for another area: the app")],
    alt_sdg="SDG indicator 11.3.1 on a 1 km grid, {nom}, 2011–2021",
  ),
  "cities": {
    "torun": dict(key="Toruń", nom="Toruń", gen="Toruń", ring_x="2.10", pgr="0.35", lcrpgr="−3.19", r1="1.20", r2="1.25", pc0="284", pc1="334", cells="35.2", crop="98.5", leap="18.4", img="sdg_torun_en.jpg"),
    "bydgoszcz": dict(key="Bydgoszcz", nom="Bydgoszcz", gen="Bydgoszcz", ring_x="2.19", pgr="0.77", lcrpgr="−0.96", r1="1.42", r2="1.43", pc0="246", pc1="301", cells="39.7", crop="95.8", leap="20.5", img="sdg_bydgoszcz_en.jpg"),
  },
},
}
