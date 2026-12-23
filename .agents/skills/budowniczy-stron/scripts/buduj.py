#!/usr/bin/env python3
"""Buduje jedną samodzielną stronę HTML z pliku strona.md i wybranego układu.

Użycie:
  python buduj.py materialy/007-x/strona.md -o materialy/007-x/artefakt/index.html
  python buduj.py strona.md -o index.html --uklad akta     inny układ niż w nagłówku
  python buduj.py --uklady                                 lista układów

Składnia strona.md: references/skladnia.md. Kod wyjścia 1, gdy strona ma błąd
(nieznany blok, przypis bez źródła, źródło bez przypisu, link do pliku .md).
Wymaga: pip install markdown
"""
import argparse
import html
import re
import sys
import unicodedata
from pathlib import Path

try:
    import markdown
except ImportError:
    sys.exit("BŁĄD: brak pakietu markdown. Uruchom: pip install markdown")

ASSETS = Path(__file__).resolve().parents[1] / "assets"
UKLADY = {p.stem for p in (ASSETS / "uklady").glob("*.css")}
# bloki, których części rozdziela linia „+++”
DZIELONE = {"kolumny": "kolumna", "karty": "karta", "os": "punkt", "spor": "glos"}
PROSTE = {"panel", "rdzen", "rozwin", "prosba", "krok", "dopisek", "odpowiedz"}
SKRYPT = """<script>
for (const b of document.querySelectorAll('button[data-kopiuj]')) b.addEventListener('click', async () => {
  const cel = document.getElementById(b.dataset.kopiuj), dawny = b.textContent;
  try { await navigator.clipboard.writeText(cel.innerText.trim()); b.textContent = 'Skopiowano'; }
  catch { getSelection().selectAllChildren(cel); b.textContent = 'Zaznaczono'; }
  setTimeout(() => b.textContent = dawny, 2000);
});
</script>"""


class Blad(Exception):
    pass


def slug(tekst, uzyte):
    czysty = unicodedata.normalize("NFKD", html.unescape(re.sub("<[^>]+>", "", tekst)).lower().replace("ł", "l"))
    s = re.sub(r"[^a-z0-9]+", "-", czysty.encode("ascii", "ignore").decode()).strip("-") or "czesc"
    wynik, n = s, 2
    while wynik in uzyte:
        wynik, n = f"{s}-{n}", n + 1
    uzyte.add(wynik)
    return wynik


def wczytaj(plik):
    tekst = plik.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", tekst, re.S)
    if not m:
        raise Blad("brak nagłówka --- na początku pliku")
    pola = dict((k.strip(), v.strip().strip('"')) for k, _, v in
                (linia.partition(":") for linia in m[1].splitlines() if ":" in linia))
    return pola, tekst[m.end():]


def drzewo(tekst):
    """Zamienia tekst na listę: str albo (nazwa, argument, dzieci). „+++” zostaje znacznikiem."""
    korzen, stos, kod = [], [], False
    biezacy, bufor = korzen, []

    def zrzuc():
        if "".join(bufor).strip():
            biezacy.append("\n".join(bufor))
        bufor.clear()

    for nr, linia in enumerate(tekst.splitlines(), 1):
        if linia.startswith("```"):
            kod = not kod
        if not kod and (m := re.match(r"^:::\s*([a-z]+)\s*(.*)$", linia)):
            if m[1] not in PROSTE | set(DZIELONE):
                raise Blad(f"nieznany blok „{m[1]}” (linia {nr} treści)")
            zrzuc()
            nowy = (m[1], m[2].strip(), [])
            biezacy.append(nowy)
            stos.append(biezacy)
            biezacy = nowy[2]
        elif not kod and linia.strip() == ":::":
            zrzuc()
            if not stos:
                raise Blad(f"zamknięcie bez otwarcia (linia {nr} treści)")
            biezacy = stos.pop()
        elif not kod and linia.strip() == "+++":
            zrzuc()
            biezacy.append("+++")
        else:
            bufor.append(linia)
    zrzuc()
    if stos:
        raise Blad(f"niezamknięty blok „{stos[-1][-1][0]}”")
    return korzen


