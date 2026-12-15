"""Paleta projektu i ustawienia typografii dla animacji w Manim Community.

Jedno źródło kolorów dla animacji. Te same wartości są w `styl.css` (talie HTML)
i w `docs/styl-wizualny.md` (opis i zasady użycia). Zmieniasz kolor: zmień go
we wszystkich trzech miejscach.

Użycie w scenie:

    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[N] / "szablony" / "styl"))
    from styl_manim import *
"""

from manim import Text, config

# Paleta projektu: granat jako tło, jeden niebieski akcent, chłodne szarości.
GRANAT = "#0B1F42"        # tło
GRANAT_2 = "#13294F"      # powierzchnie: karty, dymki
GRANAT_3 = "#1B3766"      # linie siatki, obrysy
NIEBIESKI = "#2870ED"     # akcent: kształty, wypełnienia, duże elementy
NIEBIESKI_JASNY = "#7FB2FF"  # akcent w tekście na granacie (kontrast 7,5:1)
STAL = "#8493AD"          # tekst drugiego planu, podpisy (5,2:1)
MGLA = "#C9D3E6"          # tekst główny łagodniejszy niż biel
BIEL = "#FFFFFF"

# Uzupełnienia projektu: wyłącznie jako znaczenie, nigdy jako dekoracja.
BURSZTYN = "#FFB547"      # cel, „ta odpowiedź, której potrzebujesz”
MIETA = "#3DD9A8"         # wygrywa, działa
KORAL = "#FF7A66"         # przegrywa, ryzyko, uwaga

# Akcent cyklu „kreda na granacie” (docs/styl-wizualny.md#akcent-cyklu-kreda-na-granacie)
KREDA = "#F3EEE2"         # kursywa-puenta, rzadko
ATRAMENT = "#081833"      # zasłony, rogi tła

FONT = "Inter"
FONT_AKCENT = "Source Serif 4"   # tylko kursywą, szablony/styl/fonts/


def ustaw_styl():
    """Tło i domyślny krój dla całej sceny."""
    config.background_color = GRANAT
    Text.set_default(font=FONT, color=MGLA)


def tekst(s, rozmiar=36, kolor=MGLA, waga="NORMAL", **kw):
    return Text(s, font=FONT, font_size=rozmiar, color=kolor, weight=waga, **kw)


def kursywa(s, rozmiar=40, kolor=KREDA, **kw):
    """Jedno słowo albo puenta szeryfową kursywą (akcent cyklu). Najwyżej jedna na kadr."""
    return Text(s, font=FONT_AKCENT, font_size=rozmiar, color=kolor, slant="ITALIC", **kw)


__all__ = [
    "GRANAT", "GRANAT_2", "GRANAT_3", "NIEBIESKI", "NIEBIESKI_JASNY", "STAL",
    "MGLA", "BIEL", "BURSZTYN", "MIETA", "KORAL", "KREDA", "ATRAMENT", "FONT", "FONT_AKCENT",
    "ustaw_styl", "tekst", "kursywa",
]
