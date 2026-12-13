"""Wspólne klocki animacji cyklu (Manim Community).

Każda scena dziedziczy po `ScenaCyklu` i dostaje gotowe elementy w stylu
cyklu: dymek prośby, kartę z etykietą, znacznik próby, licznik, kropki,
puentę na pustym kadrze i podpis „schemat poglądowy”. Kolory: styl_manim.py.

Szablon sceny:

    import pathlib, sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
    from komponenty_manim import *

    class MojaScena(ScenaCyklu):
        def construct(self):
            self.start()
            ...
            self.puenta("Pierwsze zdanie.", "Drugie, mocniejsze.")
"""

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, UL, UR, DL, DR, ORIGIN,
    AddTextLetterByLetter, Arrow, Circle, Create, DashedLine, Dot, FadeIn,
    FadeOut, GrowFromCenter, Indicate, LaggedStart, Line, Rectangle,
    RoundedRectangle, Scene, Star, Transform, VGroup, Write, ReplacementTransform,
    Square, Triangle, CurvedArrow, ValueTracker, always_redraw, rate_functions,
    SurroundingRectangle, GrowFromEdge,
)

from styl_manim import (
    BIEL, BURSZTYN, GRANAT, GRANAT_2, GRANAT_3, KORAL, MGLA, MIETA, NIEBIESKI,
    NIEBIESKI_JASNY, STAL, tekst, ustaw_styl,
)

ustaw_styl()


class ScenaCyklu(Scene):
    """Scena z podpisem „schemat poglądowy” i gotowymi klockami."""

    def start(self, poglad=True):
        self.podpis = tekst("schemat poglądowy", 20, STAL).to_corner(DR, buff=0.25)
        if poglad:
            self.add(self.podpis)

    # --- klocki ----------------------------------------------------------
    def dymek(self, s, rozmiar=34, kolor_tla=GRANAT_2, kolor=BIEL, szer=None):
        t = tekst(s, rozmiar, kolor)
        w = szer or t.width + 0.7
        r = RoundedRectangle(corner_radius=0.18, width=w, height=t.height + 0.55,
                             fill_color=kolor_tla, fill_opacity=1,
                             stroke_color=GRANAT_3, stroke_width=2)
        t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.35)
        return VGroup(r, t)

    def karta(self, nazwa, tresc=None, szer=5.6, akcent=NIEBIESKI, kolor_nazwy=NIEBIESKI_JASNY):
        n = tekst(nazwa, 30, kolor_nazwy, waga="BOLD")
        g = VGroup(n)
        if tresc:
            g.add(tekst(tresc, 24, MGLA))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        tlo = RoundedRectangle(corner_radius=0.12, width=szer, height=g.height + 0.34,
                               fill_color=GRANAT_2, fill_opacity=1, stroke_width=0)
        pasek = Rectangle(width=0.08, height=tlo.height, fill_color=akcent,
                          fill_opacity=1, stroke_width=0).align_to(tlo, LEFT)
        g.move_to(tlo).align_to(tlo, LEFT).shift(RIGHT * 0.3)
        return VGroup(tlo, pasek, g)

    def znacznik(self, nr, kolor, r=0.22):
        k = Circle(radius=r, color=kolor, stroke_width=4, fill_color=GRANAT, fill_opacity=1)
        return VGroup(k, tekst(str(nr), int(r * 100), kolor, waga="BOLD").move_to(k))

    def licznik(self, wartosc, opis, rozmiar=44):
        liczba = tekst(str(wartosc), rozmiar, BIEL, waga="BOLD")
        o = tekst(opis, 24, STAL)
        return VGroup(liczba, o).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)

    def zmien_licznik(self, licznik, wartosc, rozmiar=44):
        nowa = tekst(str(wartosc), rozmiar, BIEL, waga="BOLD").move_to(licznik[0], aligned_edge=RIGHT)
        return Transform(licznik[0], nowa)

    def kropki(self, punkty, kolor=STAL, r=0.035):
        return VGroup(*[Dot(p, radius=r, color=kolor, fill_opacity=0.85) for p in punkty])

    def cel(self, p, r=0.2):
        return Star(n=5, outer_radius=r, inner_radius=r * 0.45, color=BURSZTYN,
                    fill_opacity=1, stroke_width=0).move_to(p)

    def os(self, start, koniec, opis, kolor=STAL):
        a = Arrow(start, koniec, buff=0, color=kolor, stroke_width=3,
                  max_tip_length_to_length_ratio=0.04)
        return VGroup(a, tekst(opis, 24, kolor))

    def tytul(self, s, rozmiar=40, kolor=BIEL):
        return tekst(s, rozmiar, kolor, waga="BOLD").to_corner(UL, buff=0.55)

    # --- sekwencje -------------------------------------------------------
    def hak(self, zdanie, pytanie=None, czekaj=3.5):
        """Duże zdanie na środku, opcjonalnie pytanie pod nim; zwraca zdanie."""
        z = tekst(zdanie, 60, BIEL)
        self.play(AddTextLetterByLetter(z, time_per_char=0.05))
        self.wait(1.2)
        if pytanie:
            p = tekst(pytanie, 34, NIEBIESKI_JASNY).next_to(z, DOWN, buff=0.6)
            self.play(FadeIn(p, shift=UP * 0.15), run_time=0.8)
            self.wait(czekaj)
            self.play(FadeOut(p), run_time=0.5)
        return z

    def wyczysc(self, czas=1.0):
        zostaw = getattr(self, "podpis", None)
        ob = [m for m in self.mobjects if m is not zostaw]
        if ob:
            self.play(*[FadeOut(m) for m in ob], run_time=czas)

    def puenta(self, linia1, linia2, czekaj=4.5):
        self.wyczysc()
        a = tekst(linia1, 52, MGLA)
        b = tekst(linia2, 66, NIEBIESKI_JASNY, waga="BOLD")
        VGroup(a, b).arrange(DOWN, buff=0.5)
        for m in (a, b):
            if m.width > 13:
                m.scale_to_fit_width(13)
        self.play(Write(a), run_time=1.5)
        self.wait(1.0)
        self.play(FadeIn(b, shift=UP * 0.2), run_time=1.0)
        self.wait(czekaj)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)


__all__ = [n for n in dir() if not n.startswith("_")]
