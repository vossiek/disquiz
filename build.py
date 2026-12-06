#!/usr/bin/env python3
"""Erzeugt die Ausgaben, die aus index.html abgeleitet werden. Aufruf: python3 build.py"""
import pathlib
root = pathlib.Path(__file__).parent
src = (root / "index.html").read_text(encoding="utf-8")
flag = "const SOLO=false;"
assert src.count(flag) == 1, "SOLO-Schalter nicht gefunden"
out = root / "solo"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(src.replace(flag, "const SOLO=true;"), encoding="utf-8")
print("solo/index.html geschrieben")