class Budowa:
    def __init__(self):
        self.id, self.nawigacja, self.przypisy, self.kroki, self.kopie = set(), [], {}, 0, 0

    def md(self, tekst):
        # kod wyjmujemy przed zamianą przypisów, żeby lista[1] w kodzie nie stała się przypisem
        x = markdown.markdown(tekst, extensions=["tables", "sane_lists", "fenced_code"], output_format="html")
        czesci = re.split(r"(<pre>.*?</pre>|<code>.*?</code>)", x, flags=re.S)
        x = "".join(c if i % 2 else re.sub(r" ?\[(\d+)\](?!\()", self.przypis, c) for i, c in enumerate(czesci))
        x = re.sub(r"<h([23])>(.*?)</h\1>", self.naglowek, x, flags=re.S)
        x = re.sub(r"<table>.*?</table>", self.tabela, x, flags=re.S)
        return re.sub(r"<pre>.*?</pre>", lambda m: f'<div class="kod">{m[0]}</div>', x, flags=re.S)

    def przypis(self, m):
        n = int(m[1])
        self.przypisy[n] = self.przypisy.get(n, 0) + 1
        # U+2060 trzyma przypis przy poprzednim słowie
        return f'\u2060<sup><a id="r{n}-{self.przypisy[n]}" href="#z{n}" aria-label="Źródło {n}">[{n}]</a></sup>'

    def naglowek(self, m):
        i = slug(m[2], self.id)
        if m[1] == "2":
            self.nawigacja.append((i, re.sub("<[^>]+>", "", m[2])))
        return f'<h{m[1]} id="{i}">{m[2]}</h{m[1]}>'

    @staticmethod
    def tabela(m):
        """Szersze tabele dostają podpisy komórek, z których telefon składa karty."""
        nazwy = [html.escape(html.unescape(re.sub("<[^>]+>", "", c)), quote=True)
                 for c in re.findall(r"<th[^>]*>(.*?)</th>", m[0], re.S)]
        if len(nazwy) < 3:
            return m[0]

        def wiersz(w):
            k = iter(nazwy)
            return re.sub(r"<td", lambda _: f'<td data-l="{next(k)}"', w[0])
        return re.sub(r"<tr>\s*<td.*?</tr>", wiersz, m[0], flags=re.S).replace("<table>", '<table class="szeroka">')

    def bloki(self, wezly):
        return "\n".join(self.md(w) if isinstance(w, str) else self.blok(*w) for w in wezly)

    def blok(self, nazwa, arg, dzieci):
        tytul = self.md(arg)[3:-4] if arg else ""
        if nazwa in DZIELONE:
            czesci, grupa = [], []
            for w in [*dzieci, "+++"]:
                if w == "+++":
                    if grupa:
                        czesci.append(self.bloki(grupa))
                    grupa = []
                else:
                    grupa.append(w)
            if nazwa == "spor" and len(czesci) != 2:
                raise Blad(f"blok „spor” ma {len(czesci)} części, a potrzebuje dwóch")
            srodek = "\n".join(f'<div class="{DZIELONE[nazwa]}">\n{c}\n</div>' for c in czesci)
            naglowek = f'<p class="etykieta">{tytul}</p>\n' if tytul else ""
            return f'<div class="{nazwa}" style="--n:{len(czesci)}">\n{naglowek}{srodek}\n</div>'
        if "+++" in dzieci:
            raise Blad(f"„+++” nie działa w bloku „{nazwa}”")
        if nazwa == "krok":
            self.kroki += 1
            i = slug(arg, self.id)
            self.nawigacja.append((i, re.sub("<[^>]+>", "", tytul)))
            return (f'<section class="krok"><h2 id="{i}"><span class="nr">{self.kroki}</span> {tytul}</h2>\n'
                    f"{self.bloki(dzieci)}\n</section>")
        srodek = self.bloki(dzieci)
        if nazwa in ("rozwin", "odpowiedz"):
            return f'<details class="{nazwa}"><summary>{tytul or "Pokaż odpowiedź"}</summary>\n<div>{srodek}</div></details>'
        if nazwa == "prosba":
            self.kopie += 1
            return (f'<div class="prosba"><div class="pasek"><b>{tytul or "Skopiuj do czatu"}</b>'
                    f'<button type="button" data-kopiuj="k{self.kopie}">Kopiuj</button></div>\n'
                    f'<div id="k{self.kopie}">{srodek}</div></div>')
        znacznik = {"rdzen": "section", "dopisek": "aside"}.get(nazwa, "div")
        naglowek = ""
        if tytul:
            if nazwa == "rdzen":
                i = slug(arg, self.id)
                self.nawigacja.append((i, re.sub("<[^>]+>", "", tytul)))
                naglowek = f'<h2 id="{i}">{tytul}</h2>\n'
            else:
                naglowek = f'<p class="etykieta">{tytul}</p>\n'
        return f'<{znacznik} class="{nazwa}">\n{naglowek}{srodek}\n</{znacznik}>'


