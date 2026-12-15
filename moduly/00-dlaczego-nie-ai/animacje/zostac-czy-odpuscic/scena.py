"""Animacja kick-offu: „Zostać czy odpuścić” (45 s, scenariusz wersja 2).

Mapa zadań na siatce cyklu: oś pozioma, jak łatwo sprawdzić wynik; pionowa, ile
kosztuje błąd. Położenie zadań jest poglądowe.
Podgląd i render: .agents/skills/rezyser-animacji/scripts/podglad.py <ten katalog> [--final]
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F401,F403

O = np.array([-5.0, -2.7, 0])
W, H = 10.0, 5.0


def pkt(fx, fy):
    return O + np.array([fx * W, fy * H, 0])


class ZostacCzyOdpuscic(ScenaCyklu):
    def construct(self):
        self.start()

        # 01-hak (0:00–0:04)
        self.beat("01-hak")
        z = tekst("Czy AI jest dobre?", 60, BIEL)
        self.play(AddTextLetterByLetter(z, time_per_char=0.05), run_time=0.9)
        kreska = Line(LEFT * (z.width / 2 + 0.2), RIGHT * (z.width / 2 + 0.2), color=KORAL, stroke_width=5).move_to(z.get_center())
        self.play(Create(kreska), run_time=0.6)
        self.wait(2.5)

        # 02-osie (0:04–0:12)
        self.beat("02-osie")
        self.play(FadeOut(z), FadeOut(kreska), run_time=0.5)
        ox = Arrow(O, O + [W, 0, 0], buff=0, color=STAL, stroke_width=3, max_tip_length_to_length_ratio=0.03)
        oy = Arrow(O, O + [0, H, 0], buff=0, color=STAL, stroke_width=3, max_tip_length_to_length_ratio=0.05)
        lx = tekst("łatwo sprawdzić →", 28, STAL).next_to(ox, DOWN, buff=0.2).align_to(ox, RIGHT)
        ly = tekst("↑ drogi błąd", 28, STAL).next_to(oy, UP, buff=0.2).align_to(oy, LEFT)
        self.play(FadeIn(siatka()), Create(ox), Create(oy), run_time=1.2)
        self.play(FadeIn(lx), FadeIn(ly), run_time=0.6)
        zielona = Rectangle(width=W / 2 - 0.1, height=H / 2 - 0.1, stroke_width=0, fill_color=MIETA,
                            fill_opacity=0.10).move_to(pkt(0.75, 0.25))
        czerwona = Rectangle(width=W / 2 - 0.1, height=H / 2 - 0.1, stroke_width=0, fill_color=KORAL,
                             fill_opacity=0.10).move_to(pkt(0.25, 0.75))
        tz = tekst("zostań", 30, MIETA, waga="BOLD").move_to(zielona.get_corner(UR) + np.array([-0.75, -0.4, 0]))
        tc = tekst("odpuść", 30, KORAL, waga="BOLD").move_to(czerwona.get_corner(UL) + np.array([0.75, -0.35, 0]))
        self.play(FadeIn(zielona), FadeIn(tz), run_time=0.8)
        self.play(FadeIn(czerwona), FadeIn(tc), run_time=0.8)
        self.wait(4.1)

        # 03-zadania (0:12–0:27)
        self.beat("03-zadania")
        zadania = [
            ("mail do zespołu", (0.56, 0.12), MIETA),
            ("notatka ze spotkania", (0.56, 0.27), MIETA),
            ("liczby do raportu", (0.16, 0.58), BIEL),
            ("decyzja o człowieku", (0.10, 0.79), KORAL),
        ]
        kropki = {}
        for nazwa, (fx, fy), kol in zadania:
            d = Dot(pkt(fx, fy), radius=0.1, color=kol)
            t = tekst(nazwa, 26, kol).next_to(d, RIGHT, buff=0.18)
            kropki[nazwa] = (d, t)
            self.play(GrowFromCenter(d), FadeIn(t, shift=LEFT * 0.1), run_time=0.6)
            self.wait(3.15)

        # 04-lean (0:27–0:37)
        self.beat("04-lean")
        g = self.cel(pkt(0.95, 0.9), 0.2)
        tg = tekst("dowód sprawdzony programem", 24, BURSZTYN).next_to(g, LEFT, buff=0.2)
        self.play(GrowFromCenter(g), FadeIn(tg), run_time=0.8)
        self.play(Indicate(g, color=BURSZTYN, scale_factor=1.8), run_time=0.8)
        self.wait(2.4)
        d, t = kropki["liczby do raportu"]
        cel_d = pkt(0.62, 0.58)
        strz = Arrow(d.get_center() + RIGHT * 0.15, cel_d + LEFT * 0.15, buff=0, color=NIEBIESKI_JASNY,
                     stroke_width=5, max_tip_length_to_length_ratio=0.08)
        opis = tekst("lepsze sprawdzanie → w prawo", 26, NIEBIESKI_JASNY).next_to(strz, UP, buff=0.2)
        self.play(FadeOut(t), Create(strz), FadeIn(opis), run_time=0.9)
        t2 = tekst("liczby do raportu", 26, BIEL).next_to(cel_d, RIGHT, buff=0.18)
        self.play(d.animate.move_to(cel_d).set_color(BURSZTYN), FadeIn(t2), run_time=1.0)
        self.wait(4.1)

        # 05-puenta (0:37–0:45)
        self.beat("05-puenta")
        self.puenta("Nie pytaj, czy AI jest dobre.", "Pytaj, czy umiesz sprawdzić wynik.", czekaj=1.7)
