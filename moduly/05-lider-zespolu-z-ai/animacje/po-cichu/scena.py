"""Chapter Leader: „Po cichu” (około 85 s). Zespół używa AI po cichu i nosi
pytania, których nie zadaje; kartka na lodówce (kontrakt na jedną stronę)
odpowiada na nie i użycie AI staje się jawne.
Render: manim -r 1920,1080 --fps 30 scena.py PoCichu
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403
from manim import Arc  # noqa: E402


def osoba(kolor=MGLA):
    glowa = Circle(radius=0.22, color=kolor, fill_color=kolor, fill_opacity=1, stroke_width=0)
    tulow = Arc(radius=0.38, start_angle=0, angle=np.pi, color=kolor, stroke_width=6).next_to(glowa, DOWN, buff=0.08)
    return VGroup(glowa, tulow)


class PoCichu(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Wspólna kuchnia. Każdy gotuje.", "Nikt nie pyta, czy wolno.", czekaj=5.0)
        self.play(FadeOut(z), run_time=0.5)

        pozycje = [[-5.2 + i * 2.1, 0.2 if r == 0 else -2.3, 0] for r in range(2) for i in range(6)][:12]
        pozycje = [[-5.25 + (i % 6) * 2.1, -0.1 if i < 6 else -2.6, 0] for i in range(12)]
        ludzie = VGroup(*[osoba().move_to(p) for p in pozycje])
        self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.1) for o in ludzie], lag_ratio=0.05), run_time=1.5)
        self.wait(3.5)

        # ukryte użycie AI: małe ekraniki przy części osób
        ukryte = [0, 2, 3, 7, 9]
        ekrany = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.42, height=0.28, color=NIEBIESKI,
                                           fill_color=NIEBIESKI, fill_opacity=0.5, stroke_width=2)
                          .next_to(ludzie[i], RIGHT, buff=0.08).shift(DOWN * 0.15) for i in ukryte])
        self.play(LaggedStart(*[FadeIn(e) for e in ekrany], lag_ratio=0.15), run_time=1.2)
        fakt = tekst("31% użytkowników AI w pracy robi to bez wiedzy pracodawcy", 28, BIEL).move_to([0, 2.9, 0])
        zr = tekst("raport · Deloitte UK, 2026 · Wielka Brytania, ankieta", 20, STAL).next_to(fakt, DOWN, buff=0.15)
        self.play(FadeIn(fakt), FadeIn(zr), run_time=0.8)
        self.wait(8.0)
        self.play(FadeOut(fakt), FadeOut(zr), run_time=0.5)

        # pytania, których nikt nie zadaje
        pyt = ["czy mi wolno?", "to oszustwo?", "co mogę wkleić?", "kto odpowiada?", "czy ktoś liczy?"]
        dymki = VGroup()
        for i, s in zip([0, 3, 7, 9, 5], pyt):
            d = self.dymek(s, 22, kolor=STAL)
            d.next_to(ludzie[i], UP, buff=0.15)
            dymki.add(d)
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.1) for d in dymki], lag_ratio=0.25), run_time=2.0)
        cisza = tekst("pytania, których nikt nie zadaje na głos", 28, STAL).move_to([0, 2.9, 0])
        self.play(FadeIn(cisza), run_time=0.6)
        self.wait(8.0)

        # kartka na lodówce
        self.play(FadeOut(cisza), run_time=0.4)
        lodowka = RoundedRectangle(corner_radius=0.12, width=2.2, height=1.5, fill_color=GRANAT_3, fill_opacity=1, stroke_color=STAL, stroke_width=2).move_to([0, 2.7, 0])
        kartka = VGroup(Rectangle(width=1.3, height=1.05, fill_color=BIEL, fill_opacity=0.95, stroke_width=0),
                        *[Line([-0.45, 0.3 - k * 0.18, 0], [0.45, 0.3 - k * 0.18, 0], color=GRANAT_3, stroke_width=3) for k in range(5)]).move_to(lodowka)
        opis_k = tekst("jedna strona zasad", 26, BURSZTYN).next_to(lodowka, RIGHT, buff=0.3)
        self.play(FadeIn(lodowka), FadeIn(kartka, shift=DOWN * 0.15), FadeIn(opis_k), run_time=1.0)
        self.wait(3.0)
        linie = VGroup(*[Line(kartka.get_bottom(), d.get_top(), color=BURSZTYN, stroke_width=2, stroke_opacity=0.6) for d in dymki])
        self.play(LaggedStart(*[Create(l) for l in linie], lag_ratio=0.15), run_time=1.5)
        odp = VGroup(*[self.dymek(s, 22, kolor=MIETA).move_to(d) for s, d in zip(["tak, te zadania", "nie, to wzór", "zielone dane", "autor", "zadania, nie ludzi"], dymki)])
        self.play(*[ReplacementTransform(d, o) for d, o in zip(dymki, odp)], run_time=1.2)
        self.wait(6.5)

        # użycie staje się jawne
        self.play(FadeOut(linie), *[e.animate.set_fill(MIETA, 0.6).set_stroke(MIETA) for e in ekrany], run_time=0.8)
        ola = self.dymek("Ola: „AI zrobiło szkic tabeli, liczby sprawdziłam w danych.”", 24).move_to([-1.2, -3.6, 0])
        self.play(FadeIn(ola, shift=UP * 0.1), run_time=0.8)
        self.wait(8.0)
        self.puenta("Kartka na lodówce niczego nie zabrania.", "Pozwala mówić na głos.")
