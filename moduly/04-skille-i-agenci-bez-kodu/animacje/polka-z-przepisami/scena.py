"""Skille: „Półka z przepisami” (około 85 s). Narzędzie czyta tylko opisy
skilli; pasujący skill otwiera się i dopiero wtedy liczą się kroki, forma,
zasady i przykład. Zły opis: skill nie otwiera się nigdy albo nie tam.
Render: manim -r 1920,1080 --fps 30 scena.py PolkaZPrzepisami
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class PolkaZPrzepisami(ScenaCyklu):
    def grzbiet(self, nazwa, opis, kolor=NIEBIESKI):
        n = tekst(nazwa, 19, NIEBIESKI_JASNY, waga="BOLD")
        o = tekst(opis, 20, MGLA)
        g = VGroup(n, o).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        tlo = RoundedRectangle(corner_radius=0.1, width=3.3, height=1.5, fill_color=GRANAT_2,
                               fill_opacity=1, stroke_color=kolor, stroke_width=2)
        g.move_to(tlo).align_to(tlo, LEFT).shift(RIGHT * 0.2)
        return VGroup(tlo, g)

    def construct(self):
        self.start()
        z = self.hak("Którego skilla użyć?", "Narzędzie czyta tylko opisy.", czekaj=5.5)
        self.play(FadeOut(z), run_time=0.5)

        dane = [("zadania-ze-spotkania", "notatka ze spotkania\n→ tabela zadań"),
                ("odpowiedz-klientowi", "mail od klienta\n→ szkic odpowiedzi"),
                ("raport-tygodniowy", "dane z tygodnia\n→ raport dla zespołu"),
                ("pomocnik", "pomaga w różnych\nrzeczach")]
        grzb = VGroup(*[self.grzbiet(n, o) for n, o in dane]).arrange(RIGHT, buff=0.15).move_to([0, -0.4, 0])
        polka = Line([-7, -1.25, 0], [7, -1.25, 0], color=STAL, stroke_width=6)
        tyt = tekst("na półce widać tylko nazwę i opis", 26, STAL).next_to(polka, DOWN, buff=0.35)
        self.play(Create(polka), LaggedStart(*[FadeIn(g, shift=DOWN * 0.2) for g in grzb], lag_ratio=0.2), run_time=1.8)
        self.play(FadeIn(tyt), run_time=0.6)
        self.wait(7.0)

        prosba = self.dymek("Zrób listę zadań z tej notatki ze spotkania.", 30).move_to([0, 2.6, 0])
        self.play(FadeIn(prosba, shift=DOWN * 0.15), run_time=0.8)
        self.wait(2.0)
        # skanowanie od prawej do lewej
        for g in reversed(grzb):
            r = SurroundingRectangle(g, color=BURSZTYN, buff=0.06, corner_radius=0.1)
            self.play(Create(r), run_time=0.35)
            self.play(FadeOut(r), run_time=0.25)
        traf = SurroundingRectangle(grzb[0], color=MIETA, buff=0.06, corner_radius=0.1, stroke_width=5)
        self.play(Create(traf), run_time=0.5)
        pas = tekst("pasuje", 26, MIETA, waga="BOLD").next_to(grzb[0], UP, buff=0.2)
        self.play(FadeIn(pas), run_time=0.4)
        self.wait(4.5)

        # skill się otwiera
        reszta = VGroup(grzb[1], grzb[2], grzb[3], polka, tyt, pas, prosba, traf)
        self.play(FadeOut(reszta), grzb[0].animate.scale(0.9).to_corner(UL, buff=0.6), run_time=1.0)
        czesci = [("Kroki", "1. znajdź zadania  2. przypisz osobę i termin"),
                  ("Forma wyniku", "tabela: Zadanie · Kto · Do kiedy"),
                  ("Zasady", "nie zgaduj: brak osoby → „do ustalenia”"),
                  ("Przykład", "jedna notatka i gotowa tabela")]
        karty = VGroup(*[self.karta(n, t, szer=8.4) for n, t in czesci]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        karty.move_to([2.2, -0.5, 0])
        opis_t = tekst("otwiera się dopiero teraz", 26, STAL).next_to(karty, UP, buff=0.3).align_to(karty, LEFT)
        self.play(FadeIn(opis_t), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(k, shift=RIGHT * 0.2) for k in karty], lag_ratio=0.35), run_time=2.4)
        self.wait(10.0)
        self.wyczysc(0.8)

        # zły opis
        zly = self.grzbiet("pomocnik", "pomaga w różnych\nrzeczach", kolor=KORAL).scale(1.3).move_to([-3.6, 0.3, 0])
        pyt = tekst("kiedy go użyć?", 34, KORAL, waga="BOLD").move_to([2.6, 1.1, 0])
        a = tekst("nie otworzy się nigdy", 30, MGLA).move_to([2.6, 0.1, 0])
        b = tekst("albo otworzy się nie tam", 30, MGLA).move_to([2.6, -0.6, 0])
        self.play(FadeIn(zly), run_time=0.7)
        self.wait(1.5)
        self.play(FadeIn(pyt, shift=LEFT * 0.15), run_time=0.6)
        self.wait(2.0)
        self.play(FadeIn(a), run_time=0.6)
        self.wait(1.5)
        self.play(FadeIn(b), run_time=0.6)
        self.wait(6.5)
        self.wyczysc(0.8)

        # przepis babci
        kartka = self.karta("Sernik na święta", "z kartki babci: nagłówek mówi, kiedy", szer=8.0, akcent=BURSZTYN, kolor_nazwy=BURSZTYN)
        kartka.move_to([0, 0.4, 0])
        dop = tekst("szukasz po nagłówku, nie po składnikach", 30, MGLA).next_to(kartka, DOWN, buff=0.5)
        self.play(FadeIn(kartka, shift=UP * 0.15), run_time=0.8)
        self.play(FadeIn(dop), run_time=0.6)
        self.wait(7.0)
        self.puenta("Opis mówi, kiedy.", "Reszta mówi, jak.")
