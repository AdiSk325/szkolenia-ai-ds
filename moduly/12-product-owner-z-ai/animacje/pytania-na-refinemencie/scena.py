"""Product Owner: „Pytania na refinemencie” (około 80 s). Historyjka w jednym
zdaniu zbiera pytania zespołu jak lista „kup coś na obiad” zbiera SMS-y ze sklepu.
Doprecyzowanie z AI zamyka część pytań, a jedno kryterium bez podstawy
okazuje się pytaniem w przebraniu. Liczby poglądowe; historyjka z pokazu (urlop).
Render: manim -r 1920,1080 --fps 30 scena.py PytaniaNaRefinemencie
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class PytaniaNaRefinemencie(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("„Kup coś na obiad.”", "Ile SMS-ów przyjdzie ze sklepu?", czekaj=4.0)
        self.play(FadeOut(z), run_time=0.5)

        # historyjka w jednym zdaniu
        hist = self.karta("Jako pracownik chcę zgłaszać urlop", "w aplikacji, żeby nie szukać kierownika.", szer=7.0)
        hist.to_edge(LEFT, buff=0.45).set_y(2.5)
        etyk = tekst("backlog, czwartek, refinement za godzinę", 22, STAL).next_to(hist, UP, buff=0.15).align_to(hist, LEFT)
        self.play(FadeIn(hist, shift=RIGHT * 0.2), FadeIn(etyk), run_time=1.0)
        self.wait(3.0)

        pyt = ["a jeśli kierownik nie odpowie?", "urlop w czasie dyżuru?", "a pół dnia?",
               "kto mnie zastępuje?", "jak cofnąć wniosek?", "powiadomienie gdzie?", "ile dni wcześniej?"]
        dymki = VGroup(*[self.dymek(s, 24) for s in pyt]).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([3.95, -0.05, 0])
        licz = self.licznik(0, "pytań zespołu").move_to([3.75, 3.6, 0])
        self.play(FadeIn(licz), run_time=0.4)
        for i, d in enumerate(dymki):
            self.play(FadeIn(d, shift=LEFT * 0.2), self.zmien_licznik(licz, i + 1), run_time=0.55)
            self.wait(0.6)
        self.wait(6.0)

        # doprecyzowanie z AI: kryteria pod historyjką
        ai = tekst("z AI, w minutę: kontekst, forma, zasady", 24, NIEBIESKI_JASNY).next_to(hist, DOWN, buff=0.35).align_to(hist, LEFT)
        self.play(FadeIn(ai), run_time=0.6)
        kryt = ["kierownik dostaje powiadomienie w aplikacji", "brak odpowiedzi 3 dni: przypomnienie",
                "kolizja z dyżurem: ostrzeżenie", "wniosek można cofnąć przed zgodą", "co najmniej 14 dni wcześniej"]
        karty = VGroup(*[self.karta(k, szer=7.0, akcent=MIETA, kolor_nazwy=MGLA) for k in kryt])
        for k in karty:
            k[2][0].scale(0.78).align_to(k[0], LEFT).shift(RIGHT * 0.3)
        karty.arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(ai, DOWN, buff=0.25).align_to(hist, LEFT)
        self.play(LaggedStart(*[FadeIn(k, shift=DOWN * 0.1) for k in karty], lag_ratio=0.25), run_time=2.2)
        self.wait(5.0)

        # kryteria zamykają pytania
        zamyka = [(0, 5), (1, 0), (2, 1), (3, 4), (4, 6)]
        zostaje = 7
        for k, q in zamyka:
            l = Arrow(karty[k].get_right(), dymki[q].get_left(), buff=0.08, color=MIETA, stroke_width=3,
                      max_tip_length_to_length_ratio=0.05)
            self.play(Create(l), run_time=0.5)
            zostaje -= 1
            self.play(dymki[q].animate.set_opacity(0.18), FadeOut(l), self.zmien_licznik(licz, zostaje), run_time=0.5)
            self.wait(1.5)
        self.wait(3.0)

        # jedno kryterium bez podstawy
        zle = karty[4]
        self.play(zle[1].animate.set_color(KORAL), zle[2].animate.set_color(KORAL), run_time=0.6)
        nikt = tekst("nikt o to nie prosił", 26, KORAL, waga="BOLD").next_to(karty, DOWN, buff=0.15).align_to(hist, LEFT)
        self.play(FadeIn(nikt, shift=UP * 0.1), run_time=0.5)
        self.wait(4.0)
        pytanie = self.dymek("skąd 14 dni?", 24, kolor=KORAL).move_to(dymki[6], aligned_edge=LEFT)
        self.play(ReplacementTransform(zle.copy(), pytanie), FadeOut(dymki[6]), self.zmien_licznik(licz, zostaje + 1), run_time=1.2)
        self.wait(1.5)
        otw = tekst("pytanie otwarte, nie kryterium", 26, BURSZTYN, waga="BOLD").move_to(nikt, aligned_edge=LEFT)
        self.play(ReplacementTransform(nikt, otw), run_time=0.7)
        self.wait(7.0)
        self.puenta("Dopisek bez podstawy to pytanie w przebraniu.", "Zdejmij przebranie przed refinementem.", czekaj=7.0)
