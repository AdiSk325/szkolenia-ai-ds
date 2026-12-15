"""Animacja kick-offu: „Przestrzeń odpowiedzi” (45 s, scenariusz wersja 2).

Lewa połowa: prośba „Napisz maila do zespołu.” rośnie w instrukcję; każda
dopisana linia ma etykietę kubełka, a pasek pod nią idzie od czerwieni do zieleni.
Prawa połowa: chmura możliwych odpowiedzi na siatce cyklu kurczy się z każdą linią,
aż trzecia próba trafia przy odpowiedzi, której potrzebujesz.

Podgląd i render: .agents/skills/rezyser-animacji/scripts/podglad.py <ten katalog> [--final]
"""

import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F401
from manim import Circle, DashedLine  # noqa: E402

LICZBA_KROPEK = 420
CEL = np.array([4.6, -1.55, 0])
SRODEK = np.array([2.3, 0.45, 0])
OBSZAR_X = (-0.2, 6.6)
OBSZAR_Y = (-3.0, 2.9)


def punkty(rng):
    xs = rng.uniform(*OBSZAR_X, LICZBA_KROPEK)
    ys = rng.uniform(*OBSZAR_Y, LICZBA_KROPEK)
    k = rng.random(LICZBA_KROPEK) < 0.35
    xs[k] = rng.normal(SRODEK[0], 1.0, k.sum()).clip(*OBSZAR_X)
    ys[k] = rng.normal(SRODEK[1], 0.8, k.sum()).clip(*OBSZAR_Y)
    return np.stack([xs, ys, np.zeros_like(xs)], axis=1)


