#!/usr/bin/env python3
"""Audyt materiałów szkoleniowych w repo szkolenia-ai-ds.

Jeden parser struktury modułu dla wszystkich skilli projektu. Sprawdza to,
co da się sprawdzić automatycznie, i oznacza wyniki identyfikatorami kryteriów
z docs/kryteria-jakosci.md. Ocen jakościowych (czy teza jest dobra, czy slajd
ma jedną myśl) nie robi: to zadanie skilli krytyków i audytora.

Użycie (z katalogu głównego repo albo dowolnego podkatalogu):
  python audyt.py --modul 01                 raport modułu (Markdown)
  python audyt.py --wszystkie --format json  wszystkie moduły, JSON
  python audyt.py --stan                     tabela stanu cyklu (dla orkiestratora)
  python audyt.py --zrodla [--dni 30]        kolejka źródeł do weryfikacji
  python audyt.py --modul 01 --pakiet uczestnik   materiały widziane przez uczestnika
  python audyt.py --modul 01 --pakiet trener      materiały trenera (lista plików + treść)
  python audyt.py --modul 01 --pakiet narracja    szkielet, slajdy z notatkami, animacje (krytyk narracji)

Kod wyjścia: 0 brak błędów, 1 są błędy (ocena "błąd"), 2 zły argument.
Wymaga tylko Pythona 3.9+ (biblioteka standardowa).
"""
from __future__ import annotations

import argparse
import subprocess
import datetime as dt
import html
import json
import re
import sys
from dataclasses import dataclass, asdict, field
from pathlib import Path

PLACEHOLDER = re.compile(r"\[(do uzupełnienia|data|X|link[^\]]*|TODO)\]|\bTODO\b", re.I)
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
DATE_PL = re.compile(r"(\d{1,2})\.(\d{1,2})\.(\d{4})")
DATE_ISO = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
TAGS = ("badanie", "raport", "doniesienie", "dokumentacja", "własny pomiar")
REQUIRED_SECTIONS = {
    "Po tym szkoleniu uczestnik": "T1",
    "Teza do obalenia": "T2",
    "Gdzie AI nie pomaga": "T4",
    "Najsilniejszy kontrargument": "T5",
    "Kąt lidera": "T6",
    "Pojęcia ze słownika": "J1",
    "Dalej na własną rękę": "T9",
    "Pomiar": "P7",
    "Ryzyka i plan B": "P5",
    "Historia edycji": "R3",
}
EXERCISE_SECTIONS = ["Instrukcja dla uczestnika", "Kryteria sukcesu", "Przebieg dla trenera", "Pomiar", "Plan B"]
WEDKA_KATEGORIE = ("oficjalne materiały dostawców", "kursy i szkolenia", "podcasty", "wywiady i rozmowy", "debaty")
WEDKA_ID = re.compile(r"\bMO-[A-Z]\d+\b")
WEDKA_DNI = 90
TRAINER_ONLY = ("Przebieg dla trenera", "Klucz", "Pomiar", "Plan B", "Pytania otwarte")


@dataclass
class Wynik:
    kryterium: str
    ocena: str  # OK | uwaga | błąd
    gdzie: str
    opis: str


@dataclass
class Modul:
    nr: str
    katalog: Path
    wyniki: list = field(default_factory=list)

    def dodaj(self, k, ocena, gdzie, opis):
        self.wyniki.append(Wynik(k, ocena, gdzie, opis))


def repo_root() -> Path:
    p = Path.cwd().resolve()
    for c in [p, *p.parents]:
        if (c / "moduly").is_dir() and (c / "docs").is_dir():
            return c
    here = Path(__file__).resolve()
    for c in here.parents:
        if (c / "moduly").is_dir() and (c / "docs").is_dir():
            return c
    sys.exit("Nie znaleziono katalogu głównego repo (brak moduly/ i docs/).")


ROOT = repo_root()


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def sections(md: str) -> dict:
    """Mapa: nagłówek ## -> treść do następnego ##."""
    out, cur, buf = {}, None, []
    for line in md.splitlines():
        m = re.match(r"^##\s+(.*?)\s*$", line)
        if m and not line.startswith("###"):
            if cur is not None:
                out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf).strip()
    return out


def find_section(secs: dict, prefix: str):
    for k, v in secs.items():
        if k.startswith(prefix):
            return k, v
    return None, None


def header_table(md: str) -> dict:
    out = {}
    for line in md.splitlines()[:40]:
        m = re.match(r"^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|\s*$", line)
        if m and m.group(1) not in ("", "---"):
            out[m.group(1)] = m.group(2)
    return out


def parse_date(s: str):
    m = DATE_ISO.search(s)
    if m:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = DATE_PL.search(s)
    if m:
        return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    return None


def minutes(czas: str):
    """'90 min' -> [90]; '2 × 180 min' -> [180, 180]; nieznane -> []."""
    m = re.search(r"(\d+)\s*[×x]\s*(\d+)\s*min", czas)
    if m:
        return [int(m.group(2))] * int(m.group(1))
    m = re.search(r"(\d+)\s*min", czas)
    return [int(m.group(1))] if m else []


