"""AI 101: „Kawałki, nie litery” (około 90 s). Tokeny i dlaczego liczenie
zawodzi, a streszczenie działa. Render: manim -r 1920,1080 --fps 30 scena.py KawalkiNieLitery
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class KawalkiNieLitery(ScenaCyklu):
    def kawalki(self, czesci, y=0.5, rozmiar=56):
        g = VGroup()
        for c in czesci:
            t = tekst(c, rozmiar, BIEL)
            r = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.4,
                                 fill_color=GRANAT_2, fill_opacity=1, stroke_color=NIEBIESKI, stroke_width=2)
            g.add(VGroup(r, t.move_to(r)))
        g.arrange(RIGHT, buff=0.12).move_to([0, y, 0])
        return g

    def construct(self):
        self.start()
        z = self.hak("Ile liter ma to słowo?", "Ty widzisz litery. Model nie.")
        self.play(FadeOut(z), run_time=0.5)

        slowo = tekst("Niewykonalne", 72, BIEL).move_to([0, 0.5, 0])
        self.play(Write(slowo), run_time=1.2)
        self.wait(3.0)
        k = self.kawalki(["Nie", "wyk", "onal", "ne"])
        self.play(ReplacementTransform(slowo, k), run_time=1.5)
        opis = tekst("model widzi cztery kawałki, nie dwanaście liter", 32, NIEBIESKI_JASNY).next_to(k, DOWN, buff=0.7)
        self.play(FadeIn(opis), run_time=0.8)
        self.wait(8.0)
        inny = tekst("każdy model tnie inaczej; polski tekst zwykle na więcej kawałków", 28, STAL).next_to(opis, DOWN, buff=0.35)
        self.play(FadeIn(inny), run_time=0.8)
        self.wait(6.0)
        self.play(FadeOut(k), FadeOut(opis), FadeOut(inny), run_time=0.8)

        # akapit: streszczenie a liczenie
        akapit = VGroup(*[Rectangle(width=w, height=0.22, fill_color=STAL, fill_opacity=0.6, stroke_width=0)
                          for w in [9.5, 9.8, 9.2, 9.7, 6.0]]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        akapit.to_edge(UP, buff=0.9)
        self.play(LaggedStart(*[Create(a) for a in akapit], lag_ratio=0.15), run_time=1.5)
        self.wait(2.0)
        lewa = self.karta("Streść w 3 zdaniach", "sens i ton: model jest w tym dobry", szer=6.0, akcent=MIETA, kolor_nazwy=MIETA)
        prawa = self.karta("Ile dokładnie słów?", "liczy kawałki, zgaduje liczbę", szer=6.0, akcent=KORAL, kolor_nazwy=KORAL)
        VGroup(lewa, prawa).arrange(RIGHT, buff=0.6).next_to(akapit, DOWN, buff=0.9)
        self.play(FadeIn(lewa, shift=UP * 0.2), run_time=0.8)
        self.wait(7.0)
        self.play(FadeIn(prawa, shift=UP * 0.2), run_time=0.8)
        self.wait(4.0)

        # kawałki nakładają się na akapit
        siatka = VGroup()
        for linia in akapit:
            x = linia.get_left()[0]
            while x < linia.get_right()[0] - 0.1:
                w = float(np.random.default_rng(abs(int(x * 100)) + 7).uniform(0.35, 0.9))
                w = min(w, linia.get_right()[0] - x)
                siatka.add(Rectangle(width=w - 0.04, height=0.3, stroke_color=NIEBIESKI_JASNY, stroke_width=1.5)
                           .move_to([x + w / 2, linia.get_center()[1], 0]))
                x += w
        self.play(LaggedStart(*[Create(s) for s in siatka], lag_ratio=0.02), run_time=2.0)
        licz = self.licznik(len(siatka), "kawałków").next_to(prawa, DOWN, buff=0.4)
        slow = tekst("a słów: 58", 28, STAL).next_to(licz, DOWN, buff=0.15)
        self.play(FadeIn(licz), FadeIn(slow), run_time=0.8)
        self.wait(5.0)
        odp = tekst("odpowiedź modelu: „Akapit ma 64 słowa.”", 30, KORAL).next_to(slow, DOWN, buff=0.4).align_to(lewa, LEFT)
        self.play(FadeIn(odp), run_time=0.8)
        self.wait(12.0)

        self.puenta("Model widzi kawałki, nie litery.", "Licz w Excelu, nie w czacie.", czekaj=5.0)
