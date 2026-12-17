#!/usr/bin/env python3
"""Erzeugt die Ausgaben, die aus index.html abgeleitet werden. Aufruf: python3 build.py"""
import pathlib

root = pathlib.Path(__file__).parent
src = (root / "index.html").read_text(encoding="utf-8")


def swap(text, old, new):
    assert text.count(old) == 1, f"nicht genau einmal gefunden: {old}"
    return text.replace(old, new)


def write(folder, text):
    out = root / folder
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(text, encoding="utf-8")
    print(f"{folder}/index.html geschrieben")


# Block „Hilfe & mehr“: passende Hilfelinks je Seite, eingesetzt zwischen <!-- hilfe --> und <!-- /hilfe -->
HILFE = {
    "/": [("/hilfe/#ablauf", "So läuft ein Spiel"), ("/hilfe/#fragetypen", "Alle Fragetypen"), ("/hilfe/#buchstabensalat", "Buchstabensalat auf Zeit"),
          ("/hilfe/#punkte", "Joker und Punkte"), ("/hilfe/#anmeldung", "Warum ab drei Spielern ein Konto?"), ("/hilfe/#melden", "Fehler oder fehlende Marke melden"),
          ("/neu/", "Neuigkeiten: Buchstabensalat und Türkei")],
    "/marken/": [("/hilfe/#ablauf", "So funktioniert das Quiz"), ("/hilfe/#fragetypen", "Fragetypen"), ("/quellen/", "Woher die Zuordnungen stammen"),
                 ("/hilfe/#melden", "Marke fehlt oder stimmt nicht? So meldest du sie")],
    "/quellen/": [("/marken/", "Alle Eigenmarken nach Land und Kette"), ("/hilfe/#marken", "Wie die Markendatenbank entsteht"), ("/hilfe/#melden", "Fehler melden")],
    "/impressum/": [("/hilfe/", "Hilfe und Spielregeln"), ("/hilfe/#melden", "Fehler oder fehlende Marke melden"), ("/datenschutz/", "Datenschutz")],
    "/datenschutz/": [("/hilfe/#anmeldung", "Anmeldung per E-Mail-Link"), ("/hilfe/", "Hilfe und Spielregeln"), ("/impressum/", "Impressum")],
    "/hilfe/": [("/neu/", "Was ist neu?"), ("/marken/", "Eigenmarken-Liste"), ("/quellen/", "Quellen der Markendatenbank"), ("/datenschutz/", "Was bei der Anmeldung gespeichert wird")],
    "/neu/": [("/hilfe/", "Hilfe und Spielregeln"), ("/hilfe/#buchstabensalat", "Regeln zum Buchstabensalat"), ("/marken/#tuerkei", "Türkische Eigenmarken"),
              ("/hilfe/#melden", "Fehler oder fehlende Marke melden")],
    "404": [("/hilfe/", "Hilfe und Spielregeln"), ("/hilfe/#fragetypen", "Fragetypen"), ("/marken/", "Eigenmarken-Liste")],
}
HILFE_CSS = ".dq-rel{max-width:760px;margin:28px auto 0;padding:0 max(4vw,16px)}.dq-rel h2{font-size:19px;margin:0 0 6px}.dq-rel ul{margin:0;padding-left:20px}.dq-rel li{margin:2px 0}.band .dq-rel{padding:0;margin-top:20px}"


def hilfe(text, seite):
    import html as _h, re as _re
    li = "".join(f'<li><a href="{u}">{_h.escape(t)}</a></li>' for u, t in HILFE[seite])
    neu = f'<!-- hilfe --><nav class="dq-rel" aria-label="Hilfe und mehr"><style>{HILFE_CSS}</style><h2>Hilfe &amp; mehr</h2><ul>{li}</ul></nav><!-- /hilfe -->'
    out, n = _re.subn(r"<!-- hilfe -->.*?<!-- /hilfe -->", lambda m: neu, text, flags=_re.S)
    assert n == 1, f"Markierung <!-- hilfe --> fehlt oder doppelt ({seite})"
    return out


