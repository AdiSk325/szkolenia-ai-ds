"""Animacja kick-offu: „Koszt próby” (około 90 s).

Dwa tory: cukiernia (jedna próba na tydzień, poprawka za późno) i AI
(trzy próby w minutę). Render: manim -r 1920,1080 --fps 30 scena.py KosztProby
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class KosztProby(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Ile kosztuje poprawka?", "U cukiernika i przy AI.")
        self.play(FadeOut(z), run_time=0.6)

        # tor 1: cukiernia
        y1, y2 = 1.6, -1.9
        et1 = tekst("cukiernia", 30, NIEBIESKI_JASNY, waga="BOLD").move_to([-5.6, y1 + 0.9, 0]).align_to([-6.6, 0, 0], LEFT)
        os1 = Line([-6.2, y1, 0], [6.2, y1, 0], color=GRANAT_3, stroke_width=4)
        dni = ["pon", "wt", "śr", "czw", "pt", "sob"]
        xs = np.linspace(-5.6, 5.6, 6)
        kreski = VGroup(*[VGroup(Line([x, y1 - 0.12, 0], [x, y1 + 0.12, 0], color=STAL),
                                 tekst(d, 22, STAL).move_to([x, y1 - 0.45, 0])) for x, d in zip(xs, dni)])
        self.play(FadeIn(et1), Create(os1), FadeIn(kreski), run_time=1.5)
        zam = self.dymek("Poproszę tort.", 26).scale(0.9).next_to([xs[0], y1, 0], UP, buff=0.3)
        self.play(FadeIn(zam, shift=DOWN * 0.1), run_time=0.8)
        self.wait(4.0)
        kropka = Dot([xs[0], y1, 0], radius=0.12, color=BURSZTYN)
        self.add(kropka)
        self.play(kropka.animate.move_to([xs[-1], y1, 0]), run_time=7.0, rate_func=rate_functions.linear)
        tort = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.1, height=0.45, fill_color=STAL, fill_opacity=1, stroke_width=0),
            RoundedRectangle(corner_radius=0.06, width=0.65, height=0.35, fill_color=STAL, fill_opacity=1, stroke_width=0),
        ).arrange(UP, buff=0).next_to([xs[-1], y1, 0], UP, buff=0.25).shift(RIGHT * 0.5)
        self.play(FadeIn(tort, shift=DOWN * 0.1), run_time=0.8)
        blad = tekst("orzechy?", 28, KORAL, waga="BOLD").next_to(tort, LEFT, buff=0.4)
        za_pozno = tekst("na poprawkę za późno", 26, KORAL).next_to([xs[-1], y1, 0], DOWN, buff=0.75).align_to([6.4, 0, 0], RIGHT)
        self.play(FadeIn(blad), FadeIn(za_pozno), run_time=0.8)
        self.wait(7.0)

        # tor 2: AI
        et2 = tekst("AI", 30, NIEBIESKI_JASNY, waga="BOLD").move_to([-6.4, y2 + 0.9, 0]).align_to([-6.6, 0, 0], LEFT)
        os2 = Line([-6.2, y2, 0], [6.2, y2, 0], color=GRANAT_3, stroke_width=4)
        sek = ["0 s", "20 s", "40 s", "60 s"]
        xs2 = np.linspace(-5.6, 5.6, 4)
        kreski2 = VGroup(*[VGroup(Line([x, y2 - 0.12, 0], [x, y2 + 0.12, 0], color=STAL),
                                  tekst(d, 22, STAL).move_to([x, y2 - 0.45, 0])) for x, d in zip(xs2, sek)])
        self.play(FadeIn(et2), Create(os2), FadeIn(kreski2), run_time=1.5)
        kolory = [KORAL, BURSZTYN, MIETA]
        opisy = ["przeciętny", "bliżej", "Zosia 6, bez orzechów"]
        wys = [0.35, 0.75, 1.25]
        for i in range(3):
            x = xs2[i + 1]
            z = self.znacznik(i + 1, kolory[i]).move_to([x, y2, 0])
            slupek = Rectangle(width=0.5, height=wys[i], fill_color=kolory[i], fill_opacity=0.85,
                               stroke_width=0).next_to(z, UP, buff=0.12)
            o = tekst(opisy[i], 24, kolory[i]).next_to(slupek, UP, buff=0.12)
            if i == 2:
                o.shift(LEFT * 0.9)
            self.play(GrowFromCenter(z), run_time=0.5)
            self.play(GrowFromCenter(slupek), FadeIn(o), run_time=0.8)
            self.wait(5.0)
        self.wait(10.0)

        porownanie = tekst("jedna próba na tydzień  ·  trzy próby na minutę", 30, MGLA)
        porownanie.to_edge(DOWN, buff=0.75)
        self.play(FadeIn(porownanie, shift=UP * 0.1), run_time=0.8)
        self.wait(8.0)

        self.puenta("Przy AI poprawka prawie nic nie kosztuje.", "Więc nie oceniaj po pierwszej.", czekaj=5.0)
