"""Animacja kick-offu: „Każde zdanie zawęża” (45 s, scenariusz wersja 3).

Lewa połowa: prośba z piątkowego pokazu rośnie o cztery części (kontekst, forma, zasady, cel),
a potem o dwie uwagi w tej samej rozmowie. Prawa połowa: chmura możliwych odpowiedzi na siatce
cyklu kurczy się z każdą linią; odpowiedź przeskakuje bliżej celu. Po czterech częściach jest
blisko, nie w punkt; cel przesuwa się (autor widzi wynik i wie, czego chce), uwagi domykają.

Podgląd i render: .agents/skills/rezyser-animacji/scripts/podglad.py <ten katalog> [--final]
"""

import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F401
from manim import Circle  # noqa: E402

LICZBA_KROPEK = 420
CEL = np.array([4.7, -1.45, 0])
CEL_2 = np.array([5.15, -1.05, 0])
SRODEK = np.array([3.5, 0.6, 0])
OBSZAR_X = (1.4, 6.7)
OBSZAR_Y = (-3.0, 2.9)
PROSBA = "Napisz maila z ustaleniami ze spotkania."


def punkty(rng):
    xs = rng.uniform(*OBSZAR_X, LICZBA_KROPEK)
    ys = rng.uniform(*OBSZAR_Y, LICZBA_KROPEK)
    k = rng.random(LICZBA_KROPEK) < 0.35
    xs[k] = rng.normal(SRODEK[0], 1.0, k.sum()).clip(*OBSZAR_X)
    ys[k] = rng.normal(SRODEK[1], 0.8, k.sum()).clip(*OBSZAR_Y)
    return np.stack([xs, ys, np.zeros_like(xs)], axis=1)