def hilfe_datei(pfad, seite):
    p = root / pfad
    alt = p.read_text(encoding="utf-8")
    neu = hilfe(alt, seite)
    if neu != alt:
        p.write_text(neu, encoding="utf-8")
        print(f"{pfad}: Hilfe-Block aktualisiert")


hilfe_datei("index.html", "/")
src = (root / "index.html").read_text(encoding="utf-8")
for pfad, seite in [("quellen/index.html", "/quellen/"), ("impressum/index.html", "/impressum/"), ("datenschutz/index.html", "/datenschutz/"),
                    ("hilfe/index.html", "/hilfe/"), ("neu/index.html", "/neu/"), ("404.html", "404")]:
    hilfe_datei(pfad, seite)


# Testseite /beta: gleiche Ausgabe wie die Hauptseite, nicht in Suchmaschinen, eigene Zählung
beta = swap(src, "const BETA=false;", "const BETA=true;")
beta = swap(beta, "<title>DisQuiz – das Eigenmarken-Quiz: Wem gehört die Marke?</title>", '<title>DisQuiz Beta</title><meta name="robots" content="noindex">')
# kein Canonical auf die Hauptseite: noindex und Canonical zusammen widersprechen sich
beta = swap(beta, '<link rel="canonical" href="https://disquiz.com/">', "")
write("beta", beta)


# Statische Markenliste /marken/: alle Marken als lesbares HTML, damit Suchmaschinen sie finden
import json, re, html, datetime
db = json.loads(re.search(r"const DB=(\{.*?\});\n", src).group(1))
LANDNAME = dict(re.findall(r"(\w\w):'([^']+)'", re.search(r",LANDNAME=\{(.*?)\}", src).group(1)))
FELDNAME = {"uk": "Großbritannien", "balt": "Baltikum (Estland, Lettland, Litauen)"}
FELDIN = {"uk": "in Großbritannien", "balt": "im Baltikum"}
LANDIN = dict(re.findall(r"(\w\w):'([^']+)'", re.search(r",LANDIN=\{(.*?)\}", src).group(1)))
ORDER = ["at", "ch", "es", "nl", "be", "lu", "fr", "dk", "no", "se", "fi", "pt", "pl", "cz", "it", "uk", "ie", "balt",
         "hu", "sk", "si", "hr", "gr", "bg", "ro", "rs", "tr"]
fname = lambda f: FELDNAME.get(f) or LANDNAME[f.upper()]
fin = lambda f: FELDIN.get(f) or LANDIN[f.upper()]
e = html.escape


def slug(t):
    t = t.replace("İ", "I").lower().translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "&": "und", "'": "",
                                                         "ı": "i", "ş": "s", "ğ": "g", "ç": "c"}))
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def item(m, heim):
    extra = []
    if m.get("notiz"):
        extra.append(e(m["notiz"]))
    if m.get("auch"):
        extra.append("Auch bei " + e(", ".join(m["auch"])))
    weg = [f for f in ORDER if f != heim and m.get(f) in ("o", "p")]
    if weg:
        extra.append("Auch " + ", ".join(fin(f) for f in weg))
    t = f'<li><b>{e(m["name"])}</b> <span class="k">{e(m["kat"])}</span>'
    return t + (f'<br><span class="n">{". ".join(extra)}</span>' if extra else "") + "</li>"


def block(feld, ketten, marken):
    out, toc = [], []
    groups = {}
    for m in marken:
        groups.setdefault(m["kette"], []).append(m)
    for k in ketten + sorted(set(groups) - set(ketten)):
        ms = sorted(groups.get(k, []), key=lambda m: m["name"].lower())
        if not ms:
            continue
        a = slug(f"{feld}-{k}") if feld != "de" else slug(k)
        toc.append(f'<a href="#{a}">{e(k)}</a>')
        out.append(f'<h3 id="{a}">Eigenmarken von {e(k)} <span class="c">({len(ms)})</span></h3><ul>' + "".join(item(m, feld) for m in ms) + "</ul>")
    return toc, out