def gh_slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def anchors(md: str) -> set:
    return {gh_slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.*)$", md, re.M)}


def latest_deck(mod_dir: Path):
    best = None
    for d in (mod_dir / "slajdy").glob("v*"):
        m = re.fullmatch(r"v(\d+)", d.name)
        if m and d.is_dir() and (best is None or int(m.group(1)) > best[0]):
            best = (int(m.group(1)), d)
    return best[1] if best else None


def modules(nr: str | None):
    dirs = sorted(p for p in (ROOT / "moduly").iterdir() if p.is_dir() and re.match(r"\d\d-", p.name))
    if nr:
        dirs = [p for p in dirs if p.name.startswith(nr.zfill(2) + "-")]
        if not dirs:
            sys.exit(2)
    return dirs


def md_files(mod_dir: Path):
    """Pliki do kontroli; starsze wersje prezentacji (vK < najnowszej) traktujemy jak archiwum."""
    latest = latest_deck(mod_dir)
    for p in sorted(mod_dir.rglob("*.md")):
        if "zrodlo" in p.parts or "archiwum" in "/".join(p.parts):
            continue
        old = [x for x in p.relative_to(mod_dir).parts if re.fullmatch(r"v\d+", x)]
        if old and latest is not None and old[0] != latest.name:
            continue
        yield p


# ---------------------------------------------------------------- kontrole

def check_structure(m: Modul):
    for sub in ["README.md", "slajdy/README.md", "materialy/zrodla.md"]:
        if not (m.katalog / sub).exists():
            m.dodaj("R1", "błąd", rel(m.katalog / sub), "brak pliku wymaganego przez strukturę modułu")
    if not list((m.katalog / "cwiczenia").glob("cw-*.md")):
        m.dodaj("R1", "błąd", rel(m.katalog / "cwiczenia"), "brak ćwiczeń (cw-NN-*.md)")


def check_konspekt(m: Modul):
    p = m.katalog / "README.md"
    md = read(p)
    if not md:
        return
    secs = sections(md)
    for name, k in REQUIRED_SECTIONS.items():
        key, body = find_section(secs, name)
        if key is None:
            m.dodaj(k, "błąd", rel(p), f"brak sekcji „{name}”")
        elif len(re.sub(r"\s", "", body or "")) < 15 or PLACEHOLDER.search(body or ""):
            m.dodaj(k, "uwaga", f"{rel(p)} § {key}", "sekcja pusta albo z miejscem do uzupełnienia")
    hdr = header_table(md)
    ver = hdr.get("Fakty o narzędziach sprawdzone", "")
    d = parse_date(ver)
    if not d:
        m.dodaj("D3", "uwaga", rel(p), f"brak daty sprawdzenia faktów o narzędziach („{ver or 'brak wiersza'}”)")
    else:
        age = (dt.date.today() - d).days
        if age > 30:
            m.dodaj("D3", "uwaga", rel(p), f"fakty o narzędziach sprawdzone {age} dni temu ({d}); sprawdzić przed edycją")
    check_agenda(m, p, md, hdr)


def check_agenda(m: Modul, p: Path, md: str, hdr: dict):
    # H:MM–H:MM, opcjonalnie z sekundami (0:04:30–0:06:00); liczymy w sekundach
    rows = re.findall(r"^\|\s*(\d+):(\d\d)(?::(\d\d))?\s*[–-]\s*(\d+):(\d\d)(?::(\d\d))?\s*\|", md, re.M)
    if not rows:
        m.dodaj("P2", "uwaga", rel(p), "agenda bez czasów w formacie H:MM–H:MM")
        return
    parts, cur, prev = [], [], None
    for a, b, s1, c, d, s2 in rows:
        s = (int(a) * 60 + int(b)) * 60 + int(s1 or 0)
        e = (int(c) * 60 + int(d)) * 60 + int(s2 or 0)
        a, b = s // 60 // 60, f"{s // 60 % 60:02d}"
        if s == 0 and cur:
            parts.append(cur)
            cur = []
        if cur and s != cur[-1][1]:
            m.dodaj("P2", "błąd", rel(p), f"przerwa albo nakładanie w agendzie: {cur[-1][1]//3600}:{cur[-1][1]//60%60:02d} → {a}:{b}")
        cur.append((s, e))
    parts.append(cur)
    expected = minutes(hdr.get("Czas", ""))
    if len(expected) == len(parts):
        for i, (part, exp) in enumerate(zip(parts, expected), 1):
            if part[-1][1] != exp * 60:
                m.dodaj("P2", "błąd", rel(p), f"agenda części {i} kończy się po {part[-1][1] / 60:g} min, a czas modułu to {exp} min")


