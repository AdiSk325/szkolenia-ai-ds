"""Pilot animacji kick-offu: „Przestrzeń odpowiedzi” (około 90 s).

Lewa połowa: prośba rośnie o kontekst, formę, zasady i oczekiwanie.
Prawa połowa: chmura możliwych odpowiedzi kurczy się z każdym elementem,
aż trzecia próba trafia w odpowiedź, której potrzebujesz.

Render (z katalogu tego pliku):
    manim -r 1920,1080 --fps 30 scena.py PrzestrzenOdpowiedzi
Szybki podgląd:
    manim -ql scena.py PrzestrzenOdpowiedzi
"""

import pathlib
import sys

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, UL, UR, DR, ORIGIN,
    AddTextLetterByLetter, Arrow, Circle, Create, DashedLine, Dot, FadeIn,
    FadeOut, LaggedStart, Line, Rectangle, RoundedRectangle, Scene, Star,
    Transform, VGroup, Write, AnimationGroup, Indicate, GrowFromCenter,
    ReplacementTransform, rate_functions,
)

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from styl_manim import (  # noqa: E402
    BIEL, BURSZTYN, GRANAT, GRANAT_2, GRANAT_3, MGLA, MIETA, NIEBIESKI,
    NIEBIESKI_JASNY, STAL, KORAL, tekst, ustaw_styl,
)

ustaw_styl()

LICZBA_KROPEK = 480
CEL = np.array([4.6, -1.55, 0])          # „Twoja” odpowiedź
SRODEK = np.array([2.3, 0.45, 0])        # odpowiedź przeciętna (pierwsza próba)
OBSZAR_X = (-0.2, 6.6)
OBSZAR_Y = (-3.0, 2.9)


def punkty(rng):
    xs = rng.uniform(*OBSZAR_X, LICZBA_KROPEK)
    ys = rng.uniform(*OBSZAR_Y, LICZBA_KROPEK)
    # trochę gęściej przy środku: przeciętne odpowiedzi są najczęstsze
    k = rng.random(LICZBA_KROPEK) < 0.35
    xs[k] = rng.normal(SRODEK[0], 1.0, k.sum()).clip(*OBSZAR_X)
    ys[k] = rng.normal(SRODEK[1], 0.8, k.sum()).clip(*OBSZAR_Y)
    return np.stack([xs, ys, np.zeros_like(xs)], axis=1)


