"""Skille: „Drabina” (około 85 s). Pięć szczebli od promptu do automatyzacji;
przy każdym zadaniu pytanie, jak wysoko wejść, i gdzie człowiek zatwierdza.
Render: manim -r 1920,1080 --fps 30 scena.py Drabina
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class Drabina(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Trzeci raz ten sam prompt.", "Na którym szczeblu jesteś?", czekaj=4.5)
        self.play(FadeOut(z), run_time=0.5)

        # drabina: dwie belki i pięć szczebli
        x0, x1 = -5.6, -4.0
        ys = [-2.9, -1.55, -0.2, 1.15, 2.5]
        belki = VGroup(Line([x0, -3.5, 0], [x0, 3.1, 0]), Line([x1, -3.5, 0], [x1, 3.1, 0])).set_color(STAL).set_stroke(width=5)
        szczeble = VGroup(*[Line([x0, y, 0], [x1, y, 0], color=STAL, stroke_width=5) for y in ys])
        self.play(Create(belki), LaggedStart(*[Create(s) for s in szczeble], lag_ratio=0.15), run_time=1.6)

        opisy = [("prompt", "piszesz za każdym razem od nowa"),
                 ("instrukcja stała", "pamięta Twój styl i kontekst"),
                 ("skill", "przepis, który działa bez autora"),
                 ("agent", "sam sięga po narzędzia i dane"),
                 ("automatyzacja", "działa sama, także gdy śpisz")]
        etyk = VGroup()
        for (n, o), y in zip(opisy, ys):
            g = VGroup(tekst(n, 32, BIEL, waga="BOLD"), tekst(o, 24, MGLA)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            g.move_to([x1 + 0.5, y, 0], aligned_edge=LEFT)
            etyk.add(g)
        ty = Dot([(x0 + x1) / 2, ys[0] + 0.25, 0], radius=0.16, color=BURSZTYN)
        self.play(FadeIn(etyk[0], shift=RIGHT * 0.2), FadeIn(ty), run_time=0.8)
        self.wait(2.5)
        for i in range(1, 5):
            self.play(ty.animate.move_to([(x0 + x1) / 2, ys[i] + 0.25, 0]), FadeIn(etyk[i], shift=RIGHT * 0.2), run_time=0.9)
            self.wait(3.2)

        # skill = przepis babci spisany na kartce
        ramka = SurroundingRectangle(etyk[2], color=MIETA, buff=0.15, corner_radius=0.1)
        babcia = self.karta("przepis babci", "„na oko” → spisane kroki", szer=4.6, akcent=MIETA, kolor_nazwy=MIETA)
        babcia.move_to([4.55, -0.2, 0])
        self.play(ty.animate.move_to([(x0 + x1) / 2, ys[2] + 0.25, 0]), Create(ramka), run_time=1.0)
        self.play(FadeIn(babcia, shift=LEFT * 0.2), run_time=0.8)
        self.wait(6.0)
        self.play(FadeOut(babcia), FadeOut(ramka), run_time=0.6)

        # granica: agent i automatyzacja
        straz = VGroup(*[tekst(s, 24, KORAL) for s in ("wysyła na zewnątrz?", "zmienia dane w systemie?", "decyduje o ludziach?")]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        zatw = tekst("człowiek zatwierdza", 28, BURSZTYN, waga="BOLD")
        blok = VGroup(straz, zatw).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([4.6, 1.6, 0])
        linia = DashedLine([x0 - 0.3, 0.5, 0], [6.6, 0.5, 0], color=KORAL, dash_length=0.12)
        self.play(Create(linia), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(s, shift=LEFT * 0.15) for s in straz], lag_ratio=0.4), run_time=1.6)
        self.play(FadeIn(zatw, shift=UP * 0.1), run_time=0.6)
        self.wait(7.0)
        self.play(FadeOut(blok), FadeOut(linia), run_time=0.6)

        # trzy zadania, trzy szczeble
        zad = [("mail do klienta, raz w roku", 0),
               ("notatka ze spotkania, co tydzień", 2),
               ("raport z danych dla zarządu", 3)]
        prev = None
        for s, i in zad:
            d = self.dymek(s, 26)
            if d.width > 4.6:
                d.scale_to_fit_width(4.6)
            d.move_to([4.55, ys[i] + 0.1, 0])
            r = SurroundingRectangle(etyk[i], color=BURSZTYN, buff=0.12, corner_radius=0.1)
            anim = [FadeIn(d, shift=LEFT * 0.15), Create(r)]
            if prev:
                anim += [FadeOut(m) for m in prev]
            self.play(*anim, ty.animate.move_to([(x0 + x1) / 2, ys[i] + 0.25, 0]), run_time=1.0)
            prev = [d, r]
            if i == 3:
                z2 = tekst("z akceptacją człowieka", 26, BURSZTYN).next_to(d, DOWN, buff=0.15).align_to(d, LEFT)
                self.play(FadeIn(z2), run_time=0.5)
                prev.append(z2)
            self.wait(4.6)
        self.wait(1.0)
        self.puenta("Wejdź tak wysoko, jak zadanie potrzebuje.", "Nie wyżej.")