# S7: forma szkolenia na slajdzie (czas, numery, etykiety bloków, zapowiedzi).
FORMA_NA_SLAJDZIE = [
    (r"\b(ćwiczenie|moduł)\s*\d+", "numer ćwiczenia lub modułu"),
    (r"·\s*\d+\s*min|\b\d+\s*min(ut[ay]?)?\s*·", "czas bloku w nadtytule"),
    (r"\b(za|po tych|przez)\s+(\d+|pół)\s*(min|minut|godzin)", "zapowiedź czasu"),
    (r"\bpół godziny\b|\b\d+\s*minut\s*(dla|·)", "czas szkolenia"),
    (r"\b(teza do obalenia|granica tezy|reguła całego cyklu|co właśnie zobaczyliśmy|do następnego spotkania|sprawdzamy tezę)\b", "etykieta bloku"),
    (r"^teza$|^na koniec$|^pokaz\b", "etykieta bloku"),
    (r"\b\d\s+z\s+\d\b", "licznik części"),
    (r"\bdziś (nauczysz|zobaczysz|poznasz|dowiesz)", "zapowiedź"),
    (r"\bagenda\b|\bplan szkolenia\b", "agenda"),
]
MAX_SLOW_SLAJD_GLOWNY = 30


def appendix_start(deck: Path):
    """Id pierwszego slajdu sekcji appendixu z zrodlo/deck.json (opis zaczyna się od „Appendix”)."""
    p = deck / "zrodlo" / "deck.json"
    try:
        d = json.loads(read(p)) if p.exists() else {}
    except ValueError:
        return None
    for s in d.get("sections", {}).values():
        if s.get("description", "").lower().startswith("appendix"):
            return s.get("start")
    return None


def check_forma_na_slajdach(m: Modul):
    """S7 i S8 na slajdach głównych najnowszej talii HTML (tekst bez notatek)."""
    deck = latest_deck(m.katalog)
    h = next(iter(deck.glob("prezentacja-*.html")), None) if deck else None
    if not h:
        return
    app = appendix_start(deck)
    for i, sec in enumerate(re.findall(r"<section\b.*?</section>", read(h), re.S), 1):
        if app and re.match(rf'<section id="{re.escape(app)}"', sec):
            break  # appendix według deck.json: S7 i S8 dotyczą tylko slajdów głównych
        bez = re.sub(r"<aside\b.*?</aside>", "", sec, flags=re.S)
        linie = [x.strip() for x in strip_html(bez).splitlines() if x.strip()]
        if linie and linie[0].lower().startswith("appendix"):
            break
        if re.search(r'data-rola="(appendix|separator)"', sec[:300]):
            continue  # slajd appendixu: S7 i S8 dotyczą tylko slajdów głównych
        for linia in linie:
            for wzor, co in FORMA_NA_SLAJDZIE:
                if re.search(wzor, linia, re.I):
                    m.dodaj("S7", "uwaga", rel(h), f"slajd {i}: {co} na slajdzie: „{linia[:60]}”; przenieś do notatek")
                    break
        tresc = re.sub(r'<p class="(ev|source)"[^>]*>.*?</p>', "", bez, flags=re.S)
        slowa = len(strip_html(tresc).split())
        limit = 45 if 'data-rola="cwiczenie"' in sec[:200] else MAX_SLOW_SLAJD_GLOWNY
        if "<table" not in bez and slowa > limit:
            m.dodaj("S8", "uwaga", rel(h), f"slajd {i}: {slowa} słów (slajd główny do {limit}); wyjaśnienie do notatek")


def check_slides(m: Modul):
    p = m.katalog / "slajdy" / "README.md"
    md = read(p)
    if not md:
        return
    main = md.split("## Appendix")[0]
    n = len(re.findall(r"^\|\s*\d+\s*\|", main, re.M))
    czas = sum(minutes(header_table(read(m.katalog / "README.md")).get("Czas", "")))
    if n and czas and n > czas / 4 + 0.5:
        m.dodaj("S3", "uwaga", rel(p), f"{n} slajdów głównych na {czas} min (budżet około {czas // 4}, 1 na 4 min)")
    if n == 0:
        m.dodaj("S3", "uwaga", rel(p), "plan slajdów nie ma jeszcze tabeli kadrów")
    deck = latest_deck(m.katalog)
    if deck:
        htmls = list(deck.glob("prezentacja-*.html"))
        pdfs = list(deck.glob("prezentacja-*.pdf"))
        notes = list(deck.glob("notatki-prowadzacego-*.md"))
        if not (htmls and pdfs and notes):
            m.dodaj("R3", "uwaga", rel(deck), "wersja prezentacji bez kompletu: HTML, PDF i notatki prowadzącego")
        for h in htmls:
            body = read(h)
            secs = re.findall(r"<section\b.*?</section>", body, re.S)
            missing = sum(1 for s in secs if "<aside" not in s)
            if secs and missing:
                m.dodaj("S4", "uwaga", rel(h), f"{missing} z {len(secs)} slajdów bez notatek prowadzącego (<aside>)")
        check_uklady(m, deck)
    for x in (m.katalog / "slajdy").rglob("*.pptx"):
        m.dodaj("S2", "uwaga", rel(x), "plik pptx: uruchom tworca-pptx/scripts/sprawdz_pptx.py")