class PrzestrzenOdpowiedzi(Scene):
    def construct(self):
        rng = np.random.default_rng(7)
        P = punkty(rng)
        zywe = np.ones(len(P), dtype=bool)

        podpis = tekst("schemat poglądowy", 20, STAL).to_corner(DR, buff=0.25)
        self.add(podpis)

        # --- 1. Hak: jedno zdanie ---------------------------------------
        dymek = RoundedRectangle(corner_radius=0.18, width=6.0, height=1.0,
                                 fill_color=GRANAT_2, fill_opacity=1,
                                 stroke_color=GRANAT_3, stroke_width=2)
        dymek.to_corner(UL, buff=0.55)
        prosba = tekst("Napisz maila do zespołu.", 34, BIEL)
        prosba.move_to(dymek).align_to(dymek, LEFT).shift(RIGHT * 0.3)
        # najpierw duże, na środku; potem prośba odjeżdża w róg
        prosba_duza = tekst("Napisz maila do zespołu.", 64, BIEL)
        self.play(AddTextLetterByLetter(prosba_duza, time_per_char=0.06))
        self.wait(1.5)
        pytanie = tekst("Ile jest na to dobrych odpowiedzi?", 36, NIEBIESKI_JASNY)
        pytanie.next_to(prosba_duza, DOWN, buff=0.6)
        self.play(FadeIn(pytanie, shift=UP * 0.15), run_time=0.8)
        self.wait(4.0)
        self.play(FadeOut(pytanie), FadeIn(dymek), run_time=0.6)
        self.bring_to_front(prosba_duza)
        self.play(prosba_duza.animate.scale(34 / 64).move_to(prosba), run_time=1.0)
        prosba = prosba_duza

        kropki = VGroup(*[Dot(p, radius=0.035, color=STAL, fill_opacity=0.85) for p in P])
        self.play(LaggedStart(*[GrowFromCenter(d) for d in kropki], lag_ratio=0.004),
                  run_time=3.5)
        opis = tekst("każda kropka to możliwa odpowiedź", 26, STAL)
        opis.next_to(kropki, UP, buff=0.12).align_to(kropki, RIGHT)
        self.play(FadeIn(opis), run_time=0.8)
        self.wait(3.5)

        gwiazda = Star(n=5, outer_radius=0.2, inner_radius=0.09, color=BURSZTYN,
                       fill_opacity=1, stroke_width=0).move_to(CEL)
        gw_opis = tekst("ta, której potrzebujesz", 26, BURSZTYN).next_to(gwiazda, DOWN, buff=0.18)
        self.play(GrowFromCenter(gwiazda), FadeIn(gw_opis, shift=UP * 0.1), run_time=1.0)
        self.play(Indicate(gwiazda, color=BURSZTYN, scale_factor=1.6), run_time=1.0)
        self.wait(2.5)
        self.play(FadeOut(gw_opis), run_time=0.6)

        # --- 2. Pierwsza próba: przeciętna ------------------------------
        i1 = int(np.argmin(np.linalg.norm(P - SRODEK, axis=1)))
        proba1 = self.znacznik(P[i1], "1", KORAL)
        self.play(FadeOut(opis), GrowFromCenter(proba1), run_time=0.8)
        dyst = DashedLine(P[i1], CEL, color=KORAL, stroke_width=3, dash_length=0.12)
        p1_opis = tekst("poprawna, ale nie Twoja", 28, KORAL).next_to(proba1, UP, buff=0.25)
        self.play(Create(dyst), FadeIn(p1_opis), run_time=1.2)
        self.wait(6.0)
        self.play(FadeOut(dyst), FadeOut(p1_opis), run_time=0.6)

        # --- 3. Cztery cięcia --------------------------------------------
        licznik_lbl = tekst("możliwych odpowiedzi", 24, STAL)
        liczba = tekst(str(zywe.sum()), 44, BIEL, waga="BOLD")
        licznik = VGroup(liczba, licznik_lbl).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        licznik.to_corner(UR, buff=0.45)
        self.play(FadeIn(licznik), run_time=0.6)

        elementy = [
            ("kontekst", "dla osób spoza spotkania",
             lambda p: p[0] > 1.15, Line([1.15, 3.1, 0], [1.15, -3.2, 0])),
            ("forma", "trzy punkty, najwyżej 120 słów",
             lambda p: p[1] < 0.9, Line([-1.0, 0.9, 0], [6.7, 0.9, 0])),
            ("zasady", "bez żargonu; nie zgaduj dat",
             lambda p: p[1] < -0.55 * (p[0] - 2.6) + 0.4,
             Line([1.0, 1.28, 0], [6.7, -1.855, 0])),
            ("oczekiwanie", "w piątek każdy wie, co robi",
             lambda p: np.linalg.norm(p - CEL) < 1.15, Circle(radius=1.15).move_to(CEL)),
        ]

        lista = VGroup()
        y0 = dymek.get_bottom()[1] - 0.75
        proba2 = None
        for n, (nazwa, tresc, warunek, ksztalt) in enumerate(elementy):
            chip = self.chip(nazwa, tresc)
            chip.move_to([0, y0 - n * 1.2, 0]).align_to(dymek, LEFT)
            self.play(FadeIn(chip, shift=RIGHT * 0.3), run_time=0.8)
            ksztalt.set_stroke(NIEBIESKI_JASNY, 3)
            self.play(Create(ksztalt), run_time=1.0)

            nowe = np.array([warunek(p) for p in P]) & zywe
            gasnace = [kropki[i] for i in np.where(zywe & ~nowe)[0]]
            zostaja = [kropki[i] for i in np.where(nowe)[0]]
            zywe = nowe
            nowa_liczba = tekst(str(zywe.sum()), 44, BIEL, waga="BOLD").move_to(liczba, aligned_edge=RIGHT)
            anim = [d.animate.set_opacity(0.08) for d in gasnace]
            anim += [d.animate.set_color(NIEBIESKI_JASNY) for d in zostaja]
            self.play(*anim, Transform(liczba, nowa_liczba), FadeOut(ksztalt), run_time=1.4)
            lista.add(chip)
            self.wait(5.0 if n < 3 else 3.0)

            if n == 1:
                # druga próba: bliżej, ale jeszcze nie to
                kand = np.where(zywe)[0]
                odl = np.linalg.norm(P[kand] - CEL, axis=1)
                i2 = kand[np.argsort(odl)[len(kand) // 2]]
                proba2 = self.znacznik(P[i2], "2", BURSZTYN)
                sciezka = DashedLine(P[i1], P[i2], color=STAL, stroke_width=2, dash_length=0.1)
                self.play(Create(sciezka), GrowFromCenter(proba2), run_time=1.0)
                self.wait(3.5)

        # --- 4. Trzecia próba -------------------------------------------
        kand = np.where(zywe)[0]
        odl = np.linalg.norm(P[kand] - CEL, axis=1)
        kand, odl = kand[odl > 0.35], odl[odl > 0.35]  # znacznik nie zasłania gwiazdy
        i3 = kand[np.argmin(odl)]
        proba3 = self.znacznik(P[i3], "3", MIETA)
        sciezka2 = DashedLine(proba2.get_center(), P[i3], color=STAL, stroke_width=2, dash_length=0.1)
        self.play(Create(sciezka2), GrowFromCenter(proba3), run_time=1.0)
        gw_opis.next_to(gwiazda, DOWN, buff=0.25)
        self.play(Indicate(gwiazda, color=BURSZTYN, scale_factor=1.8), FadeIn(gw_opis), run_time=1.0)
        self.wait(9.0)

        # --- 5. Puenta ---------------------------------------------------
        self.play(*[FadeOut(m) for m in self.mobjects if m is not podpis], run_time=1.2)
        linia1 = tekst("Trzecia próba to nie upór.", 56, MGLA)
        linia2 = tekst("To zawężanie.", 72, NIEBIESKI_JASNY, waga="BOLD")
        VGroup(linia1, linia2).arrange(DOWN, buff=0.5)
        self.play(Write(linia1), run_time=1.6)
        self.wait(1.2)
        self.play(FadeIn(linia2, shift=UP * 0.2), run_time=1.0)
        self.wait(5.0)
        self.play(FadeOut(linia1), FadeOut(linia2), FadeOut(podpis), run_time=1.0)

    def znacznik(self, p, nr, kolor):
        kolko = Circle(radius=0.2, color=kolor, stroke_width=4, fill_color=GRANAT, fill_opacity=1)
        cyfra = tekst(nr, 22, kolor, waga="BOLD").move_to(kolko)
        return VGroup(kolko, cyfra).move_to(p)

    def chip(self, nazwa, tresc):
        n = tekst(nazwa, 30, NIEBIESKI_JASNY, waga="BOLD")
        t = tekst(tresc, 24, MGLA)
        g = VGroup(n, t).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        tlo = RoundedRectangle(corner_radius=0.12, width=6.0, height=g.height + 0.3,
                               fill_color=GRANAT_2, fill_opacity=1, stroke_width=0)
        pasek = Rectangle(width=0.08, height=tlo.height, fill_color=NIEBIESKI,
                          fill_opacity=1, stroke_width=0).align_to(tlo, LEFT)
        g.move_to(tlo).align_to(tlo, LEFT).shift(RIGHT * 0.3)
        return VGroup(tlo, pasek, g)
