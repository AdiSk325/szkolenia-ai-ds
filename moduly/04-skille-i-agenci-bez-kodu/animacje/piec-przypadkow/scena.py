"""Skille: „Pięć przypadków” (około 85 s). Jak sprawdzić, czy skill działa:
te same pięć notatek, prompt i skill, trzy kryteria. Pokazuje, na co patrzeć
(notatka 3: „my” to nie osoba; notatka 5: brak zadań), a wynik zostawia sali.
Render: manim -r 1920,1080 --fps 30 scena.py PiecPrzypadkow
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


def ptaszek(c, kolor=MIETA, s=0.22):
    return VGroup(Line(c + [-s, 0, 0], c + [-s * 0.3, -s * 0.7, 0]),
                  Line(c + [-s * 0.3, -s * 0.7, 0], c + [s, s * 0.8, 0])).set_color(kolor).set_stroke(width=6)


def krzyzyk(c, kolor=KORAL, s=0.2):
    return VGroup(Line(c + [-s, -s, 0], c + [s, s, 0]), Line(c + [-s, s, 0], c + [s, -s, 0])).set_color(kolor).set_stroke(width=6)


class PiecPrzypadkow(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Skąd wiesz, że skill działa?", "Ugotuj z przepisu pięć razy.", czekaj=5.5)
        self.play(FadeOut(z), run_time=0.5)

        # tablica: 5 notatek × prompt / skill
        xs = [-3.2 + i * 1.75 for i in range(5)]
        yp, ysk = 0.2, -1.2
        nagl = VGroup(*[tekst(f"notatka {i+1}", 24, MGLA) .move_to([x, 1.5, 0]) for i, x in enumerate(xs)])
        brz = tekst("brzegowa", 20, BURSZTYN).next_to(nagl[4], UP, buff=0.1)
        wiersze = VGroup(tekst("prompt", 30, BIEL, waga="BOLD").move_to([-5.4, yp, 0]),
                         tekst("skill", 30, BIEL, waga="BOLD").move_to([-5.4, ysk, 0]))
        kom = VGroup(*[RoundedRectangle(corner_radius=0.08, width=1.6, height=1.0, fill_color=GRANAT_2, fill_opacity=1,
                                        stroke_color=GRANAT_3, stroke_width=2).move_to([x, y, 0]) for y in (yp, ysk) for x in xs])
        self.play(FadeIn(nagl), FadeIn(wiersze), LaggedStart(*[FadeIn(k) for k in kom], lag_ratio=0.05), run_time=1.6)
        self.play(FadeIn(brz), run_time=0.4)
        kryt = VGroup(*[tekst(s, 24, NIEBIESKI_JASNY) for s in ("kompletnie i nic więcej", "kto i do kiedy", "forma: tabela")]).arrange(RIGHT, buff=0.8).move_to([0.3, -2.7, 0])
        self.play(FadeIn(kryt, shift=UP * 0.1), run_time=0.8)
        self.wait(7.0)
        tabl = VGroup(nagl, brz, wiersze, kom, kryt)

        # przypadek 3
        self.play(tabl.animate.set_opacity(0.15), run_time=0.6)
        n3 = self.dymek("„Prześlemy IT listę stanowisk do środy.”", 30).move_to([0, 2.7, 0])
        self.play(FadeIn(n3, shift=DOWN * 0.1), run_time=0.7)
        self.wait(1.5)
        p3 = self.karta("prompt", "Kto: zespół", szer=5.4, akcent=KORAL, kolor_nazwy=KORAL).move_to([-3.2, 0.6, 0])
        s3 = self.karta("skill", "Kto: do ustalenia", szer=5.4, akcent=MIETA, kolor_nazwy=MIETA).move_to([3.2, 0.6, 0])
        self.play(FadeIn(p3, shift=UP * 0.1), run_time=0.6)
        self.wait(1.2)
        self.play(FadeIn(s3, shift=UP * 0.1), run_time=0.6)
        uw = tekst("„my” to nie osoba", 30, BURSZTYN).move_to([0, -0.9, 0])
        self.play(FadeIn(uw), run_time=0.5)
        self.wait(8.0)
        self.play(FadeOut(VGroup(n3, p3, s3, uw)), run_time=0.6)

        # przypadek 5: brzegowy
        n5 = self.dymek("„Od 1 lutego recepcja działa od 8:00 do 16:00.”", 30).move_to([0, 2.7, 0])
        self.play(FadeIn(n5, shift=DOWN * 0.1), run_time=0.7)
        self.wait(1.5)
        p5 = self.karta("prompt", "Sprawdzić godziny · wszyscy · 1.02", szer=6.0, akcent=KORAL, kolor_nazwy=KORAL).move_to([-3.4, 0.6, 0])
        s5 = self.karta("skill", "W notatce nie ma zadań.", szer=5.6, akcent=MIETA, kolor_nazwy=MIETA).move_to([3.4, 0.6, 0])
        self.play(FadeIn(p5, shift=UP * 0.1), run_time=0.6)
        self.wait(1.2)
        self.play(FadeIn(s5, shift=UP * 0.1), run_time=0.6)
        uw5 = tekst("informacja to nie zadanie", 30, BURSZTYN).move_to([0, -0.9, 0])
        self.play(FadeIn(uw5), run_time=0.5)
        self.wait(8.0)
        self.play(FadeOut(VGroup(n5, p5, s5, uw5)), run_time=0.6)

        # wracamy do tablicy: dwie komórki ilustracyjne, reszta dla sali
        self.play(tabl.animate.set_opacity(1), run_time=0.6)
        znaki = VGroup(krzyzyk(kom[2].get_center()), ptaszek(kom[7].get_center()),
                       krzyzyk(kom[4].get_center()), ptaszek(kom[9].get_center()))
        self.play(LaggedStart(*[Create(m) for m in znaki], lag_ratio=0.3), run_time=1.4)
        self.wait(1.5)
        pyt = VGroup(*[tekst("?", 40, STAL, waga="BOLD").move_to(kom[i]) for i in (0, 1, 3, 5, 6, 8)])
        self.play(LaggedStart(*[FadeIn(q) for q in pyt], lag_ratio=0.1), run_time=1.0)
        wynik = VGroup(tekst("? / 5", 34, BIEL, waga="BOLD").move_to([5.6, yp, 0]),
                       tekst("? / 5", 34, BIEL, waga="BOLD").move_to([5.6, ysk, 0]))
        self.play(FadeIn(wynik), run_time=0.6)
        sala = tekst("Wasz wynik za chwilę. Teza może przegrać.", 30, BURSZTYN).move_to([0.3, 3.0, 0])
        self.play(FadeIn(sala, shift=DOWN * 0.1), run_time=0.6)
        self.wait(9.0)
        self.puenta("Nie wierz mi na słowo.", "Policz na pięciu przypadkach.")