class PrzestrzenOdpowiedzi(ScenaCyklu):
    def construct(self):
        rng = np.random.default_rng(7)
        P = punkty(rng)
        self.zywe = np.ones(len(P), dtype=bool)
        self.start()

        # 01-hak (0:00–0:05)
        self.beat("01-hak")
        prosba = tekst("Napisz maila do zespołu.", 60, BIEL)
        self.play(AddTextLetterByLetter(prosba, time_per_char=0.045), run_time=1.1)
        pytanie = tekst("Ile jest dobrych odpowiedzi?", 36, NIEBIESKI_JASNY).next_to(prosba, DOWN, buff=0.6)
        self.play(FadeIn(pytanie, shift=UP * 0.15), run_time=0.6)
        self.wait(3.3)

        # 02-chmura (0:05–0:13)
        self.beat("02-chmura")
        panel = PanelProsby("Napisz maila do zespołu.", szer=6.4, rozmiar=24)
        panel.to_corner(UL, buff=0.5)
        self.play(FadeOut(pytanie), FadeIn(panel.tlo), FadeIn(panel.naglowek), run_time=0.5)
        self.bring_to_front(prosba)
        self.play(prosba.animate.match_height(panel.start_txt).move_to(panel.start_txt), run_time=0.8)
        self.remove(prosba)
        self.add(panel)
        siatka_ = siatka()
        self.kropki_ = self.kropki(P)
        self.play(FadeIn(siatka_), LaggedStart(*[GrowFromCenter(d) for d in self.kropki_], lag_ratio=0.004),
                  run_time=2.0)
        gwiazda = self.cel(CEL)
        gw_opis = tekst("Twój mail", 26, BURSZTYN).next_to(gwiazda, DOWN, buff=0.18)
        self.play(GrowFromCenter(gwiazda), FadeIn(gw_opis), run_time=0.7)
        i1 = int(np.argmin(np.linalg.norm(P - SRODEK, axis=1)))
        z1 = self.znacznik(1, KORAL, r=0.2).move_to(P[i1])
        self.play(GrowFromCenter(z1), run_time=0.5)
        self.wait(3.5)

        pasek = PasekJakosci(szer=5.6).move_to([-3.9, -3.05, 0])
        p_opis = tekst("czy AI wie, czego chcesz?", 22, STAL).next_to(pasek, UP, buff=0.14, aligned_edge=LEFT)

        ciecia = [
            ("kontekst", "dla zespołu, po zmianie grafiku",
             lambda p: p[0] > 1.15, Line([1.15, 3.1, 0], [1.15, -3.2, 0]), 0.3),
            ("forma", "3 punkty, do 120 słów",
             lambda p: p[1] < 0.9, Line([-0.4, 0.9, 0], [6.7, 0.9, 0]), 0.55),
            ("zasady", "bez żargonu, nie zgaduj dat",
             lambda p: p[1] < -0.55 * (p[0] - 2.6) + 0.4, Line([1.0, 1.28, 0], [6.7, -1.855, 0]), 0.8),
            ("oczekiwanie", "każdy wie, co robi w piątek",
             lambda p: np.linalg.norm(p - CEL) < 1.15, Circle(radius=1.15).move_to(CEL), 1.0),
        ]

        # 03-kontekst-forma (0:13–0:22)
        self.beat("03-kontekst-forma")
        self.play(FadeIn(pasek), FadeIn(p_opis), run_time=0.4)
        for c in ciecia[:2]:
            self.ciecie(panel, pasek, P, *c)
            self.wait(1.1)
        kand = np.where(self.zywe)[0]
        odl = np.linalg.norm(P[kand] - CEL, axis=1)
        i2 = kand[np.argsort(odl)[len(kand) // 2]]
        z2 = self.znacznik(2, BURSZTYN, r=0.2).move_to(P[i2])
        self.play(Create(DashedLine(P[i1], P[i2], color=STAL, stroke_width=2, dash_length=0.1)),
                  GrowFromCenter(z2), run_time=0.7)
        self.wait(0.9)

        # 04-zasady-oczekiwanie (0:22–0:31)
        self.beat("04-zasady-oczekiwanie")
        for c in ciecia[2:]:
            self.ciecie(panel, pasek, P, *c)
            self.wait(2.15)

        # 05-trzecia (0:31–0:37)
        self.beat("05-trzecia")
        kand = np.where(self.zywe)[0]
        odl = np.linalg.norm(P[kand] - CEL, axis=1)
        kand, odl = kand[odl > 0.35], odl[odl > 0.35]
        i3 = kand[np.argmin(odl)]
        z3 = self.znacznik(3, MIETA, r=0.2).move_to(P[i3])
        self.play(Create(DashedLine(P[i2], P[i3], color=STAL, stroke_width=2, dash_length=0.1)),
                  GrowFromCenter(z3), run_time=0.8)
        self.play(Indicate(gwiazda, color=BURSZTYN, scale_factor=1.8), run_time=0.8)
        inst = tekst("prośba = instrukcja dla wykonawcy", 30, MIETA, waga="BOLD")
        inst.next_to(panel, DOWN, buff=0.35, aligned_edge=LEFT)
        self.play(FadeIn(inst, shift=UP * 0.1), panel.tlo.animate.set_stroke(MIETA, width=3), run_time=0.7)
        self.wait(3.7)

        # 06-puenta (0:37–0:45)
        self.beat("06-puenta")
        self.puenta("Trzecia próba to nie upór.", "To dopisywanie instrukcji.", czekaj=1.7)

    def ciecie(self, panel, pasek, P, nazwa, tresc, warunek, ksztalt, poziom):
        self.play(*panel.dodaj(nazwa, tresc), run_time=0.7)
        ksztalt.set_stroke(NIEBIESKI_JASNY, 3)
        self.play(Create(ksztalt), run_time=0.6)
        nowe = np.array([warunek(p) for p in P]) & self.zywe
        anim = [self.kropki_[i].animate.set_opacity(0.08) for i in np.where(self.zywe & ~nowe)[0]]
        anim += [self.kropki_[i].animate.set_color(NIEBIESKI_JASNY) for i in np.where(nowe)[0]]
        self.zywe = nowe
        self.play(*anim, FadeOut(ksztalt), pasek.ustaw(poziom), run_time=1.0)