alle = db["marken"]


def heimat(m):
    """Land, unter dem eine Marke steht: deutsche Kette ohne nur = Deutschland, sonst nur oder das Land der Kette."""
    if m.get("nur"):
        return m["nur"]
    if m["kette"] in db["ketten"]:
        return "de"
    passend = [f for f in ORDER if m["kette"] in db["laender"].get(f, {}).get("ketten", [])]
    return next((f for f in passend if m.get(f)), passend[0] if passend else "de")


de = [m for m in alle if heimat(m) == "de"]
toc_de, body_de = block("de", db["ketten"], de)
teile = [f'<h2 id="deutschland">Deutschland</h2><p class="toc">{" · ".join(toc_de)}</p>' + "".join(body_de)]
laender_toc = ['<a href="#deutschland">Deutschland</a>']
for f in ORDER:
    ms = [m for m in alle if heimat(m) == f]
    if not ms:
        continue
    toc, body = block(f, db["laender"].get(f, {}).get("ketten", []), ms)
    a = slug(fname(f).split(" (")[0])
    laender_toc.append(f'<a href="#{a}">{e(fname(f).split(" (")[0])}</a>')
    teile.append(f'<h2 id="{a}">{e(fname(f))}</h2><p class="toc">{" · ".join(toc)}</p>' + "".join(body))

style = re.search(r"<style>(.*?)</style>", (root / "quellen" / "index.html").read_text(encoding="utf-8"), re.S).group(1)
style += ("ul{padding-left:20px}li{margin:0 0 6px}.k{color:var(--mut);font-size:14px}.n{color:var(--mut);font-size:15px}"
          ".c{color:var(--mut);font-weight:400}.toc{font-size:15px;line-height:1.9}.toc a{white-space:nowrap}"
          ".cta{display:inline-block;background:#ffd60a;color:#17171a;padding:10px 18px;border-radius:999px;text-decoration:none;font-weight:600;margin:6px 0 4px}"
          "#q{width:100%;font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);margin:8px 0 4px}")
n_de, n_all = len(de), len(alle)
desc = (f"Liste von {n_all} Handelsmarken und Eigenmarken: Welche Marke gehört zu Aldi, Lidl, Rewe, Edeka, Kaufland, "
        f"Netto, Penny, dm oder Rossmann? Dazu Eigenmarken aus {len(laender_toc) - 1} weiteren europäischen Ländern.")
