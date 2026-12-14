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


# Testseite /beta: gleiche Ausgabe wie die Hauptseite, nicht in Suchmaschinen, eigene Zählung
beta = swap(src, "const BETA=false;", "const BETA=true;")
beta = swap(beta, "<title>DisQuiz</title>", '<title>DisQuiz</title><meta name="robots" content="noindex">')
write("beta", beta)
