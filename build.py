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


# Solo-Ausgabe: ein Spieler, ohne Login
solo = swap(src, "const SOLO=false;", "const SOLO=true;")
write("solo", solo)

# Testseite: Party-Version mit eingeschaltetem Login. Der Schlüssel ist der öffentliche (publishable).
# Zum Scharfschalten dieselben Werte in AUTH in index.html eintragen.
AUTH_OFF = "const AUTH={url:'',key:'',privacy:'/datenschutz/'};"
AUTH_ON = ("const AUTH={url:'https://sdyojumdrtjrfljfxqpe.supabase.co',"
           "key:'sb_publishable_E0Qjvu7braUzNvZI1Sa8rg_j_Jg2XWp',privacy:'/datenschutz/'};")
if AUTH_OFF in src:
    beta = swap(src, AUTH_OFF, AUTH_ON)
    beta = swap(beta, "SOLO_PATH='solo/'", "SOLO_PATH='../solo/'")
    # Gemeinsame Ausgabe: Solo und Party auf einer Seite, Spieler im Kopf, ab 3 Spielern Anmeldung
    beta = swap(beta, "const UNI=false;", "const UNI=true;")
    beta = swap(beta, "<title>DisQuiz</title>", '<title>DisQuiz</title><meta name="robots" content="noindex">')
    write("beta", beta)