marken_html = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eigenmarken-Liste: Welche Marke gehört zu Aldi, Lidl, Rewe &amp; Co.? – DisQuiz</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="https://disquiz.com/marken/">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="DisQuiz">
<meta property="og:title" content="Eigenmarken-Liste: Welche Marke gehört zu welcher Kette?"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="https://disquiz.com/marken/"><meta property="og:image" content="https://disquiz.com/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Pop-Art-Konservendose „Riverton Baked Beans“, eine erfundene Eigenmarke, ein Mauszeiger klickt auf den Namen. Daneben der Text: Wem gehört die Marke? disquiz.com – Das Eigenmarken-Quiz"><meta name="twitter:image:alt" content="Pop-Art-Konservendose „Riverton Baked Beans“, eine erfundene Eigenmarke, ein Mauszeiger klickt auf den Namen. Daneben der Text: Wem gehört die Marke? disquiz.com – Das Eigenmarken-Quiz">
<meta name="twitter:card" content="summary_large_image">
<style>{style}</style></head>
<body>
<header><div class="wrap"><h1>Eigenmarken von Aldi, Lidl, Rewe &amp; Co.</h1><p><a href="/">Zurück zu DisQuiz</a></p></div></header>
<main class="wrap">
<p>Parkside gehört zu Lidl, Milsani zu Aldi, Balea zu dm: Supermärkte, Discounter und Drogerien verkaufen viele Produkte unter eigenen Namen. Diese Handelsmarken (auch Eigenmarken genannt) stehen hier nach Kette sortiert, {n_de} aus Deutschland und {n_all - n_de} aus anderen europäischen Ländern.</p>
<p>Wer weiß sie auswendig? Im Quiz ziehen alle reihum eine Marke und raten die Kette.</p>
<p><a class="cta" href="/?ref=markenliste">Jetzt das Quiz spielen</a></p>
<p class="n">Mit Filtern nach Kette und Kategorie und mit Quellenangaben: <a href="/?marken">interaktive Markendatenbank</a>.</p>
<input id="q" type="search" placeholder="Marke suchen …" aria-label="Marke suchen">
<p class="toc">{" · ".join(laender_toc)}</p>
{"".join(teile)}
<p>Die Zuordnung stammt aus öffentlichen Quellen und kann Fehler enthalten. Mehr dazu unter <a href="/quellen/">Quellen</a>. Fehlt eine Marke? Im <a href="/?ref=markenliste">Spiel</a> unten auf „Eigenmarke melden“ tippen. Markennamen gehören den jeweiligen Handelsunternehmen.</p>
</main>
<!-- hilfe --><!-- /hilfe -->
<footer><div class="wrap"><a href="/">DisQuiz</a> · <a href="/hilfe/">Hilfe</a> · <a href="/quellen/">Quellen</a> · <a href="/impressum/">Impressum</a> · <a href="/datenschutz/">Datenschutz</a></div></footer>
<script>
q.oninput=()=>{{const t=q.value.trim().toLowerCase();document.querySelectorAll('main li').forEach(li=>li.hidden=t&&!li.textContent.toLowerCase().includes(t));
document.querySelectorAll('main h3').forEach(h=>{{const ul=h.nextElementSibling;h.hidden=ul.hidden=t&&![...ul.children].some(li=>!li.hidden)}})}}
</script>
</body></html>
'''
write("marken", hilfe(marken_html, "/marken/"))

heute = datetime.date.today().isoformat()
urls = ["/", "/neu/", "/hilfe/", "/marken/", "/quellen/", "/impressum/", "/datenschutz/"]
(root / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>https://disquiz.com{u}</loc><lastmod>{heute}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
print("sitemap.xml geschrieben")

# llms.txt: Text von Hand gepflegt, Zahlen und Länderliste kommen aus index.html
lands = json.loads(re.search(r"const LANDS=(\[.*?\])", src).group(1))
n_sprachen = len(re.findall(r"^ [a-z]{2}:\{name:", src, re.M))
n_marken = len(db["marken"])
rund = (n_marken - 1) // 50 * 50  # „über 850“ bei 853, nie gleich der echten Zahl
llms = (root / "llms.txt").read_text(encoding="utf-8")
for pat, neu in [
    (r"Über \d+ Eigenmarken aus \d+ Ländern", f"Über {rund} Eigenmarken aus {len(lands)} Ländern"),
    (r"\d+\+ own brands from \d+ countries", f"{rund}+ own brands from {len(lands)} countries"),
    (r"Fragen in \d+ Sprachen", f"Fragen in {n_sprachen} Sprachen"),
    (r"International: \d+ Länder\.", f"International: {len(lands)} Länder."),
    (r"^- Länder: .*$", "- Länder: " + ", ".join(LANDNAME[l] for l in lands)),
]:
    llms, n = re.subn(pat, neu, llms, flags=re.M)
    assert n, f"llms.txt: nicht gefunden: {pat}"
(root / "llms.txt").write_text(llms, encoding="utf-8")
print(f"llms.txt geschrieben ({rund}+ Marken, {len(lands)} Länder, {n_sprachen} Sprachen)")
