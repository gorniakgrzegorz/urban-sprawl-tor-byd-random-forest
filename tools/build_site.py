#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buduje podstrony landcoverrewind.pl z dwóch plików źródłowych.

Źródło treści: site_src/pl.html i site_src/en.html (dawna strona jednoplikowa).
Wynik: docs/ (GitHub Pages). Uruchomienie z katalogu repozytorium:

    python tools/build_site.py

Treść merytoryczną poprawia się w site_src/*.html, teksty nagłówków,
opisów meta i FAQ w tools/site_texts.py, po czym uruchamia się ten skrypt.
"""
import datetime
import hashlib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_texts as X  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
TODAY = datetime.date.today().isoformat()
SITE = X.SITE
PATH = {k: {"pl": "/" + pl, "en": "/" + en} for k, pl, en, _ in X.PAGES}
PARENT = {k: p for k, _, _, p in X.PAGES}

FONT_CSS = """@font-face{font-family:Figtree;font-style:normal;font-display:swap;font-weight:300 900;src:url(/assets/fonts/figtree-latin-ext-wght-normal.woff2) format("woff2");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:Figtree;font-style:normal;font-display:swap;font-weight:300 900;src:url(/assets/fonts/figtree-latin-wght-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
"""
EXTRA_CSS = """
/* podstrony */
.pagehead{background:var(--bg);border-bottom:2px solid var(--blue);padding:34px 0 46px}
.pagehead h1{font-size:clamp(30px,3.4vw,46px);font-weight:800;margin:.2em 0 .4em;color:var(--blue);line-height:1.05;letter-spacing:-.022em;max-width:22em}
.pagehead p.lead{font-size:clamp(17px,1.5vw,20px);margin:0;max-width:44em}
.okruszki{font-size:14.5px;color:var(--muted);margin:0 0 6px}.okruszki ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 8px}
.okruszki li+li::before{content:"/";margin-right:8px;color:var(--line)}.okruszki a{color:var(--muted)}
p.sub{font-size:17px;color:var(--muted);max-width:60em;margin:0 0 26px}
section.first{padding-top:56px}
h2.h3{font-size:22px;padding-top:0;margin:.2em 0 .5em}h2.h3::before{display:none}
.karty{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(270px,100%),1fr));gap:20px;margin-top:30px}
a.karta{display:block;border:1px solid var(--line);border-top:4px solid var(--blue);padding:18px 22px 20px;text-decoration:none;color:var(--ink);background:var(--paper)}
a.karta b{display:block;font-size:19px;font-weight:800;color:var(--blue-d);margin-bottom:6px}a.karta span{font-size:15.5px}
a.karta:hover{background:var(--soft);color:var(--ink)}
.faq h3{font-size:19px;margin:1.5em 0 .3em}.faq p{margin:.2em 0;max-width:50em}
.figlist{columns:2;column-gap:40px;padding-left:1.2em;font-size:15.5px}.figlist li{margin:.25em 0;break-inside:avoid}
table.dane{border-collapse:collapse;width:100%;font-size:15.5px;font-variant-numeric:tabular-nums}table.dane th,table.dane td{border-bottom:1px solid var(--line);padding:9px 10px;text-align:right}
table.dane th:first-child,table.dane td:first-child{text-align:left}table.dane thead th{border-bottom:2px solid var(--blue);color:var(--blue-d)}
.tabwrap{overflow-x:auto}.podpis{font-size:15px;color:var(--muted);max-width:60em}
.stopka-nav{display:flex;flex-wrap:wrap;gap:6px 18px;margin:0 0 14px;padding:0;list-style:none;font-size:15px}
nav.top a[aria-current]{border-bottom-color:var(--yellow);background:var(--blue-d)}
.nw{white-space:nowrap}
.kino img{display:block;width:100%;aspect-ratio:16/10;object-fit:contain;background:#fff;border:2px solid var(--blue);cursor:zoom-in}
@media(max-width:640px){.pagehead{padding:22px 0 30px}.figlist{columns:1}nav.top .wrap{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:thin}nav.top a{white-space:nowrap;flex:0 0 auto}}
"""


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(rel, text):
    p = os.path.join(DOCS, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def esc(t):
    return html.escape(t, quote=True)


def strip_tags(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


class Src:
    """Rozbiór dawnej strony jednoplikowej na części."""

    def __init__(self, lang):
        self.lang = lang
        s = read(os.path.join(ROOT, "site_src", lang + ".html"))
        self.raw = s
        self.head = s[: s.find("</head>")]
        self.css = re.search(r"<style[^>]*>(.*?)</style>", s, re.S).group(1)
        self.js = re.search(r"<script(?![^>]*ld\+json)[^>]*>(.*?)</script>", s, re.S).group(1)
        self.ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))["@graph"]
        body = s[s.find("<body"):]
        body = re.sub(r'(["\'(])(?:\.\./)?assets/', r"\1/assets/", body)
        self.body = body
        self.sections = {}
        for m in re.finditer(r'<section\b[^>]*\bid="([^"]+)"[^>]*>', body):
            end = body.find("</section>", m.start()) + len("</section>")
            self.sections[m.group(1)] = body[m.start():end]
        a = body.find('<section class="final-cta"')
        self.final_cta = body[a: body.find("</section>", a) + 10]
        a = body.find('<header class="hero"')
        self.hero = body[a: body.find("</header>", a) + 9]
        a = body.find("<footer")
        self.footer = body[a: body.find("</footer>", a) + 9]
        a = re.search(r'<div[^>]*class="lbox"', body).start()
        self.lbox = body[a: body.find("<script", a)].strip()
        m = re.search(r'<a class="brand"[^>]*>(.*?)</a>', body, re.S)
        self.brand = m.group(1)
        m = re.search(r'<div class="masthead">.*?(<a class="btn-main"[^>]*>.*?</a>)', body, re.S)
        self.mast_btn = m.group(1)
        self.meta = dict(re.findall(r'<meta\s+(?:name|property)="([^"]+)"\s+content="([^"]*)"', self.head))
        self.title = re.search(r"<title>(.*?)</title>", self.head, re.S).group(1)
        self.citation = re.findall(r'<meta\s+name="citation_[^>]+>', self.head)
        self.verify = re.search(r'<meta name="google-site-verification"[^>]*>', self.head).group(0)
        # ryciny
        r = self.sections["ryciny"]
        self.fig_small = re.search(r"<h2[^>]*>.*?<small>(.*?)</small></h2>", r, re.S).group(1)
        self.arts = {}
        self.art_order = []
        for m in re.finditer(r'<article\b[^>]*\bid="([^"]+)"[^>]*>', r):
            end = r.find("</article>", m.start()) + len("</article>")
            self.arts[m.group(1)] = r[m.start():end]
            self.art_order.append(m.group(1))
        a = r.find('<div class="atlas-wstep"')
        self.atlas = r[a: r.rfind("</div></section>")]
        self.zab = json.loads(re.search(r"const ZAB=(\{.*?\}\}\}),", self.js, re.S).group(1))

    def fig_meta(self, i):
        a = self.arts[i]
        nr = strip_tags(re.search(r'<p class="fig-nr">(.*?)</p>', a, re.S).group(1))
        ti = strip_tags(re.search(r"<h3>(.*?)</h3>", a, re.S).group(1))
        return nr, ti


def js_for(src):
    js = src.js
    js = re.sub(r"'(?:\.\./)?assets/anim/klatki/'", "'/assets/anim/klatki/'", js)
    js = js.replace('P="../"', 'P=""')
    marks = [(m.start(), m.group(0)) for m in re.finditer(r"^//.*$", js, re.M)]

    def seg(name):
        i = next(k for k, (_, t) in enumerate(marks) if name in t)
        a = marks[i][0]
        b = marks[i + 1][0] if i + 1 < len(marks) else len(js)
        return a, b

    guards = [("odtwarzacz klatek", "frame"), ("// wykres", "svg"), ("animowany schemat metody", "proces"),
              ("wyszukiwarka bibliografii", "szukaj"), ("pierwszy ekran", "hframe")]
    out = js
    for name, el in guards:
        a, b = seg(name)
        chunk = js[a:b]
        out = out.replace(chunk, "if(document.getElementById('%s')){\n%s\n}\n" % (el, chunk))
    return out


def home_redirect_js(lang):
    p = {k: PATH[k][lang] for k in PATH}
    rules = [
        (r"^(aplikacja|grudziadz)$", p["app"]), (r"^python$", p["python"]), (r"^jak$", p["method"]),
        (r"^slowniczek$", p["glossary"]), (r"^ludnosc$", p["sdg"]), (r"^ryciny$", p["figs"]),
        (r"^srs?\d", p["figs_rec"]), (r"^lups?\d", p["figs_sub"]), (r"^(at\d|atlas$)", p["figs_atlas"]),
        (r"^dane$", p["data"]), (r"^(bibliografia|bibd|bib|ref-)", p["refs"]),
    ]
    arr = ",".join("[/%s/,'%s']" % (r, u) for r, u in rules)
    return ("<script>(function(){var h=location.hash.slice(1);if(!h)return;var R=[%s];"
            "for(var i=0;i<R.length;i++){if(R[i][0].test(h)){location.replace(R[i][1]+'#'+h);return;}}})();</script>" % arr)


def nav_html(lang, cur):
    t = X.T[lang]
    top = cur
    while PARENT.get(top) not in (None, "home"):
        top = PARENT[top]
    links = []
    for k in X.NAV:
        ac = ' aria-current="page"' if k == cur else (' aria-current="true"' if k == top else "")
        links.append('<a href="%s"%s>%s</a>' % (PATH[k][lang], ac, esc(t["pages"][k]["nav"])))
    return '<nav class="top" aria-label="%s"><div class="wrap">%s</div></nav>' % (t["nav_label"], "".join(links))


def masthead(src, lang, cur):
    other = "en" if lang == "pl" else "pl"
    if lang == "pl":
        sw = '<a aria-current="page" lang="pl">PL</a><a href="%s" hreflang="en" title="English version" lang="en">EN</a>' % PATH[cur]["en"]
    else:
        sw = '<a href="%s" hreflang="pl" title="Wersja polska" lang="pl">PL</a><a aria-current="page" lang="en">EN</a>' % PATH[cur]["pl"]
    return ('<a class="skip" href="#tresc">%s</a>\n<div id="postep" aria-hidden="true"></div>\n'
            '<div class="masthead"><div class="wrap">\n<a class="brand" href="%s">%s</a>\n'
            '<span class="langsw" role="navigation" aria-label="Language">%s</span>\n%s\n</div></div>\n%s\n'
            % (X.T[lang]["skip"], PATH["home"][lang], src.brand, sw, src.mast_btn, nav_html(lang, cur)))


def crumbs(lang, cur):
    t = X.T[lang]
    chain = []
    k = cur
    while k:
        chain.append(k)
        k = PARENT[k]
    chain.reverse()
    items = []
    for k in chain:
        name = t["home_crumb"] if k == "home" else t["pages"][k]["nav"]
        if k == cur:
            items.append('<li aria-current="page">%s</li>' % esc(name))
        else:
            items.append('<li><a href="%s">%s</a></li>' % (PATH[k][lang], esc(name)))
    ld = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1,
         "name": t["home_crumb"] if k == "home" else t["pages"][k]["nav"],
         "item": SITE + PATH[k][lang]} for i, k in enumerate(chain)]}
    return '<nav class="okruszki" aria-label="%s"><ol>%s</ol></nav>' % (t["crumbs_label"], "".join(items)), ld


def pagehead(lang, cur, lead=None):
    t = X.T[lang]["pages"][cur]
    c, ld = crumbs(lang, cur)
    lead = lead or t.get("lead")
    return ('<header class="pagehead"><div class="wrap">%s<h1>%s</h1>%s</div></header>'
            % (c, re.sub(r"(\d{4}–\d{4})", r'<span class="nw">\1</span>', esc(t["h1"])), '<p class="lead">%s</p>' % esc(lead) if lead else "")), ld


def drop_h2(sec_html):
    """Usuwa pierwszy h2 sekcji (zastępuje go h1 podstrony), podtytuł zostaje jako akapit."""
    m = re.search(r"<h2[^>]*>(.*?)</h2>", sec_html, re.S)
    sm = re.search(r"<small>(.*?)</small>", m.group(1), re.S)
    rep = '<p class="sub">%s</p>' % sm.group(1) if sm else ""
    out = sec_html[: m.start()] + rep + sec_html[m.end():]
    return out.replace("<section", '<section data-first', 1)


def faq_html(lang, key):
    t = X.T[lang]
    qa = t["faq"][key]
    h = "".join("<h3>%s</h3><p>%s</p>" % (esc(q), esc(a)) for q, a in qa)
    ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
    return '<section class="alt" id="faq"><div class="wrap"><h2>%s</h2><div class="faq">%s</div></div></section>' % (t["faq_h"], h), ld


def cards(lang, keys, heading=None, sub=None, cls=""):
    t = X.T[lang]
    c = "".join('<a class="karta" href="%s"><b>%s</b><span>%s</span></a>'
                % (PATH[k][lang], esc(t["pages"][k]["nav"]), esc(t["pages"][k]["card"])) for k in keys)
    h = ""
    if heading:
        h = "<h2>%s%s</h2>" % (esc(heading), "<small>%s</small>" % esc(sub) if sub else "")
    return '<section class="%s"><div class="wrap">%s<div class="karty">%s</div></div></section>' % (cls, h, c)


def fmt_ha(v, lang):
    s = "{:,.0f}".format(v)
    return s.replace(",", " ") if lang == "pl" else s


def city_page(src, lang, key):
    t = X.T[lang]
    c = dict(t["cities"][key])
    tx = t["city"]
    z = src.zab[c["key"]]
    years = [1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025]
    c["a1990"] = fmt_ha(z["miasto"]["1990"], lang)
    c["a2025"] = fmt_ha(z["miasto"]["2025"], lang)
    lead = tx["lead"].format(**c)
    rows = "".join("<tr><td>%s</td>%s</tr>" % (t["zones"][zn], "".join("<td>%s</td>" % fmt_ha(z[zn][str(y)], lang) for y in years))
                   for zn in ("miasto", "strefa_0_2_5", "strefa_2_5_5"))
    table = ('<div class="tabwrap"><table class="dane"><thead><tr><th>%s</th>%s</tr></thead><tbody>%s</tbody></table></div><p class="podpis">%s</p>'
             % (t["zone_h"], "".join("<th>%d</th>" % y for y in years), rows, tx["tab_cap"]))
    m = re.search(r'<img[^>]*src="(/assets/sdg/%s)"[^>]*>' % re.escape(c["img"]), src.body)
    w = re.search(r'width="(\d+)"', m.group(0)).group(1)
    hh = re.search(r'height="(\d+)"', m.group(0)).group(1)
    alt = tx["alt_sdg"].format(**c)
    fig = ('<figure class="arkusz" style="margin-top:26px"><a class="lb" href="%s" data-cap="%s"><img decoding="async" loading="lazy" src="%s" width="%s" height="%s" alt="%s"></a></figure><p class="podpis" style="margin-top:22px">%s</p>'
           % (m.group(1), esc(alt), m.group(1), w, hh, esc(alt), tx["fig_cap"].format(**c)))
    links = "".join('<li><a href="%s">%s</a></li>' % (PATH[u][lang] if u in PATH else u, esc(n)) for u, n in tx["links"])
    other = "bydgoszcz" if key == "torun" else "torun"
    links += '<li><a href="%s">%s</a></li>' % (PATH[other][lang], esc(t["pages"][other]["h1"]))
    body = ('<section data-first><div class="wrap"><h2>%s</h2>%s</div></section>'
            '<section class="alt"><div class="wrap"><h2>%s</h2><p class="intro">%s</p>%s</div></section>'
            '<section><div class="wrap"><h2>%s</h2><p class="intro">%s</p><p class="podpis">%s</p><h2 class="h3" style="margin-top:40px">%s</h2><ul>%s</ul></div></section>'
            % (tx["h_tab"], table, tx["h_pop"], tx["pop"].format(**c), fig, tx["h_form"], tx["form"].format(**c), tx["caveat"], t["more_h"], links))
    return lead, body


def spis(src, lang, ids):
    li = "".join('<li><a href="#%s" aria-label="%s">%s</a></li>' % (i, esc(src.fig_meta(i)[0]), esc(re.sub(r"^\D+\s*", "", src.fig_meta(i)[0]) if not src.fig_meta(i)[0].startswith("A") else src.fig_meta(i)[0]))
                 for i in ids)
    return '<nav aria-label="%s"><ul class="spis">%s</ul></nav>' % (X.T[lang]["spis"], li)


def image_objects(page_html, lang):
    out = []
    seen = set()
    for m in re.finditer(r'<a\b[^>]*>', page_html):
        tag = m.group(0)
        if 'class="lb"' not in tag:
            continue
        url = re.search(r'href="([^"]+)"', tag).group(1)
        cap = html.unescape(re.search(r'data-cap="([^"]*)"', tag).group(1))
        if url in seen:
            continue
        seen.add(url)
        out.append({"@type": "ImageObject", "contentUrl": SITE + url, "name": cap[:110], "caption": cap,
                    "license": "https://creativecommons.org/licenses/by/4.0/",
                    "acquireLicensePage": SITE + PATH["data"][lang],
                    "creditText": "Grzegorz Górniak, Mieczysław Kunz (Nicolaus Copernicus University in Toruń)",
                    "creator": [{"@id": "https://orcid.org/0009-0009-9248-8018"}, {"@id": "https://orcid.org/0000-0002-3334-5238"}],
                    "copyrightNotice": "© 2026 Grzegorz Górniak, Mieczysław Kunz, CC BY 4.0"})
    return out


def build_lang(lang):
    src = Src(lang)
    t = X.T[lang]
    S = src.sections
    bodies, leads, extra_ld = {}, {}, {}

    # strona główna
    cards_home = cards(lang, [k for k in X.NAV], t["cards_h"], t["cards_sub"], cls="alt")
    bodies["home"] = src.hero + '\n<main id="tresc">\n' + S["pobierz"] + S["projekt"] + re.sub(r'^<section', '<section class="alt"', S["proces"]) + cards_home.replace('<section class="alt">', "<section>", 1) + S["animacje"] + S["wykres"] + src.final_cta + "\n</main>"

    f, ld = faq_html(lang, "app")
    bodies["app"] = drop_h2(S["aplikacja"]) + f + cards(lang, ["qgis", "python", "sdg", "method"], t["more_h"])
    extra_ld["app"] = [ld]
    bodies["qgis"] = t["qgis_body"].format(zip=X.QGIS_ZIP, repo=X.REPO, app=PATH["app"][lang], method=PATH["method"][lang]).replace("<section>", "<section data-first>", 1) + cards(lang, ["app", "python", "data"], t["more_h"], cls="alt")
    bodies["python"] = drop_h2(S["python"]) + cards(lang, ["app", "qgis", "data"], t["more_h"])
    bodies["method"] = S["proces"].replace("<section", "<section data-first", 1) + S["jak"] + cards(lang, ["figs_rec", "glossary", "refs", "app"], t["more_h"])
    f, ld = faq_html(lang, "sdg")
    bodies["sdg"] = drop_h2(S["ludnosc"]) + f + cards(lang, ["torun", "bydgoszcz", "app", "figs_sub"], t["more_h"])
    extra_ld["sdg"] = [ld]
    for ck in ("torun", "bydgoszcz"):
        leads[ck], bodies[ck] = city_page(src, lang, ck)

    groups = {
        "figs_rec": [i for i in src.art_order if re.match(r"srs?\d", i)],
        "figs_sub": [i for i in src.art_order if re.match(r"lups?\d", i)],
        "figs_atlas": [i for i in src.art_order if re.match(r"at\d", i)],
    }
    for g in ("figs_rec", "figs_sub"):
        bodies[g] = ('<section data-first id="ryciny-lista"><div class="wrap">%s\n%s</div></section>'
                     % (spis(src, lang, groups[g]), "\n".join(src.arts[i] for i in groups[g])))
    atlas = re.sub(r'<div class="atlas-wstep" id="atlas">\s*<h3>.*?</h3>', '<div class="atlas-wstep" id="atlas">', src.atlas, flags=re.S)
    atlas = re.sub(r'<h3 class="grupa">(.*?)</h3>', r'<h2 class="grupa">\1</h2>', atlas)
    bodies["figs_atlas"] = '<section data-first id="ryciny-lista"><div class="wrap">%s\n%s</div></section>' % (spis(src, lang, groups["figs_atlas"]), atlas)
    for g in groups:
        bodies[g] += cards(lang, [k for k in ("figs_rec", "figs_sub", "figs_atlas") if k != g] + ["method"], t["more_h"], cls="alt")
    lst = ""
    for g in ("figs_rec", "figs_sub", "figs_atlas"):
        lst += '<h3><a href="%s">%s</a></h3><ol class="figlist" style="list-style:none">%s</ol>' % (
            PATH[g][lang], esc(t["pages"][g]["nav"]),
            "".join('<li><a href="%s#%s">%s. %s</a></li>' % (PATH[g][lang], i, esc(src.fig_meta(i)[0]), esc(src.fig_meta(i)[1])) for i in groups[g]))
    bodies["figs"] = ('<section data-first><div class="wrap"><p class="sub">%s</p><div class="karty" style="margin-top:0">%s</div></div></section>'
                      '<section class="alt"><div class="wrap"><h2>%s</h2>%s</div></section>'
                      % (src.fig_small,
                         "".join('<a class="karta" href="%s"><b>%s (%d)</b><span>%s</span></a>' % (PATH[g][lang], esc(t["pages"][g]["nav"]), len(groups[g]), esc(t["pages"][g]["card"])) for g in groups),
                         t["figlist_h"], lst))

    bodies["glossary"] = drop_h2(S["slowniczek"]) + cards(lang, ["method", "sdg", "refs"], t["more_h"], cls="alt")
    terms = re.findall(r"<div><b>(.*?)</b>(.*?)</div>", S["slowniczek"], re.S)
    extra_ld["glossary"] = [{"@type": "DefinedTermSet", "@id": SITE + PATH["glossary"][lang] + "#terms", "name": t["pages"]["glossary"]["h1"], "inLanguage": lang,
                             "hasDefinedTerm": [{"@type": "DefinedTerm", "name": strip_tags(a), "description": strip_tags(b), "inDefinedTermSet": SITE + PATH["glossary"][lang] + "#terms"} for a, b in terms]}]
    bodies["data"] = drop_h2(S["dane"]) + cards(lang, ["app", "refs", "method"], t["more_h"], cls="alt")
    bodies["refs"] = drop_h2(S["bibliografia"]).replace('<details class="zwin" id="bibd">', '<details class="zwin" id="bibd" open>')

    # mapa identyfikatorów -> strona
    idmap = {}
    for k, b in bodies.items():
        for i in re.findall(r'\sid="([^"]+)"', b):
            idmap.setdefault(i, k)
    whole = {"aplikacja": "app", "python": "python", "proces": "method", "slowniczek": "glossary", "ludnosc": "sdg",
             "ryciny": "figs", "dane": "data", "bibliografia": "refs", "pobierz": "home", "projekt": "home"}

    page_ids = {k: set(re.findall(r'\sid="([^"]+)"', b)) for k, b in bodies.items()}

    def fix(b, cur):
        def rep(m):
            i = m.group(1)
            if i in page_ids[cur]:
                return m.group(0)
            if i in whole and whole[i] != cur:
                return 'href="%s"' % (PATH[whole[i]][lang] + ("#" + i if whole[i] == "home" else ""))
            tgt = idmap.get(i)
            if tgt is None or tgt == cur:
                return m.group(0)
            return 'href="%s#%s"' % (PATH[tgt][lang], i)
        return re.sub(r'href="#([^"]+)"', rep, b)

    by_type = {}
    for n in src.ld:
        by_type.setdefault(n["@type"], []).append(n)
    base_ld = by_type["Organization"] + by_type["Person"] + by_type["WebSite"]
    for n in by_type["SoftwareApplication"]:
        n.setdefault("operatingSystem", "Windows, Linux, macOS")
        n.setdefault("downloadUrl", X.DOI_APP)
        n["url"] = SITE + PATH["app"][lang]
    page_ld = {"home": by_type["SoftwareApplication"] + by_type["Dataset"], "app": by_type["SoftwareApplication"],
               "python": by_type["SoftwareSourceCode"], "data": by_type["Dataset"] + by_type["SoftwareSourceCode"]}
    web_tpl = by_type["WebPage"][0]

    js = js_for(src)
    jsname = "site.%s.js" % lang
    write("assets/" + jsname, js)
    jsv = hashlib.md5(js.encode()).hexdigest()[:8]
    css = FONT_CSS + src.css + EXTRA_CSS + "section[data-first]{padding-top:56px}"
    cssname = "site.%s.css" % lang
    write("assets/" + cssname, css)
    cssv = hashlib.md5(css.encode()).hexdigest()[:8]

    out = {}
    for k, _, _, _ in X.PAGES:
        other = "en" if lang == "pl" else "pl"
        url = SITE + PATH[k][lang]
        if k == "home":
            title, desc = src.title, src.meta["description"]
            head_block, crumb_ld = "", None
        else:
            p = t["pages"][k]
            title = p["title"] if (X.BRAND in p["title"] or len(p["title"]) > 44) else p["title"] + " | " + X.BRAND
            desc = p["desc"]
            head_block, crumb_ld = pagehead(lang, k, leads.get(k))
        body = fix(bodies[k], k)
        if k != "home":
            body = head_block + '\n<main id="tresc">\n' + body + "\n</main>"
        imgs = image_objects(body, lang) if k.startswith("figs_") or k in ("torun", "bydgoszcz") else []
        web = {"@type": "CollectionPage" if k == "figs" else "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": lang,
               "isPartOf": web_tpl["isPartOf"], "author": web_tpl["author"], "dateModified": TODAY,
               "primaryImageOfPage": web_tpl.get("primaryImageOfPage"), "image": web_tpl.get("image")}
        if k == "home":
            web["about"] = web_tpl.get("about")
            web["keywords"] = web_tpl.get("keywords")
        if imgs:
            web["image"] = [i["contentUrl"] for i in imgs[:3]]
            web["primaryImageOfPage"] = {"@type": "ImageObject", "contentUrl": imgs[0]["contentUrl"]}
        if crumb_ld:
            web["breadcrumb"] = crumb_ld
        graph = base_ld + [web] + page_ld.get(k, []) + extra_ld.get(k, []) + imgs
        og_img = src.meta["og:image"]
        footer = src.footer.replace("<p>©", '<ul class="stopka-nav" aria-label="%s">%s</ul>\n<p>©' % (
            t["footer_nav"], "".join('<li><a href="%s">%s</a></li>' % (PATH[q][lang], esc(t["pages"][q]["nav"])) for q in ["home"] + X.NAV)), 1)
        head = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Grzegorz Górniak, Mieczysław Kunz">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#0050AA">
<meta name="color-scheme" content="light">
{verify}
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pl" href="{pl}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="x-default" href="{en}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Land Cover Rewind">
<meta property="og:locale" content="{loc}">
<meta property="og:locale:alternate" content="{loc2}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="1320">
<meta property="og:image:height" content="726">
<meta property="og:image:alt" content="{ogalt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ogimg}">
{cit}<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png?v=2" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="preload" href="/assets/fonts/figtree-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="/assets/{cssname}?v={cssv}">
{redir}<script type="application/ld+json">{ld}</script>
</head>
<body>
""".format(lang=lang, title=esc(title) if k != "home" else title, desc=esc(desc) if k != "home" else desc, verify=src.verify, url=url,
           pl=SITE + PATH[k]["pl"], en=SITE + PATH[k]["en"], loc="pl_PL" if lang == "pl" else "en_GB", loc2="en_GB" if lang == "pl" else "pl_PL",
           ogimg=og_img, ogalt=src.meta.get("og:image:alt", ""),
           cit="".join(c + "\n" for c in src.citation) if k in ("home", "data") else "",
           preload='<link rel="preload" as="image" href="/assets/anim/klatki/built_2025.jpg" fetchpriority="high">\n' if k == "home" else "",
           cssv=cssv, cssname=cssname, redir=home_redirect_js(lang) + "\n" if k == "home" else "",
           ld=json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")))
        page = head + masthead(src, lang, k) + body + "\n" + footer + "\n" + src.lbox + '\n<script src="/assets/%s?v=%s" defer></script>\n</body>\n</html>\n' % (jsname, jsv)
        page = page.replace("<section data-first", "<section data-first")
        out[k] = page
    return src, out


def stills_for_missing_videos(page, lang):
    """Gdy pliku MP4 nie ma w docs/, zamiast niedziałającego odtwarzacza pokazuje kadr (plakat) filmu."""
    from PIL import Image
    hit = [0]

    def rep(m):
        tag = m.group(0)
        srcm = re.search(r'<source[^>]*src="(/assets/[^"]+)"', tag)
        post = re.search(r'poster="(/assets/[^"]+)"', tag)
        if not srcm or not post or os.path.exists(os.path.join(DOCS, srcm.group(1).lstrip("/"))):
            return tag
        lab = re.search(r'aria-label="([^"]*)"', tag)
        lab = lab.group(1) if lab else ""
        w, h = Image.open(os.path.join(DOCS, post.group(1).lstrip("/"))).size
        hit[0] += 1
        return '<a class="lb" href="%s" data-cap="%s"><img decoding="async" loading="lazy" src="%s" width="%d" height="%d" alt="%s"></a>' % (post.group(1), lab, post.group(1), w, h, lab)
    page = re.sub(r"<video\b.*?</video>", rep, page, flags=re.S)
    if hit[0]:
        note = "Filmy są chwilowo niedostępne; poniżej pokazano kadry z animacji." if lang == "pl" else "The videos are temporarily unavailable; stills from the animations are shown below."
        page = page.replace('<div class="kino">', '<p class="notka">%s</p>\n<div class="kino">' % note, 1)
    return page


def webp_wrap(page):
    def rep(m):
        tag = m.group(0)
        if " id=" in tag:
            return tag
        s = re.search(r'src="(/assets/[^"]+\.(?:jpg|png))"', tag)
        if not s:
            return tag
        w = os.path.splitext(s.group(1))[0] + ".webp"
        if not os.path.exists(os.path.join(DOCS, w.lstrip("/"))):
            return tag
        return '<picture><source type="image/webp" srcset="%s">%s</picture>' % (w, tag)
    return re.sub(r"<img\b[^>]*>", rep, page)


def main():
    allp = {}
    for lang in ("pl", "en"):
        src, pages = build_lang(lang)
        for k, p in pages.items():
            p = webp_wrap(stills_for_missing_videos(p, lang))
            write(PATH[k][lang].lstrip("/") + "index.html", p)
            allp[(k, lang)] = p
        # 404 (tylko raz, dwujęzyczna lista)
    t = X.T
    links = "".join('<li><a href="%s">%s</a> · <a href="%s" lang="en">%s</a></li>' % (PATH[k]["pl"], esc(t["pl"]["pages"][k]["nav"]), PATH[k]["en"], esc(t["en"]["pages"][k]["nav"])) for k in ["home"] + X.NAV)
    write("404.html", """<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>%s | Land Cover Rewind</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/site.pl.css"></head><body><header class="pagehead"><div class="wrap"><h1>%s / <span lang="en">%s</span></h1><p class="lead">%s <span lang="en">%s</span></p></div></header><main id="tresc"><section data-first><div class="wrap"><ul>%s</ul></div></section></main></body></html>
""" % (t["pl"]["nf_title"], t["pl"]["nf_title"], t["en"]["nf_title"], t["pl"]["nf_text"], t["en"]["nf_text"], links))

    # sitemap
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for k, _, _, _ in X.PAGES:
        for lang in ("pl", "en"):
            sm.append("<url><loc>%s</loc><lastmod>%s</lastmod>" % (SITE + PATH[k][lang], TODAY))
            for hl, l2 in (("pl", "pl"), ("en", "en"), ("x-default", "en")):
                sm.append('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (hl, SITE + PATH[k][l2]))
            p = allp[(k, lang)]
            body = p[p.find("<body"):]
            imgs = []
            for u in re.findall(r'(?:src|href)="(/assets/[^"]+\.(?:jpg|png))"', body):
                if u not in imgs and "orcid" not in u:
                    imgs.append(u)
            if k == "home":
                imgs += ["/assets/anim/klatki/" + f for f in sorted(os.listdir(os.path.join(DOCS, "assets/anim/klatki"))) if f.endswith(".jpg") and "/assets/anim/klatki/" + f not in imgs]
            for u in imgs:
                sm.append("<image:image><image:loc>%s</image:loc></image:image>" % (SITE + u))
            sm.append("</url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", "# Wszystkie roboty, w tym wyszukiwarki i asystenci AI (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended), mają dostęp do całej strony.\nUser-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)

    # llms.txt
    L = ["# Land Cover Rewind", "",
         "> Open project of the Nicolaus Copernicus University in Toruń (Grzegorz Górniak, Mieczysław Kunz): reconstruction of built-up land in Toruń and Bydgoszcz (Poland), 1985–2025, from the Landsat archive with a Random Forest classifier trained on Dynamic World 2025 labels, and a free tool (Land Cover Rewind) that runs the same workflow for any area without a Google account.", "",
         "Code licence: MIT. Data and site texts: CC BY 4.0. Tool DOI: 10.5281/zenodo.24332551. Raster data DOI: 10.5281/zenodo.24155226. Code and result data DOI: 10.5281/zenodo.24076776.", ""]
    for lang, head in (("en", "## Pages (English)"), ("pl", "## Strony (polski)")):
        L.append(head)
        L.append("")
        for k in ["home"] + X.NAV + ["figs_rec", "figs_sub", "figs_atlas"]:
            p = X.T[lang]["pages"][k]
            if k == "home":
                L.append("- [%s](%s)" % ("Land Cover Rewind", SITE + PATH[k][lang]))
            else:
                L.append("- [%s](%s): %s" % (p["h1"], SITE + PATH[k][lang], p["desc"]))
        L.append("")
    L += ["## Repositories", "", "- [GitHub](%s)" % X.REPO, "- [Zenodo, tool](%s)" % X.DOI_APP, ""]
    write("llms.txt", "\n".join(L))
    print("zbudowano", len(allp), "stron")


if __name__ == "__main__":
    main()
