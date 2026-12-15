#!/usr/bin/env python3
"""Składa talię HTML z plików źródłowych artefaktu Slides i wyciąga notatki prowadzącego.

Źródło (slajdy/vN/zrodlo/): deck.json (kolejność, sekcje, fonty), deck.css, slides/<id>.html,
opcjonalnie zasoby.json ({"<id bloba>": "obrazy/plik.jpg"}) i katalog obrazy/.
Adresy /_blob/<id> z artefaktu zamienia na pliki z obrazy/, żeby talia działała poza artefaktem.

Wynik w katalogu wyjścia: prezentacja-<wersja>.html (wszystkie odsłony widoczne, do PDF i zrzutów)
i notatki-prowadzacego-<wersja>.md.

Użycie: python skladaj.py moduly/00-x/slajdy/v8/zrodlo v8 moduly/00-x/slajdy/v8
"""
import html
import json
import os
import re
import sys
from pathlib import Path

EXTRA = """
html,body{margin:0;padding:0;background:#222}
section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;margin:0 auto 24px;page-break-after:always;break-after:page}
aside{display:none!important}
.rise{animation:none!important;opacity:1!important;transform:none!important}
.fragment{opacity:1!important;animation:none!important}
@page{size:1920px 1080px;margin:0}
@media print{body{background:none}section{margin:0}}
"""


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    src, ver, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    d = json.loads((src / "deck.json").read_text(encoding="utf-8"))
    css = (src / "deck.css").read_text(encoding="utf-8")
    zasoby = json.loads((src / "zasoby.json").read_text(encoding="utf-8")) if (src / "zasoby.json").exists() else {}
    rel_src = os.path.relpath(src, out)
    links = "".join(f'<link rel="stylesheet" href="{f["href"]}">' for f in d.get("faces", {}).values())
    start = {v["start"]: v["description"] for v in d.get("sections", {}).values()}
    secs, missing, blobs = [], [], set()
    notes = [f'# Notatki prowadzącego: {d["title"]}\n',
             "Wyciągnięte z notatek prelegenta (`<aside>`) każdego slajdu przez skladacz-talii/scripts/skladaj.py.\n"]
    for sid in d["order"]:
        p = src / "slides" / f"{sid}.html"
        if not p.exists():
            missing.append(sid)
            continue
        h = p.read_text(encoding="utf-8")
        # klip wideo żyje w plikach projektu (MP4 nie trafia do repo); w PDF i HTML zostaje plakat
        wideo = set(re.findall(r'data-video="/_blob/([0-9a-f]+)"', h))

        def blob(m):
            k = m.group(1)
            if k in zasoby and zasoby[k].startswith("pliki-projektu:"):
                return m.group(0)  # klip: plik jest w plikach projektu Claude, nie w repo
            if k in zasoby:
                return f"{rel_src}/{zasoby[k]}"
            if k not in wideo:
                blobs.add(k)
            return m.group(0)

        h = re.sub(r"/_blob/([0-9a-f]+)", blob, h)
        secs.append(h)
        if sid in start:
            notes.append(f"\n## Sekcja: {start[sid]}\n")
        m = re.search(r"<(h[12]|p)[^>]*>(.*?)</\1>", h, re.S)
        if m:
            title = re.sub(r"<[^>]+>", " ", m.group(2))
        else:  # kadr bez tekstu (np. animacja): tytuł z opisu alternatywnego obrazu
            alt = re.search(r'alt="([^"]+)"', h)
            title = alt.group(1) if alt else sid
        title = html.unescape(re.sub(r"\s+", " ", title).strip())[:80]
        a = re.findall(r"<aside[^>]*>(.*?)</aside>", h, re.S)
        txt = html.unescape(re.sub(r"<[^>]+>", "", " ".join(a))).strip()
        notes.append(f"\n### {len(secs)}. {title} (`{sid}`)\n\n{txt or '_(brak notatek)_'}\n")
    doc = (f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>{html.escape(d["title"])}</title>'
           f"{links}<style>{css}\n{EXTRA}</style></head><body>\n" + "\n".join(secs) + "\n</body></html>")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"prezentacja-{ver}.html").write_text(doc, encoding="utf-8")
    (out / f"notatki-prowadzacego-{ver}.md").write_text("\n".join(notes), encoding="utf-8")
    print(f"{len(secs)} slajdów → {out}/prezentacja-{ver}.html")
    if missing:
        print("BŁĄD: brak plików slajdów:", ", ".join(missing))
    if blobs:
        print("UWAGA: obrazy bez pliku w zasoby.json (nie pokażą się poza artefaktem):", ", ".join(sorted(blobs)))
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