def zrodla(b, tekst):
    pozycje = re.findall(r"(?m)^\d+\. (.+)$", tekst)
    brak = sorted(set(b.przypisy) - set(range(1, len(pozycje) + 1)))
    if brak:
        raise Blad(f"przypisy bez źródła: {brak}")
    zbedne = [n for n in range(1, len(pozycje) + 1) if n not in b.przypisy]
    if zbedne:
        raise Blad(f"źródła bez przypisu w tekście: {zbedne}")
    b.nawigacja.append(("zrodla", "Źródła"))
    wiersze = []
    for n, t in enumerate(pozycje, 1):
        tresc = markdown.markdown(t, output_format="html")[3:-4]
        powrot = " ".join(f'<a class="powrot" href="#r{n}-{k}" aria-label="Wróć do tekstu, miejsce {k}">↩</a>'
                          for k in range(1, b.przypisy[n] + 1))
        wiersze.append(f'<li id="z{n}">{tresc} {powrot}</li>')
    return '<h2 id="zrodla">Źródła</h2>\n<ol class="zrodla">\n' + "\n".join(wiersze) + "\n</ol>"


def zbuduj(plik, uklad=None):
    pola, tresc = wczytaj(plik)
    uklad = uklad or pola.get("uklad", "")
    if uklad not in UKLADY:
        raise Blad(f"nieznany układ „{uklad}”. Do wyboru: {', '.join(sorted(UKLADY))}")
    if not pola.get("tytul"):
        raise Blad("brak pola „tytul” w nagłówku")
    glowna, _, zrodlowa = tresc.partition("\n## Źródła\n")
    b = Budowa()
    cialo = b.bloki(drzewo(glowna))
    if zrodlowa.strip() or b.przypisy:
        cialo += "\n" + zrodla(b, zrodlowa)
    if m := re.search(r'href="(?!https?:)([^"#]+\.md)', cialo):
        raise Blad(f"link do pliku .md, którego czytelnik nie otworzy: {m[1]}")
    e = html.escape
    wstep = f'<p class="wstep">{b.md(pola["podtytul"])[3:-4]}</p>\n' if pola.get("podtytul") else ""
    nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in b.nawigacja)
    nav = f'<nav aria-label="Na tej stronie"><b>Na tej stronie</b>{nav}</nav>' if len(b.nawigacja) > 2 else ""
    css = "\n".join((ASSETS / f).read_text(encoding="utf-8").strip() for f in ("baza.css", f"uklady/{uklad}.css"))
    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(pola["tytul"])}</title>
<style>
{css}
</style>
</head>
<body class="uklad-{uklad}">
<div class="strona">
<main>
<header class="glowa"><h1>{e(pola["tytul"])}</h1>
{wstep}</header>
{cialo}
</main>
{nav}
</div>
{SKRYPT if b.kopie else ""}
</body>
</html>
"""


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("plik", nargs="?", type=Path)
    p.add_argument("-o", "--wynik", type=Path)
    p.add_argument("--uklad")
    p.add_argument("--uklady", action="store_true")
    a = p.parse_args()
    if a.uklady:
        print("\n".join(sorted(UKLADY)))
        return 0
    if not a.plik or not a.wynik:
        p.error("podaj plik strona.md i -o wynik.html")
    try:
        strona = zbuduj(a.plik, a.uklad)
    except (Blad, OSError) as e:
        print(f"BŁĄD: {a.plik}: {e}", file=sys.stderr)
        return 1
    a.wynik.parent.mkdir(parents=True, exist_ok=True)
    a.wynik.write_text(strona, encoding="utf-8")
    print(f"Zapisano {a.wynik}, {len(strona) // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