def check_uklady(m: Modul, deck: Path):
    """A5 na obrazie: wynik kontaktówki składacza talii (kontrola/uklady.json)."""
    p = deck / "kontrola" / "uklady.json"
    if not p.exists():
        m.dodaj("A5", "uwaga", rel(deck), "brak kontrola/uklady.json: uruchom skladacz-talii (render.js i kontaktowka.py), żeby zmierzyć układy na obrazie")
        return
    try:
        uklady = [u for u in json.loads(read(p)) if u.get("glowny")]
    except ValueError:
        m.dodaj("A5", "uwaga", rel(p), "uklady.json nie jest poprawnym JSON-em")
        return
    for a, b in zip(uklady, uklady[1:]):
        if a.get("uklad") == b.get("uklad"):
            m.dodaj("A5", "uwaga", rel(p), f"slajdy {a['nr']} i {b['nr']} ({a['id']}, {b['id']}) mają ten sam układ na obrazie")
    for i in range(len(uklady) - 3):
        okno = uklady[i:i + 4]
        if len({u.get("uklad") for u in okno}) < 3:
            m.dodaj("A5", "uwaga", rel(p), f"slajdy {okno[0]['nr']}–{okno[-1]['nr']}: mniej niż trzy różne układy na cztery")


def check_exercises(m: Modul):
    for p in sorted((m.katalog / "cwiczenia").glob("cw-*.md")):
        md = read(p)
        secs = sections(md)
        for s in EXERCISE_SECTIONS:
            key, body = find_section(secs, s)
            if key is None:
                m.dodaj("C1", "błąd", rel(p), f"brak sekcji „{s}”")
            elif PLACEHOLDER.search(body or "") or len(re.sub(r"\s", "", body or "")) < 10:
                m.dodaj("C1", "uwaga", f"{rel(p)} § {key}", "sekcja pusta albo z miejscem do uzupełnienia")
        hdr = header_table(md)
        if not hdr.get("Sprawdza cel"):
            m.dodaj("C2", "uwaga", rel(p), "w tabeli brak „Sprawdza cel”")
        if not minutes(hdr.get("Czas", "")):
            m.dodaj("C4", "uwaga", rel(p), "w tabeli brak czasu w minutach")
        if re.search(r"dan\w+ klient|dane produkcyjne", md, re.I) and "nie" not in md.lower():
            m.dodaj("C5", "uwaga", rel(p), "wzmianka o danych klientów: sprawdź, czy dane są zielone")


def source_rows(p: Path):
    for i, line in enumerate(read(p).splitlines(), 1):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0] not in ("Twierdzenie na slajdzie", "---") and not set(cells[0]) <= {"-", " "}:
            yield i, cells


def check_sources(m: Modul, days: int = 30):
    p = m.katalog / "materialy" / "zrodla.md"
    queue = []
    for i, c in source_rows(p):
        claim, src, tag, caveat, checked = c[0], c[1], c[2].lower(), c[3], c[4]
        where = f"{rel(p)}:{i}"
        if not any(t in tag for t in TAGS):
            m.dodaj("D1", "błąd", where, f"brak albo nieznane oznaczenie źródła: „{c[2]}”")
        if not caveat or caveat in ("—", "-"):
            m.dodaj("D2", "uwaga", where, f"brak zastrzeżenia „czego nie mówi” dla: {claim[:60]}")
        d = parse_date(checked)
        if not d:
            queue.append(dict(modul=m.nr, gdzie=where, twierdzenie=claim, zrodlo=src, oznaczenie=c[2], powod="nie sprawdzone"))
        elif (dt.date.today() - d).days > days:
            queue.append(dict(modul=m.nr, gdzie=where, twierdzenie=claim, zrodlo=src, oznaczenie=c[2], powod=f"sprawdzone {d}"))
    if queue:
        m.dodaj("D2", "uwaga", rel(p), f"{len(queue)} źródeł do weryfikacji (nie sprawdzone albo starsze niż {days} dni)")
    return queue


def check_links(m: Modul):
    slownik = read(ROOT / "docs" / "slownik.md")
    sl_anchors = anchors(slownik)
    for p in md_files(m.katalog):
        for ln, line in enumerate(read(p).splitlines(), 1):
            for target in LINK.findall(line):
                if re.match(r"[a-z]+:", target) or target.startswith("#"):
                    continue
                path, _, frag = target.partition("#")
                dest = (p.parent / path).resolve()
                if not dest.exists():
                    m.dodaj("R2", "błąd", f"{rel(p)}:{ln}", f"martwy link: {target}")
                elif frag and dest.name == "slownik.md" and frag.lower() not in sl_anchors:
                    m.dodaj("J1", "błąd", f"{rel(p)}:{ln}", f"brak kotwicy w słowniku: #{frag}")


