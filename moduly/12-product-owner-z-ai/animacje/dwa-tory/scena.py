"""Product Owner: „Dwa tory” (około 80 s). Zadania PO trafiają na dwa tory:
AI szkicuje, PO decyduje. Interesariusz przynosi trzy strony wymagań z AI;
PO pyta o problem, nie o tekst. Podział decyzji według Scrum Guide 2020
(odpowiedzialność PO: cel produktu, backlog i jego kolejność).
Render: manim -r 1920,1080 --fps 30 scena.py DwaTory
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class DwaTory(ScenaCyklu):
    def tor(self, y, nazwa, kol):
        pas = Rectangle(width=13.4, height=1.55, fill_color=GRANAT_2, fill_opacity=1, stroke_width=0).move_to([0, y, 0])
        linia = Line([-6.7, y - 0.78, 0], [6.7, y - 0.78, 0], color=kol, stroke_width=3)
        n = tekst(nazwa, 26, kol, waga="BOLD").move_to([-5.4, y + 0.45, 0])
        return VGroup(pas, linia, n)

    def klocek(self, s, kol):
        t = tekst(s, 22, BIEL)
        r = RoundedRectangle(corner_radius=0.1, width=t.width + 0.45, height=0.55, fill_color=GRANAT_3,
                             fill_opacity=1, stroke_color=kol, stroke_width=2)
        t.move_to(r)
        return VGroup(r, t)

    def construct(self):
        self.start()
        z = self.hak("Co oddajesz AI?", "A co zostaje Twoje?", czekaj=4.0)
        self.play(FadeOut(z), run_time=0.5)

        ai = self.tor(1.55, "AI szkicuje", NIEBIESKI_JASNY)
        po = self.tor(-0.55, "PO decyduje", BURSZTYN)
        self.play(FadeIn(ai), FadeIn(po), run_time=1.0)
        self.wait(2.5)

        zadania = [("kryteria do historyjki", "ai"), ("kolejność backlogu", "po"), ("synteza 12 notatek", "ai"),
                   ("cel produktu", "po"), ("pytania brzegowe", "ai"), ("„nie” dla interesariusza", "po"),
                   ("argumenty do rozmowy", "ai"), ("rozmowa z klientem", "po")]
        miejsca = [(-1.7, 0.33), (2.9, 0.33), (-1.7, -0.33), (2.9, -0.33)]
        licz = {"ai": 0, "po": 0}
        for s, gdzie in zadania:
            kol = NIEBIESKI_JASNY if gdzie == "ai" else BURSZTYN
            k = self.klocek(s, kol).move_to([0, -2.6, 0])
            self.play(FadeIn(k, shift=UP * 0.2), run_time=0.45)
            self.wait(1.6)
            dx, dy = miejsca[licz[gdzie]]
            x, y = dx, (1.55 if gdzie == "ai" else -0.55) + dy
            self.play(k.animate.scale(0.9).move_to([x, y, 0]), run_time=0.7)
            licz[gdzie] += 1
            self.wait(1.3)
        zrodlo = tekst("cel produktu i kolejność backlogu to odpowiedzialność PO · Scrum Guide 2020", 20, STAL).move_to([0, -1.65, 0])
        self.play(FadeIn(zrodlo), run_time=0.6)
        self.wait(7.0)

        # interesariusz z trzema stronami wymagań z AI
        self.play(FadeOut(zrodlo), run_time=0.3)
        strony = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.3, height=1.7, fill_color=GRANAT_3, fill_opacity=1,
                                           stroke_color=STAL, stroke_width=2).shift(RIGHT * 0.12 * i + DOWN * 0.1 * i) for i in range(3)])
        for s in strony:
            for j in range(5):
                s.add(Line(LEFT * 0.45, RIGHT * 0.45, color=STAL, stroke_width=2).move_to(s).shift(UP * (0.55 - j * 0.27)))
        strony.move_to([-6.1, -2.6, 0]).scale(0.75)
        opis = tekst("interesariusz: 3 strony z AI", 22, MGLA).next_to(strony, RIGHT, buff=0.3)
        self.play(FadeIn(strony, shift=RIGHT * 0.3), FadeIn(opis), run_time=0.9)
        self.wait(3.5)
        odp = self.dymek("Jaki problem chcesz rozwiązać?", 28, kolor_tla=GRANAT_3, kolor=BURSZTYN).move_to([3.3, -2.5, 0])
        self.play(FadeIn(odp, shift=LEFT * 0.2), run_time=0.8)
        self.wait(2.0)
        dop = tekst("pytasz o problem, nie o tekst", 22, BURSZTYN).next_to(odp, DOWN, buff=0.15).align_to(odp, LEFT)
        self.play(FadeIn(dop), run_time=0.5)
        self.wait(6.0)
        self.puenta("AI pisze szybciej.", "Ty decydujesz, co warto pisać.", czekaj=8.0)
