"""Animacja kick-offu: „Zostać czy odpuścić” (około 90 s).

Mapa zadań: oś pozioma, jak łatwo sprawdzić wynik; oś pionowa, ile kosztuje
błąd. Render: manim -r 1920,1080 --fps 30 scena.py ZostacCzyOdpuscic
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class ZostacCzyOdpuscic(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Czy AI jest dobre?", "Złe pytanie.")
        self.play(FadeOut(z), run_time=0.6)

        O = np.array([-4.8, -2.6, 0])
        W, H = 9.6, 5.5
        ox = Arrow(O, O + [W, 0, 0], buff=0, color=STAL, stroke_width=3, max_tip_length_to_length_ratio=0.03)
        oy = Arrow(O, O + [0, H, 0], buff=0, color=STAL, stroke_width=3, max_tip_length_to_length_ratio=0.04)
        lx = tekst("jak łatwo sprawdzić wynik", 26, STAL).next_to(ox, DOWN, buff=0.15).align_to(ox, RIGHT)
        ly = tekst("ile kosztuje błąd", 26, STAL).next_to(oy, UP, buff=0.15).align_to(oy, LEFT)
        self.play(Create(ox), Create(oy), FadeIn(lx), FadeIn(ly), run_time=1.6)
        self.wait(4.0)

        sx, sy = O[0] + W / 2, O[1] + H / 2
        strefy = [
            ([O[0], O[1]], "spróbuj, nic nie tracisz", STAL),
            ([sx, O[1]], "zostań, rzuć okiem", MIETA),
            ([sx, sy], "zostań i sprawdzaj", BURSZTYN),
            ([O[0], sy], "odpuść, decyduje człowiek", KORAL),
        ]
        prost = []
        for (x, y), opis, kol in strefy:
            r = Rectangle(width=W / 2 - 0.05, height=H / 2 - 0.05, stroke_width=0, fill_color=kol, fill_opacity=0.07)
            r.move_to([x + W / 4, y + H / 4, 0])
            t = tekst(opis, 24, kol).move_to(r).align_to(r, UP).shift(DOWN * 0.15)
            t.align_to(r, LEFT).shift(RIGHT * 0.15) if x == O[0] else t.align_to(r, RIGHT).shift(LEFT * 0.15)
            prost.append(VGroup(r, t))

        zadania = [
            ("mail do zespołu", (0.78, 0.18)),
            ("agenda spotkania", (0.70, 0.10)),
            ("skrót dokumentu", (0.60, 0.30)),
            ("pomysły na nazwę", (0.22, 0.12)),
            ("liczby do raportu", (0.80, 0.66)),
            ("trudna rozmowa", (0.15, 0.62)),
            ("decyzja o człowieku", (0.08, 0.72)),
        ]
        for i, (r_) in enumerate(prost):
            self.play(FadeIn(r_), run_time=0.7)
            self.wait(2.6)
        self.wait(2.0)

        for nazwa, (fx, fy) in zadania:
            p = O + np.array([fx * W, fy * H, 0])
            d = Dot(p, radius=0.09, color=BIEL)
            t = tekst(nazwa, 24, BIEL).next_to(d, RIGHT, buff=0.12)
            if fx > 0.7:
                t.next_to(d, LEFT, buff=0.12)
            self.play(GrowFromCenter(d), FadeIn(t), run_time=0.7)
            self.wait(3.4)

        # Riemann: najdroższy błąd, ale maszyna sprawdza wszystko
        p = O + np.array([0.93 * W, 0.82 * H, 0])
        g = self.cel(p, 0.18)
        t = tekst("dowód z maszynowym sprawdzeniem", 24, BURSZTYN).next_to(g, LEFT, buff=0.15)
        self.play(GrowFromCenter(g), FadeIn(t), run_time=0.9)
        self.play(Indicate(g, color=BURSZTYN, scale_factor=1.8), run_time=1.0)
        self.wait(6.0)

        strzalka = Arrow(O + [0.0 * W, -0.95, 0], O + [0.3 * W, -0.95, 0], buff=0,
                         color=NIEBIESKI_JASNY, stroke_width=6)
        opis = tekst("lepsze sprawdzanie: w prawo", 26, NIEBIESKI_JASNY).next_to(strzalka, RIGHT, buff=0.2)
        self.play(Create(strzalka), FadeIn(opis), run_time=1.2)
        self.wait(9.0)

        self.puenta("Nie pytaj, czy AI jest dobre.", "Pytaj, czy umiesz sprawdzić wynik.", czekaj=5.0)