def biblioteka() -> dict:
    """ID z docs/materialy-otwarte.md -> (data sprawdzenia, wiersz)."""
    p = ROOT / "docs" / "materialy-otwarte.md"
    out = {}
    for i, line in enumerate(read(p).splitlines(), 1):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and WEDKA_ID.fullmatch(cells[0] or ""):
            out[cells[0]] = (parse_date(cells[-1]), f"{rel(p)}:{i}")
    return out


def wedka_body(md: str):
    key, body = find_section(sections(md), "Dalej na własną rękę")
    return key, body


def check_wedka(m: Modul):
    """T9 i D6: sekcja „Dalej na własną rękę” w konspekcie i one-pagerze."""
    p = m.katalog / "README.md"
    md = read(p)
    if not md:
        return
    key, body = wedka_body(md)
    lib = biblioteka()
    if key is not None and body:
        low = body.lower()
        for kat in WEDKA_KATEGORIE:
            row = next((l for l in body.splitlines() if l.lower().lstrip("| ").startswith(kat)), None)
            if not row or len(re.sub(r"[|\s-]", "", row.lower().replace(kat, ""))) < 5:
                m.dodaj("T9", "uwaga", f"{rel(p)} § {key}", f"brak pozycji w kategorii „{kat}”")
        if not re.search(r"\bEN\b", body):
            m.dodaj("T9", "uwaga", f"{rel(p)} § {key}", "brak pozycji po angielsku (EN)")
        if not re.search(r"\bPL\b", body):
            m.dodaj("T9", "uwaga", f"{rel(p)} § {key}", "brak pozycji po polsku (PL) i brak zdania, że jej nie ma")
        ids = sorted(set(WEDKA_ID.findall(body)))
        if not ids:
            m.dodaj("T9", "uwaga", f"{rel(p)} § {key}", "pozycje bez ID z biblioteki docs/materialy-otwarte.md")
        for i in ids:
            if i not in lib:
                m.dodaj("T9", "błąd", f"{rel(p)} § {key}", f"{i} nie istnieje w docs/materialy-otwarte.md")
                continue
            d, where = lib[i]
            if not d:
                m.dodaj("D6", "uwaga", where, f"{i}: brak daty sprawdzenia")
            elif (dt.date.today() - d).days > WEDKA_DNI:
                m.dodaj("D6", "uwaga", where, f"{i}: sprawdzone {d}, ponad {WEDKA_DNI} dni temu")
    op = next(iter((ROOT / "one-pagery" / "szkolenia").glob(f"{m.nr}-*.md")), None)
    if op:
        okey, obody = wedka_body(read(op))
        if okey is None:
            m.dodaj("T9", "błąd", rel(op), "one-pager bez sekcji „Dalej na własną rękę”")
        elif not (re.search(r"\bPL\b", obody or "") and re.search(r"\bEN\b", obody or "")):
            m.dodaj("T9", "uwaga", f"{rel(op)} § {okey}", "one-pager: brak oznaczenia PL albo EN przy pozycjach")


# ---------------------------------------------------------------- proces i narracja (N, R3)

SZKIELET_CZESCI = ("Zdanie główne", "Story Spine", "Opowieść w trzy minuty", "Scenorys", "Stałe opowieści", "Lista cięć")


def latest_szkielet(mod_dir: Path):
    best = None
    for p in (mod_dir / "materialy").glob("szkielet-fabuly-v*.md"):
        mm = re.search(r"-v(\d+)\.md$", p.name)
        if mm and (best is None or int(mm.group(1)) > best[0]):
            best = (int(mm.group(1)), p)
    return best[1] if best else None


def check_proces(m: Modul):
    """Ślad potoku dla najnowszej talii złożonej przez skladacz-talii (ma kontrola/)."""
    deck = latest_deck(m.katalog)
    if not deck or not (deck / "kontrola").exists():
        return
    v = deck.name
    sz = m.katalog / "materialy" / f"szkielet-fabuly-{v}.md"
    if not sz.exists():
        m.dodaj("N11", "błąd", rel(deck), f"talia {v} bez szkieletu fabuły materialy/szkielet-fabuly-{v}.md (architekt-opowiesci)")
    else:
        heads = {k.lower() for k in sections(read(sz))}
        brak = [c for c in SZKIELET_CZESCI if not any(h.startswith(c.lower()) for h in heads)]
        if brak:
            m.dodaj("N11", "błąd", rel(sz), "szkielet bez części: " + ", ".join(brak))
        if "zaakceptowany" not in read(sz)[:600].lower():
            m.dodaj("N11", "uwaga", rel(sz), "szkielet nie ma statusu „zaakceptowany” (akceptacja trenera przed slajdami)")
    if not (deck / "kontrola" / "synchronizacja.md").exists():
        m.dodaj("R3", "uwaga", rel(deck), "brak kontrola/synchronizacja.md: porównaj talię z artefaktem (skladacz-talii/scripts/porownaj_z_artefaktem.py --zapisz)")
    rev = m.katalog / "przeglady"
    names = [x.name for x in rev.glob("*.md")] if rev.exists() else []
    for skill, k, tryb in (("krytyk-narracji", "N1", "talia"), ("krytyk-wizualny", "W1", "")):
        if not any(skill in n and re.search(rf"-{v}(\b|-|\.)", n) and tryb in n for n in names):
            m.dodaj(k, "błąd", rel(rev), f"brak raportu bramki {skill} dla {v} (przeglady/RRRR-MM-DD-{skill}{'-' + tryb if tryb else ''}-{v}.md)")


