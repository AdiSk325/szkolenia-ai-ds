"""Chapter Leader: „Schody i winda” (około 85 s). Junior, który robi zadania
z AI, szybko dojeżdża do wyniku, ale nie buduje podstaw; dowód z eksperymentu
(50% i 67%) i wniosek dla lidera.
Render: manim -r 1920,1080 --fps 30 scena.py SchodyIWinda
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class SchodyIWinda(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Dwoje juniorów. To samo zadanie.", "Jedno idzie schodami, drugie jedzie windą.", czekaj=5.0)
        self.play(FadeOut(z), run_time=0.5)

        # schody
        x0, y0, w, h = -6.2, -3.0, 1.15, 0.95
        stopnie = VGroup()
        for k in range(5):
            stopnie.add(Line([x0 + k * w, y0 + k * h, 0], [x0 + (k + 1) * w, y0 + k * h, 0], color=STAL, stroke_width=5))
            stopnie.add(Line([x0 + (k + 1) * w, y0 + k * h, 0], [x0 + (k + 1) * w, y0 + (k + 1) * h, 0], color=STAL, stroke_width=5))
        nazwy = ["czytam dane", "liczę sam", "widzę błąd", "tłumaczę wynik"]
        podpisy = VGroup(*[tekst(n, 22, MGLA).move_to([x0 + (k + 0.5) * w + 0.05, y0 + k * h + 0.25, 0]) for k, n in enumerate(nazwy)])
        # winda
        szyb = Rectangle(width=1.2, height=5.4, color=STAL, stroke_width=3).move_to([1.6, -0.35, 0])
        kabina = RoundedRectangle(corner_radius=0.08, width=1.0, height=0.9, fill_color=NIEBIESKI, fill_opacity=0.6, stroke_color=NIEBIESKI_JASNY, stroke_width=2).move_to([1.6, -2.55, 0])
        ai = tekst("AI", 26, BIEL, waga="BOLD").move_to(kabina)
        cel = self.karta("wynik oddany", szer=3.3, akcent=BURSZTYN, kolor_nazwy=BURSZTYN).move_to([4.9, 2.3, 0])
        self.play(Create(stopnie), FadeIn(szyb), FadeIn(kabina), FadeIn(ai), run_time=1.5)
        self.play(FadeIn(cel), run_time=0.6)
        self.wait(4.0)

        a = Dot([x0 + 0.3, y0 + 0.25, 0], radius=0.17, color=MIETA)
        b = Dot(kabina.get_center() + LEFT * 0.25, radius=0.17, color=BURSZTYN)
        self.play(FadeIn(a), FadeIn(b), run_time=0.5)
        winda = VGroup(kabina, ai, b)
        self.play(winda.animate.shift(UP * 4.3), run_time=1.6)
        szybko = tekst("szybciej", 26, BURSZTYN).next_to(szyb, RIGHT, buff=0.2).shift(UP * 1.8)
        self.play(FadeIn(szybko), run_time=0.4)
        for k in range(4):
            self.play(a.animate.move_to([x0 + (k + 1) * w + 0.3, y0 + (k + 1) * h + 0.25, 0]), FadeIn(podpisy[k]), run_time=1.1)
            self.wait(1.4)
        self.wait(3.5)

        # winda staje: błąd w wyniku
        blad = tekst("w wyniku jest błąd", 28, KORAL, waga="BOLD").move_to([4.9, 0.4, 0])
        self.play(FadeOut(szybko), FadeIn(blad), cel[0].animate.set_stroke(KORAL, width=3), run_time=0.7)
        kto = VGroup(tekst("kto go zauważy?", 28, BIEL)).next_to(blad, DOWN, buff=0.3)
        self.play(FadeIn(kto), run_time=0.5)
        self.wait(2.0)
        self.play(Indicate(a, color=MIETA, scale_factor=1.6), run_time=1.0)
        self.wait(6.0)
        self.wyczysc(0.8)

        # dowód
        tyt = tekst("test wiedzy zaraz po nauce nowej biblioteki", 30, BIEL).move_to([0, 2.6, 0])
        self.play(FadeIn(tyt), run_time=0.6)
        baza = -1.8
        s1 = Rectangle(width=2.0, height=4.0 * 0.67, fill_color=MIETA, fill_opacity=0.85, stroke_width=0)
        s1.move_to([-2.0, baza + s1.height / 2, 0])
        s2 = Rectangle(width=2.0, height=4.0 * 0.50, fill_color=BURSZTYN, fill_opacity=0.85, stroke_width=0)
        s2.move_to([2.0, baza + s2.height / 2, 0])
        l1 = VGroup(tekst("67%", 40, BIEL, waga="BOLD").next_to(s1, UP, buff=0.15), tekst("bez AI", 26, MGLA).next_to(s1, DOWN, buff=0.2))
        l2 = VGroup(tekst("50%", 40, BIEL, waga="BOLD").next_to(s2, UP, buff=0.15), tekst("z asystentem AI", 26, MGLA).next_to(s2, DOWN, buff=0.2))
        self.play(GrowFromEdge(s1, DOWN), FadeIn(l1), run_time=1.0)
        self.wait(1.5)
        self.play(GrowFromEdge(s2, DOWN), FadeIn(l2), run_time=1.0)
        zr = tekst("badanie dostawcy · Anthropic, 2026 · 52 programistów, losowy przydział · zysk na czasie nieistotny", 20, STAL).move_to([0, -3.05, 0])
        self.play(FadeIn(zr), run_time=0.5)
        self.wait(7.0)
        dop = tekst("pytali AI o wyjaśnienia, pisali sami: podobnie jak bez AI", 26, NIEBIESKI_JASNY).move_to([0, 1.9, 0])
        self.play(FadeIn(dop, shift=UP * 0.1), run_time=0.6)
        self.wait(7.0)
        self.puenta("Winda dowozi wynik.", "Schody budują nogi.")
