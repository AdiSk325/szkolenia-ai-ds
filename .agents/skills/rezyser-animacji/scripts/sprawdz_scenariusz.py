#!/usr/bin/env python3
"""Sprawdza scenariusz animacji (scenariusz.md) przed renderem, bez Manima.

Czyta tabelę metadanych (Długość docelowa, Status, Klasa sceny) i tabelę „Beaty”
(ID | Czas | Obraz i ruch | Tekst na ekranie | Narracja | Muzyka) i sprawdza:
  - ID beatów: format NN-slug, bez powtórzeń;
  - czasy: od 0:00, bez dziur i nakładek, koniec w długości docelowej
    (domyślnie 45 s; przekroczenie o ponad 10% to błąd);
  - czy napisy da się przeczytać: beat trwa co najmniej 1 s + słowa / 3 na s;
  - czy narracja mieści się w beacie przy 115 słowach na minutę (tempo lektora cyklu);
  - jedna myśl na kadr: najwyżej 20 słów napisów na beat, beat najwyżej 15 s;
  - z --do-renderu: status „zaakceptowany” (albo późniejszy) i zgodność wywołań
    self.beat("ID") w scena.py z tabelą (te same ID, ta sama kolejność).

Użycie:
  python sprawdz_scenariusz.py moduly/00-x/animacje/koszt-proby/scenariusz.md
  python sprawdz_scenariusz.py moduly/00-x/animacje/koszt-proby --do-renderu
Kod wyjścia 1 przy błędach (ostrzeżenia nie blokują).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

STATUSY = ["szkic", "do akceptacji", "zaakceptowany", "podgląd", "gotowy"]
DOMYSLNA_DLUGOSC = 45.0
SLOWA_NA_S_NAPIS = 3.0
SLOWA_NA_S_LEKTOR = 115 / 60
ID = re.compile(r"^\d\d-[a-z0-9ąćęłńóśźż-]+$")
CZAS = re.compile(r"(\d+):(\d{1,2}(?:[.,]\d+)?)\s*[–-]\s*(\d+):(\d{1,2}(?:[.,]\d+)?)")
NAPIS = re.compile(r"[„\"“]([^”\"]+)[”\"]")


def wiersze_tabeli(tekst: str, naglowek_pierwszej_kolumny: str):
    """Zwraca wiersze pierwszej tabeli, której pierwsza kolumna ma dany nagłówek."""
    linie = tekst.splitlines()
    for i, l in enumerate(linie):
        komorki = [k.strip() for k in l.strip().strip("|").split("|")]
        if l.lstrip().startswith("|") and komorki and komorki[0] == naglowek_pierwszej_kolumny:
            out = []
            for l2 in linie[i + 2:]:
                if not l2.lstrip().startswith("|"):
                    break
                out.append([k.strip() for k in l2.strip().strip("|").split("|")])
            return komorki, out
    return None, []


def sekundy(m: str, s: str) -> float:
    return int(m) * 60 + float(s.replace(",", "."))


def slowa(t: str) -> int:
    return len(re.findall(r"[\wąćęłńóśźżĄĆĘŁŃÓŚŹŻ]+", t))


def sprawdz(md: Path, do_renderu: bool, scena: Path | None):
    bledy, uwagi = [], []
    tekst = md.read_text(encoding="utf-8")
    _, meta = wiersze_tabeli(tekst, "Pole")
    meta = {w[0].lower(): w[1] for w in meta if len(w) >= 2}
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*s", meta.get("długość docelowa", ""))
    cel = float(m.group(1).replace(",", ".")) if m else DOMYSLNA_DLUGOSC
    if not m:
        uwagi.append(f"brak pola „Długość docelowa”, przyjmuję {cel:.0f} s")
    status = meta.get("status", "").strip().lower()
    if status not in STATUSY:
        bledy.append(f"status „{status}” spoza listy: {', '.join(STATUSY)}")
    elif do_renderu and STATUSY.index(status) < STATUSY.index("zaakceptowany"):
        bledy.append(f"status „{status}”: render dopiero po akceptacji trenera (status „zaakceptowany”)")

    nagl, beaty = wiersze_tabeli(tekst, "ID")
    if not beaty:
        bledy.append("brak tabeli „Beaty” (pierwsza kolumna „ID”)")
        return bledy, uwagi, [], cel, meta
    kol = {n.lower().split(" ")[0]: i for i, n in enumerate(nagl)}
    k_czas, k_napis, k_narr = kol.get("czas", 1), kol.get("tekst", 3), kol.get("narracja", 4)

    raport, poprzedni_koniec, widziane = [], 0.0, set()
    for w in beaty:
        w += [""] * (len(nagl) - len(w))
        bid = w[0]
        if not ID.match(bid):
            bledy.append(f"{bid}: ID w formacie NN-slug (np. 03-pasek)")
        if bid in widziane:
            bledy.append(f"{bid}: powtórzone ID")
        widziane.add(bid)
        c = CZAS.search(w[k_czas])
        if not c:
            bledy.append(f"{bid}: czas „{w[k_czas]}” nie w formacie m:ss–m:ss")
            continue
        od, do = sekundy(c.group(1), c.group(2)), sekundy(c.group(3), c.group(4))
        if do <= od:
            bledy.append(f"{bid}: koniec przed początkiem")
            continue
        if abs(od - poprzedni_koniec) > 0.05:
            bledy.append(f"{bid}: zaczyna się w {od:g} s, poprzedni beat kończy się w {poprzedni_koniec:g} s")
        poprzedni_koniec = do
        dl = do - od
        napisy = NAPIS.findall(w[k_napis])
        s_napis = sum(slowa(n) for n in napisy)
        s_narr = slowa(w[k_narr]) if w[k_narr] not in ("", "–", "-", "…") else 0
        min_napis = 1.0 + s_napis / SLOWA_NA_S_NAPIS
        min_narr = s_narr / SLOWA_NA_S_LEKTOR
        if dl + 1e-6 < min_napis:
            uwagi.append(f"{bid}: {s_napis} słów napisów w {dl:g} s; do przeczytania trzeba około {min_napis:.1f} s")
        if dl + 1e-6 < min_narr:
            uwagi.append(f"{bid}: narracja {s_narr} słów potrzebuje około {min_narr:.1f} s, beat ma {dl:g} s")
        if s_napis > 20:
            uwagi.append(f"{bid}: {s_napis} słów na ekranie; jedna myśl na kadr, rozważ podział albo skrót")
        if dl > 15:
            uwagi.append(f"{bid}: beat trwa {dl:g} s; dłuższy niż 15 s zwykle trzeba podzielić")
        raport.append((bid, od, do, dl, s_napis, s_narr))

    koniec = poprzedni_koniec
    if raport and raport[0][1] != 0:
        bledy.append("pierwszy beat nie zaczyna się od 0:00")
    if koniec > cel * 1.10:
        bledy.append(f"całość {koniec:g} s, długość docelowa {cel:g} s (dopuszczalne +10%); tnij beaty środkowe, nie hak i nie puentę")
    elif koniec < cel * 0.8:
        uwagi.append(f"całość {koniec:g} s, wyraźnie krócej niż docelowe {cel:g} s")

    if scena is not None and scena.exists():
        w_scenie = re.findall(r"self\.beat\(\s*[\"']([^\"']+)[\"']", scena.read_text(encoding="utf-8"))
        w_tabeli = [r[0] for r in raport]
        if w_scenie != w_tabeli:
            komunikat = f"beaty w {scena.name} {w_scenie or '(brak self.beat)'} różnią się od tabeli {w_tabeli}"
            (bledy if do_renderu else uwagi).append(komunikat)
    elif do_renderu:
        bledy.append(f"brak pliku sceny {scena}")
    return bledy, uwagi, raport, cel, meta


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sciezka", type=Path, help="scenariusz.md albo katalog animacji")
    ap.add_argument("--do-renderu", action="store_true", help="bramka przed renderem: status i zgodność ze sceną")
    ap.add_argument("--scena", type=Path, help="plik sceny (domyślnie scena.py obok scenariusza)")
    a = ap.parse_args()
    md = a.sciezka / "scenariusz.md" if a.sciezka.is_dir() else a.sciezka
    if not md.exists():
        sys.exit(f"Nie ma pliku {md}")
    scena = a.scena or md.parent / "scena.py"
    bledy, uwagi, raport, cel, meta = sprawdz(md, a.do_renderu, scena)

    print(f"{md}  |  status: {meta.get('status', '?')}  |  cel: {cel:g} s")
    print(f"{'beat':28s} {'od':>6s} {'do':>6s} {'czas':>6s} {'napisy':>7s} {'narr.':>6s}")
    for bid, od, do, dl, sn, sr in raport:
        print(f"{bid:28s} {od:6.1f} {do:6.1f} {dl:6.1f} {sn:7d} {sr:6d}")
    if raport:
        print(f"{'razem':28s} {'':6s} {raport[-1][2]:6.1f}")
    for u in uwagi:
        print("UWAGA:", u)
    for b in bledy:
        print("BŁĄD:", b)
    print(f"Błędów: {len(bledy)}, uwag: {len(uwagi)}")
    sys.exit(1 if bledy else 0)


if __name__ == "__main__":
    main()