class PrzestrzenOdpowiedzi(ScenaCyklu):
    def construct(self):
        rng = np.random.default_rng(7)
        P = punkty(rng)
        self.zywe = np.ones(len(P), dtype=bool)
        self.start()

        # 01-hak (0:00–0:05)
        self.beat("01-hak")
        prosba = tekst(PROSBA, 52, BIEL)
        self.play(AddTextLetterByLetter(prosba, time_per_char=0.03), run_time=1.2)
        pytanie = tekst("Ile jest dobrych odpowiedzi?", 36, NIEBIESKI_JASNY).next_to(prosba, DOWN, buff=0.6)
        self.play(FadeIn(pytanie, shift=UP * 0.15), run_time=0.6)
        self.wait(3.2)

        # 02-chmura (0:05–0:12)
        self.beat("02-chmura")
        panel = PanelProsby(PROSBA, szer=7.0, rozmiar=21)
        panel.to_corner(UL, buff=0.6)
        self.play(FadeOut(pytanie), FadeIn(panel.tlo), FadeIn(panel.naglowek), run_time=0.5)
        self.bring_to_front(prosba)
        self.play(prosba.animate.match_height(panel.start_txt).move_to(panel.start_txt), run_time=0.8)
        self.remove(prosba)
        self.add(panel)
        siatka_ = siatka()
        self.kropki_ = VGroup(*[Dot(p, radius=0.045, color=MGLA, fill_opacity=0.75) for p in P])
        self.play(FadeIn(siatka_), LaggedStart(*[GrowFromCenter(d) for d in self.kropki_], lag_ratio=0.004),
                  run_time=1.8)
        cel = self.krzyzyk(CEL)
        # legenda poza chmurą (krytyk wizualny 15.12: etykiety przy kropkach kolidowały)
        leg_cel = VGroup(self.krzyzyk(ORIGIN).scale(0.6), tekst("Twój mail", 24, BURSZTYN)).arrange(RIGHT, buff=0.3)
        leg_odp = VGroup(Circle(radius=0.13, color=BIEL, stroke_width=5), tekst("odpowiedź AI", 24, BIEL)).arrange(RIGHT, buff=0.38)
        legenda = VGroup(leg_cel, leg_odp).arrange(RIGHT, buff=0.8).to_corner(DL, buff=0.6)
        odp_opis = VGroup()
        self.play(Create(cel), FadeIn(leg_cel), run_time=0.6)
        i1 = int(np.argmin(np.linalg.norm(P - SRODEK, axis=1)))
        odp = Circle(radius=0.13, color=BIEL, stroke_width=5).move_to(P[i1])
        self.play(GrowFromCenter(odp), FadeIn(leg_odp), run_time=0.5)
        self.wait(2.6)

        ciecia = [
            ("kontekst", "czytają też nieobecni",
             lambda p: p[0] > 2.4, Line([2.4, 3.1, 0], [2.4, -3.2, 0])),
            ("forma", "3 punkty: co, kto, do kiedy",
             lambda p: p[1] < 0.9, Line([1.3, 0.9, 0], [6.8, 0.9, 0])),
            ("zasady", "tylko z notatek, reszta „do ustalenia”",
             lambda p: p[1] < -0.55 * (p[0] - 3.4) + 0.4, Line([2.2, 1.06, 0], [6.8, -1.47, 0])),
            ("cel", "każdy wie, co robi do czwartku",
             lambda p: np.linalg.norm(p - CEL) < 1.25, Circle(radius=1.25).move_to(CEL)),
        ]

        # 03-cztery-czesci (0:12–0:24)
        self.beat("03-cztery-czesci")
        for n, (nazwa, tresc, war, ksz) in enumerate(ciecia):
            self.ciecie(panel, P, nazwa, tresc, war, ksz)
            cel_kroku = CEL + (np.array([-0.55, 0.45, 0]) if n == 3 else np.zeros(3))
            self.przeskok(odp, odp_opis, P, cel_kroku if n == 3 else CEL, ulamek=[0.55, 0.45, 0.35, 0.0][n])
            self.wait(0.75)

        # 04-blisko (0:24–0:30)
        self.beat("04-blisko")
        self.play(Indicate(odp, color=BIEL, scale_factor=1.4), run_time=0.6)
        nowy = self.krzyzyk(CEL_2)
        self.play(Transform(cel, nowy), run_time=1.0)
        napis = tekst("Blisko. Ale teraz widzisz, czego chcesz.", 28, BURSZTYN)
        napis.next_to(legenda, UP, buff=0.4).align_to(legenda, LEFT)
        self.play(FadeIn(napis, shift=UP * 0.1), run_time=0.6)
        self.wait(3.8)

        # 05-uwagi (0:30–0:38)
        self.beat("05-uwagi")
        self.play(FadeOut(napis), run_time=0.3)
        uwagi = [("uwaga 1", "zacznij od decyzji na czwartek", 0.75), ("uwaga 2", "krócej, punkt w jednym zdaniu", 0.35)]
        for et, tresc, r in uwagi:
            self.play(*panel.dodaj(et, tresc, kolor=MIETA), run_time=0.6)
            kolo = Circle(radius=r).move_to(CEL_2).set_stroke(MIETA, 3)
            self.play(Create(kolo), run_time=0.4)
            nowe = (np.linalg.norm(P - CEL_2, axis=1) < r) & self.zywe
            anim = [self.kropki_[i].animate.set_opacity(0.08) for i in np.where(self.zywe & ~nowe)[0]]
            self.zywe = nowe
            cel_odp = CEL_2 if r < 0.5 else CEL_2 + np.array([-0.3, -0.25, 0])
            self.play(*anim, FadeOut(kolo), odp.animate.move_to(cel_odp), run_time=0.9)
        rama = Narozniki(cel, buff=0.3, ramie=0.25)
        self.play(Create(rama), run_time=0.6)
        self.wait(2.4)

        # 06-puenta (0:38–0:45)
        self.beat("06-puenta")
        self.puenta("Każde zdanie zawęża.", "Każda uwaga też.", czekaj=1.7)

    def krzyzyk(self, p):
        return VGroup(Circle(radius=0.32, color=BURSZTYN, stroke_width=4).move_to(p),
                      Line(p + LEFT * 0.48, p + RIGHT * 0.48, color=BURSZTYN, stroke_width=3),
                      Line(p + UP * 0.48, p + DOWN * 0.48, color=BURSZTYN, stroke_width=3))

    def ciecie(self, panel, P, nazwa, tresc, warunek, ksztalt):
        self.play(*panel.dodaj(nazwa, tresc), run_time=0.6)
        ksztalt.set_stroke(CZESCI[nazwa], 3)
        self.play(Create(ksztalt), run_time=0.5)
        nowe = np.array([warunek(p) for p in P]) & self.zywe
        anim = [self.kropki_[i].animate.set_opacity(0.08) for i in np.where(self.zywe & ~nowe)[0]]
        anim += [self.kropki_[i].animate.set_color(NIEBIESKI_JASNY) for i in np.where(nowe)[0]]
        self.zywe = nowe
        self.play(*anim, FadeOut(ksztalt), run_time=0.8)

    def przeskok(self, odp, opis, P, cel, ulamek):
        """Odpowiedź skacze do żywej kropki, której odległość od celu to `ulamek` obecnej (0 = w cel)."""
        kand = np.where(self.zywe)[0]
        teraz = np.linalg.norm(odp.get_center() - cel)
        odl = np.linalg.norm(P[kand] - cel, axis=1)
        j = kand[np.argmin(np.abs(odl - teraz * ulamek))] if ulamek > 0 else None
        dokad = P[j] if j is not None else cel
        self.play(odp.animate.move_to(dokad), run_time=0.45)
