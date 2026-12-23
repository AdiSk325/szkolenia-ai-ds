#!/usr/bin/env python3
"""Porównuje pliki artefaktu Slides z zrodlo/ talii w repo, zanim cokolwiek zmienisz.

Trener poprawia talię w artefakcie ręcznie; te zmiany nie trafiają same do repo
(v9: slajdy riemann i wedka różniły się od zrodlo/). Pobierz aktualne pliki artefaktu
(list_files, read_file z paths) do katalogu, który odwzorowuje ścieżki artefaktu
(project/deck.json, project/deck.css, project/slides/<id>.html), i uruchom:

  python porownaj_z_artefaktem.py <katalog_z_artefaktu> moduly/NN-x/slajdy/vK/zrodlo [--zapisz]

Wypisuje pliki różne, tylko w artefakcie i tylko w repo. Z --zapisz kopiuje wersje
z artefaktu do zrodlo/ (wygrywa ręczna zmiana trenera) i dopisuje wpis do
moduly/NN-x/slajdy/vK/kontrola/synchronizacja.md (data, pliki). audyt.py nie
przepuszcza talii bez tego pliku (R3).

Kod wyjścia: 0 brak różnic albo zapisano, 1 są różnice (bez --zapisz), 2 zły argument.
"""
import argparse
import datetime as dt
import hashlib
import shutil
import sys
from pathlib import Path


def pliki_artefaktu(a: Path):
    base = a / "project" if (a / "project").exists() else a
    out = {}
    for n in ("deck.json", "deck.css"):
        if (base / n).exists():
            out[n] = base / n
    for p in sorted((base / "slides").glob("*.html")):
        out[f"slides/{p.name}"] = p
    return out


def pliki_repo(z: Path):
    out = {}
    for n in ("deck.json", "deck.css"):
        if (z / n).exists():
            out[n] = z / n
    for p in sorted((z / "slides").glob("*.html")):
        out[f"slides/{p.name}"] = p
    return out


def sha(p: Path):
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n").rstrip()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("artefakt")
    ap.add_argument("zrodlo")
    ap.add_argument("--zapisz", action="store_true", help="skopiuj wersje z artefaktu do zrodlo/ i zapisz wpis synchronizacji")
    a = ap.parse_args()
    art, z = Path(a.artefakt), Path(a.zrodlo)
    if not art.is_dir() or not z.is_dir():
        ap.error("oba argumenty muszą być katalogami")
    pa, pr = pliki_artefaktu(art), pliki_repo(z)
    rozne = [k for k in sorted(pa.keys() & pr.keys()) if sha(pa[k]) != sha(pr[k])]
    tylko_art = sorted(pa.keys() - pr.keys())
    tylko_repo = sorted(pr.keys() - pa.keys())
    for k in rozne:
        print(f"różny       {k}")
    for k in tylko_art:
        print(f"tylko w artefakcie  {k}")
    for k in tylko_repo:
        print(f"tylko w repo        {k}")
    if not (rozne or tylko_art or tylko_repo):
        print("bez różnic")
    if a.zapisz:
        for k in rozne + tylko_art:
            dst = z / k
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(pa[k], dst)
        log = z.parent / "kontrola" / "synchronizacja.md"
        log.parent.mkdir(parents=True, exist_ok=True)
        if not log.exists():
            log.write_text("# Synchronizacja z artefaktem\n\n| Data | Z artefaktu do repo | Tylko w repo |\n| --- | --- | --- |\n", encoding="utf-8")
        with log.open("a", encoding="utf-8") as f:
            f.write(f"| {dt.datetime.now():%Y-%m-%d %H:%M} | {', '.join(rozne + tylko_art) or 'bez różnic'} | {', '.join(tylko_repo) or '–'} |\n")
        print(f"→ {log}")
        return 0
    return 1 if (rozne or tylko_art) else 0


if __name__ == "__main__":
    sys.exit(main())
