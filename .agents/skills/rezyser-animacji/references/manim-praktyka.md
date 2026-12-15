# Manim w tym repo: praktyka, wzorce, pułapki

## Instalacja (Linux, kontener w chmurze)

```bash
sudo apt-get update && sudo apt-get install -y libpango1.0-dev libcairo2-dev pkg-config ffmpeg fonts-inter
python3 -m venv /tmp/mvenv && /tmp/mvenv/bin/pip install manim mido pyyaml
# muzyka:
sudo apt-get install -y fluidsynth musescore-general-soundfont
```

LaTeX niepotrzebny: sceny używają tylko `Text` (krój Inter). Skrypty szukają `manim` w PATH; inaczej `--manim /tmp/mvenv/bin/manim` albo zmienna `MANIM`. `muzyka_pod_klip.py` uruchamiaj Pythonem, który ma `mido` (np. `/tmp/mvenv/bin/python`).

## Ile to trwa (4 rdzenie, klip 45 s)

| Krok | Czas | Kiedy |
| --- | --- | --- |
| `sprawdz_scenariusz.py` | ułamek sekundy | po każdej zmianie scenariusza |
| `podglad.py` (480p15, sekcje, kadry) | kilka–kilkanaście sekund | po każdej zmianie sceny |
| `podglad.py --tylko ID` | kilka sekund | poprawka jednego beatu |
| `podglad.py --final` (1080p30) | 1–3 minuty | raz, po akceptacji kadrów |
| `muzyka_pod_klip.py` | kilka sekund | po renderze końcowym |

Dlatego rozmowa toczy się na scenariuszu i planszy kadrów, a render końcowy jest jeden.

## Szkielet sceny

```python
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *

class KosztProby(ScenaCyklu):
    def construct(self):
        self.start()                       # podpis „schemat poglądowy”
        self.beat("01-hak")
        self.hak("Ile kosztuje poprawka?")
        self.wait(1.0)
        self.beat("02-tydzien")
        ...
        self.beat("05-puenta")
        self.puenta("Prompt to nie zaklęcie.", "To foremka.", czekaj=2.5)
```

`self.beat(ID)` to sekcja Manima: podgląd mierzy jej czas i wycina z niej kadr kluczowy, a `ANIMACJA_TYLKO` pozwala renderować wybrane beaty.

## Klocki z `komponenty_manim.py`

| Klocek | Do czego |
| --- | --- |
| `hak(zdanie, pytanie)` | pierwsze zdanie pisane litera po literze, opcjonalnie pytanie pod nim |
| `puenta(linia1, linia2, czekaj)` | czyści kadr, dwie linie puenty; `czekaj` steruje długością beatu |
| `dymek`, `karta`, `znacznik`, `licznik`, `kropki`, `cel`, `os`, `tytul` | elementy kadru w palecie projektu |
| `PanelProsby(start)` + `.dodaj(czesc, tresc)` | prośba rośnie o linie z częściami prośby: kontekst, forma, zasady, oczekiwanie |
| `PasekJakosci()` + `.ustaw(f)` | pasek od koralu przez bursztyn do mięty |
| `wyczysc()` | wygasza wszystko oprócz podpisu |

Nowy klocek, który przyda się w więcej niż jednej animacji, dopisz do `komponenty_manim.py`, nie kopiuj między scenami.

## Rozmiary i czytelność

- W scenach: puenta 52–66, tytuł-zdanie 40–60, tekst 30–36, etykiety 24, podpis 20 (`tekst(s, rozmiar)`). Mniej niż 24 tylko dla podpisu „schemat poglądowy”.
- Napis musi stać na ekranie co najmniej 1 s + liczba słów / 3 s (to sprawdza kontrola scenariusza).
- Najwyżej jeden kolor uzupełniający na kadrze poza porównaniami; kolor nigdy nie jest jedynym nośnikiem znaczenia (U6).

## Skracanie z 90 do 45 s

1. Zostaw hak i puentę bez zmian.
2. Z budowania zostaw jeden przykład na myśl (np. dwie chmurki myśli zamiast pięciu).
3. Połącz beaty, które pokazują to samo dwa razy; animacje równoległe (`self.play(a, b)`) zamiast kolejnych.
4. Skróć `wait` po każdej zmianie do czasu przeczytania napisu, nie dłużej.

## Pułapki

- Obiekty dodane później rysują się na wierzchu: tło dodawaj pierwsze albo użyj `bring_to_front`.
- `Transform` zmienia obiekt w miejscu; `ReplacementTransform` podmienia go. Po `Transform` dalej animujesz stary obiekt.
- Tekst szerszy niż kadr: `scale_to_fit_width(13)`; kadr ma szerokość około 14,2 jednostki.
- Pierwsze uruchomienie z nowym tekstem trwa dłużej (cache tekstów Pango); kolejne są szybsze.
- Beat kończący się wygaszeniem ma pusty ostatni kadr: podgląd bierze najpełniejszy kadr z ostatnich 4 s beatu.
- Polskie znaki działają w `Text`, ale nie w `Tex`; nie używaj `Tex` i `MathTex`.
