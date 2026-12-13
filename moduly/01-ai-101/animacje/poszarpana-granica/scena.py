"""AI 101: „Poszarpana granica” (około 90 s). Zadania w zasięgu AI i tuż za
granicą; odpowiedzi brzmią tak samo pewnie. Render: manim -r 1920,1080 --fps 30 scena.py PoszarpanaGranica
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403
from manim import Polygon  # noqa: E402


class PoszarpanaGranica(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Gdzie AI się myli?", "Granica nie jest prosta.")
        self.play(FadeOut(z), run_time=0.5)

        # obszar „w zasięgu” z poszarpaną krawędzią
        pkt = [[-6.5, -3.3, 0], [-6.5, 2.8, 0], [-3.4, 2.8, 0], [-2.6, 1.6, 0], [-1.4, 2.4, 0],
               [-0.6, 0.9, 0], [0.8, 1.7, 0], [1.2, 0.1, 0], [2.6, 0.6, 0], [2.0, -1.1, 0],
               [3.4, -1.4, 0], [2.6, -3.3, 0]]
        obszar = Polygon(*pkt, stroke_color=NIEBIESKI_JASNY, stroke_width=4, fill_color=NIEBIESKI, fill_opacity=0.12)
        prosta = DashedLine([-0.4, 3.0, 0], [-0.4, -3.4, 0], color=STAL, dash_length=0.15)
        opis_prosta = tekst("tak sobie to wyobrażamy", 26, STAL).next_to(prosta, UP, buff=0.05).shift(RIGHT * 0.4)
        self.play(Create(prosta), FadeIn(opis_prosta), run_time=1.2)
        self.wait(4.0)
        self.play(ReplacementTransform(prosta, obszar), FadeOut(opis_prosta), run_time=2.0)
        w_zasiegu = tekst("w zasięgu AI", 30, NIEBIESKI_JASNY, waga="BOLD").move_to([-5.0, 2.3, 0])
        za = tekst("tuż za granicą", 30, KORAL, waga="BOLD").move_to([4.6, 2.3, 0])
        self.play(FadeIn(w_zasiegu), FadeIn(za), run_time=0.8)
        self.wait(4.0)

        zadania = [
            ("streszczenie akapitu", [-4.4, 1.3, 0], True),
            ("mail z odmową", [-5.0, -0.7, 0], True),
            ("zmiana tonu", [-3.4, -2.3, 0], True),
            ("liczba słów w akapicie", [-1.2, 0.3, 0], False),
            ("dzisiejszy kurs EUR", [3.8, 0.9, 0], False),
            ("cytat z Kodeksu pracy", [4.3, -0.6, 0], False),
            ("trzy artykuły z DOI", [4.2, -2.3, 0], False),
        ]
        kropki = VGroup()
        for nazwa, p, ok in zadania:
            d = Dot(p, radius=0.11, color=BIEL)
            t = tekst(nazwa, 26, BIEL).next_to(d, RIGHT if p[0] < 2 else LEFT, buff=0.15)
            if nazwa.startswith("liczba"):
                t.next_to(d, DOWN, buff=0.15)
            self.play(GrowFromCenter(d), FadeIn(t), run_time=0.6)
            self.wait(3.0)
            kropki.add(VGroup(d, t))
        self.wait(2.0)
        # odsłona: kolory według wyniku
        anim = []
        for (nazwa, p, ok), g in zip(zadania, kropki):
            anim.append(g[0].animate.set_color(MIETA if ok else KORAL))
        self.play(*anim, run_time=1.2)
        self.wait(4.0)
        zdradliwe = Circle(radius=0.45, color=BURSZTYN, stroke_width=4).move_to(zadania[3][1])
        opis_z = tekst("ten sam akapit, a już za granicą", 26, BURSZTYN).move_to([0, -3.7, 0])
        self.play(Create(zdradliwe), FadeIn(opis_z), run_time=1.0)
        self.wait(7.0)
        pewnie = tekst("po obu stronach odpowiedź brzmi tak samo pewnie", 30, MGLA).to_edge(UP, buff=0.3)
        self.play(FadeIn(pewnie), run_time=0.8)
        self.wait(9.0)

        self.puenta("Granica jest poszarpana.", "Ale jej kształt da się poznać.", czekaj=5.0)