def stale_opowiesci(sz: Path):
    """Tabela „Stałe opowieści” ze szkieletu: [(stała, wartość, [zakazane warianty])]."""
    _, body = find_section(sections(read(sz)), "Stałe opowieści")
    out = []
    for row in re.findall(r"^\|(.+)\|\s*$", body or "", re.M):
        cells = [c.strip() for c in row.split("|")]
        if len(cells) < 3 or set(cells[0]) <= set("- ") or cells[0].lower() == "stała":
            continue
        zak = [z.strip().strip("„”\"") for z in re.split(r"[;,]", cells[2]) if z.strip()]
        out.append((cells[0], cells[1], zak))
    return out


def check_spojnosc(m: Modul):
    """N4: zakazane warianty stałych opowieści w materiałach bieżącej wersji."""
    sz = latest_szkielet(m.katalog)
    if not sz:
        return
    stale = stale_opowiesci(sz)
    if not stale:
        return
    pliki = [p for p in md_files(m.katalog) if p.parent.name not in ("przeglady", "claude-docs") and not p.name.startswith("szkielet-fabuly")]
    deck = latest_deck(m.katalog)
    if deck:
        pliki += sorted((deck / "zrodlo" / "slides").glob("*.html"))
    pliki += sorted((ROOT / "one-pagery" / "szkolenia").glob(f"{m.nr}-*.md"))
    for p in pliki:
        txt = read(p)
        # historia zmian i plany poprzednich wersji opisują przeszłość, nie to, co dostaje uczestnik
        txt = re.sub(r"^(#{2,3}) (Historia edycji|Poprzednio)[^\n]*\n.*?(?=^\1 |\Z)", "", txt, flags=re.S | re.M)
        for stala, _, zak in stale:
            for z in zak:
                if z and re.search(re.escape(z), txt, re.I):
                    m.dodaj("N4", "błąd", rel(p), f"stała „{stala}”: zakazany wariant „{z}”")


def git_time(p: Path):
    try:
        r = subprocess.run(["git", "log", "-1", "--format=%ct", "--", str(p)], cwd=ROOT, capture_output=True, text=True)
        return int(r.stdout.strip()) if r.stdout.strip() else None
    except (OSError, ValueError):
        return None


def check_eksporty(m: Modul):
    """R3: PDF materiału uczestnika nie starszy niż jego Markdown (czas ostatniego commitu)."""
    for md in (m.katalog / "materialy").glob("*.md"):
        pdf = md.with_suffix(".pdf")
        if not pdf.exists():
            continue
        tm, tp = git_time(md), git_time(pdf)
        if tm and tp and tm > tp:
            m.dodaj("R3", "uwaga", rel(pdf), f"PDF starszy niż {md.name}; wygeneruj ponownie (po_szkoleniu_pdf.py wymaga pip install markdown)")


def check_placeholders(m: Modul):
    for p in md_files(m.katalog):
        if p.parent.name in ("claude-docs", "przeglady"):
            continue  # raporty cytują placeholdery, które opisują
        for ln, line in enumerate(read(p).splitlines(), 1):
            if PLACEHOLDER.search(line):
                m.dodaj("P6", "uwaga", f"{rel(p)}:{ln}", line.strip()[:110])


def audit(mod_dir: Path, days: int):
    m = Modul(mod_dir.name[:2], mod_dir)
    check_structure(m)
    check_konspekt(m)
    check_slides(m)
    check_forma_na_slajdach(m)
    check_exercises(m)
    q = check_sources(m, days)
    check_links(m)
    check_placeholders(m)
    check_wedka(m)
    check_proces(m)
    check_spojnosc(m)
    check_eksporty(m)
    return m, q


# ---------------------------------------------------------------- pakiety dla krytyków

def strip_html(s: str) -> str:
    s = re.sub(r"<aside\b.*?</aside>", "", s, flags=re.S)
    s = re.sub(r"<(style|script)\b.*?</\1>", "", s, flags=re.S)
    s = re.sub(r"<br\s*/?>|</(p|h\d|li|tr|div)>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return "\n".join(x.strip() for x in s.splitlines() if x.strip())


def deck_text(mod_dir: Path, with_notes: bool) -> str:
    deck = latest_deck(mod_dir)
    if not deck:
        return "_(brak prezentacji w slajdy/vN/; użyj planu slajdów)_\n"
    h = next(iter(deck.glob("prezentacja-*.html")), None)
    if not h:
        return "_(brak HTML prezentacji)_\n"
    out = [f"Źródło: {rel(h)}\n"]
    for i, sec in enumerate(re.findall(r"<section\b.*?</section>", read(h), re.S), 1):
        out.append(f"\n### Slajd {i}\n\n{strip_html(sec)}")
        if with_notes:
            notes = " ".join(strip_html(a) for a in re.findall(r"<aside\b[^>]*>(.*?)</aside>", sec, re.S))
            out.append(f"\n> Notatki: {notes or '(brak)'}")
    return "\n".join(out) + "\n"


def animacje_tekst(mod_dir: Path, narracja: bool):
    """Tekst z ekranu (i narracja) animacji ze scenariuszy rezysera, bo klip jest częścią opowieści."""
    out = []
    for sc in sorted((mod_dir / "animacje").glob("*/scenariusz.md")):
        md = read(sc)
        rows = [r for r in re.findall(r"^\|(.+)\|\s*$", md, re.M)]
        head = next((r for r in rows if "Tekst na ekranie" in r), None)
        if not head:
            continue
        cols = [c.strip() for c in head.split("|")]
        it = cols.index("Tekst na ekranie")
        inn = cols.index("Narracja") if "Narracja" in cols else None
        lines = []
        for r in rows[rows.index(head) + 1:]:
            c = [x.strip() for x in r.split("|")]
            if len(c) != len(cols) or set(c[0]) <= set("-: "):
                continue
            t = c[it]
            if narracja and inn is not None and c[inn] not in ("", "–", "-"):
                t += f" (narracja: {c[inn]})"
            if t and t not in ("–", "-"):
                lines.append(f"- {c[0]}: {t}")
        if lines:
            out += [f"\n## Animacja {sc.parent.name} (tekst z ekranu, {rel(sc)})\n", "\n".join(lines)]
    return out


def pakiet(mod_dir: Path, kto: str) -> str:
    nr = mod_dir.name[:2]
    out = [f"# Pakiet „{kto}”: moduł {mod_dir.name}\n",
           "Wygenerowane przez audyt.py --pakiet. Zawiera tylko to, co ta osoba naprawdę widzi.\n"]
    op = next(iter((ROOT / "one-pagery" / "szkolenia").glob(f"{nr}-*.md")), None)
    if op and kto != "narracja":
        out += [f"\n## One-pager ({rel(op)})\n", read(op)]
    if kto == "uczestnik":
        rows = re.findall(r"^\|\s*(\d+:\d\d\s*[–-]\s*\d+:\d\d)\s*\|\s*([^|]+?)\s*\|", read(mod_dir / "README.md"), re.M)
        if rows:
            out += ["\n## Agenda (tylko czas i blok)\n", "| Czas | Blok |\n| --- | --- |"]
            out += [f"| {t} | {b} |" for t, b in rows]
        out += ["\n## Slajdy (bez notatek prowadzącego)\n", deck_text(mod_dir, False)]
        for p in sorted((mod_dir / "cwiczenia").glob("cw-*.md")):
            md = read(p)
            title = md.splitlines()[0] if md else p.name
            keep = [f"\n## {title.lstrip('# ')} ({rel(p)})\n"]
            for k, v in sections(md).items():
                if not k.startswith(TRAINER_ONLY):
                    keep.append(f"\n### {k}\n\n{v}\n")
            out += keep
        for p in sorted((mod_dir / "materialy").glob("sciaga*.md")) + sorted((mod_dir / "materialy").glob("po-szkoleniu*.md")):
            md = read(p)
            if "zastąpion" in md[:400].lower():
                continue  # materiał wycofany: uczestnik go nie dostaje
            out += [f"\n## Handout ({rel(p)})\n", md]
        for pat in ("teksty-do-czatu*.md", "*cwiczeniow*.md"):
            for p in sorted((mod_dir / "materialy").glob(pat)):
                out += [f"\n## Uczestnik widzi w czacie lub dostaje ({rel(p)})\n", read(p)]
        sc = mod_dir / "video" / "scenariusz.md"
        if sc.exists():
            out += [f"\n## Film ({rel(sc)})\n", read(sc)]
        out += animacje_tekst(mod_dir, narracja=False)
    elif kto == "narracja":
        out = [f"# Pakiet „narracja”: moduł {mod_dir.name}\n",
               "Wygenerowane przez audyt.py --pakiet narracja. Nie czytaj przeglady/ ani starszych wersji.\n"]
        if op:
            out += [f"\n## Tytuł i obietnica (one-pager {rel(op)})\n", read(op)]
        sz = latest_szkielet(mod_dir)
        out += ["\n## Szkielet fabuły\n", read(sz) if sz else "_(brak szkieletu)_\n"]
        out += ["\n## Talia (slajdy z notatkami prowadzącego, w kolejności)\n", deck_text(mod_dir, True)]
        out += animacje_tekst(mod_dir, narracja=True)
        for p in sorted((mod_dir / "cwiczenia").glob("cw-*.md")):
            md = read(p)
            keep = [f"\n## Ćwiczenie ({rel(p)})\n"]
            for k, v in sections(md).items():
                if not k.startswith(TRAINER_ONLY):
                    keep.append(f"\n### {k}\n\n{v}\n")
            out += keep
    else:
        out += [f"\n## Konspekt ({rel(mod_dir / 'README.md')})\n", read(mod_dir / "README.md")]
        out += ["\n## Slajdy z notatkami prowadzącego\n", deck_text(mod_dir, True)]
        out += [f"\n## Plan slajdów\n", read(mod_dir / "slajdy" / "README.md")]
        for p in sorted((mod_dir / "cwiczenia").glob("cw-*.md")):
            out += [f"\n## Ćwiczenie ({rel(p)})\n", read(p)]
        out += [f"\n## Źródła\n", read(mod_dir / "materialy" / "zrodla.md")]
    return "\n".join(out)


# ---------------------------------------------------------------- wyjście

def report_md(mods) -> str:
    out = [f"# Audyt automatyczny ({dt.date.today()})\n",
           "Kryteria: docs/kryteria-jakosci.md. Ten raport pokrywa tylko kryteria sprawdzalne skryptem.\n"]
    for m in mods:
        b = sum(w.ocena == "błąd" for w in m.wyniki)
        u = sum(w.ocena == "uwaga" for w in m.wyniki)
        out.append(f"\n## {m.katalog.name}: {b} błędów, {u} uwag\n")
        if not m.wyniki:
            out.append("Bez uwag.\n")
            continue
        out.append("| Kryterium | Ocena | Gdzie | Opis |\n| --- | --- | --- | --- |")
        for w in sorted(m.wyniki, key=lambda w: (w.ocena != "błąd", w.kryterium)):
            out.append(f"| {w.kryterium} | {w.ocena} | `{w.gdzie}` | {w.opis.replace('|', '/')} |")
    return "\n".join(out) + "\n"


def stan(mods) -> str:
    out = ["| Moduł | Status | Prezentacja | Ćwiczenia | Źródła do weryfikacji | Miejsca do uzupełnienia | Błędy | Ostatni przegląd |",
           "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for m, q in mods:
        hdr = header_table(read(m.katalog / "README.md"))
        deck = latest_deck(m.katalog)
        ex = len(list((m.katalog / "cwiczenia").glob("cw-*.md")))
        ph = sum(w.kryterium == "P6" for w in m.wyniki)
        err = sum(w.ocena == "błąd" for w in m.wyniki)
        rev = sorted((m.katalog / "przeglady").glob("*.md")) if (m.katalog / "przeglady").exists() else []
        out.append(f"| {m.katalog.name} | {hdr.get('Status', '?')[:60]} | {deck.name if deck else 'plan'} | {ex} | {len(q)} | {ph} | {err} | {rev[-1].stem if rev else 'brak'} |")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--modul", help="numer modułu, np. 01")
    g.add_argument("--wszystkie", action="store_true")
    g.add_argument("--stan", action="store_true", help="tabela stanu wszystkich modułów")
    g.add_argument("--zrodla", action="store_true", help="kolejka źródeł do weryfikacji (wszystkie moduły albo --tylko NN)")
    ap.add_argument("--tylko", help="z --zrodla: tylko ten moduł")
    ap.add_argument("--pakiet", choices=["uczestnik", "trener", "narracja"], help="z --modul: pakiet materiałów dla krytyka")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--dni", type=int, default=30, help="po ilu dniach źródło wymaga ponownej weryfikacji")
    a = ap.parse_args()

    if a.pakiet:
        if not a.modul:
            ap.error("--pakiet wymaga --modul")
        print(pakiet(modules(a.modul)[0], a.pakiet))
        return 0
    results = [audit(d, a.dni) for d in modules(a.tylko if a.zrodla else a.modul)]
    if a.stan:
        print(stan(results))
        return 0
    if a.zrodla:
        q = [x for _, qq in results for x in qq]
        if a.format == "json":
            print(json.dumps(q, ensure_ascii=False, indent=1))
        else:
            print(f"# Kolejka weryfikacji źródeł ({len(q)})\n\n| Moduł | Gdzie | Twierdzenie | Oznaczenie | Powód |\n| --- | --- | --- | --- | --- |")
            for x in q:
                print(f"| {x['modul']} | `{x['gdzie']}` | {x['twierdzenie'][:80]} | {x['oznaczenie']} | {x['powod']} |")
        return 0
    mods = [m for m, _ in results]
    if a.format == "json":
        print(json.dumps([dict(modul=m.katalog.name, wyniki=[asdict(w) for w in m.wyniki]) for m in mods], ensure_ascii=False, indent=1))
    else:
        print(report_md(mods))
    return 1 if any(w.ocena == "błąd" for m in mods for w in m.wyniki) else 0


if __name__ == "__main__":
    sys.exit(main())
