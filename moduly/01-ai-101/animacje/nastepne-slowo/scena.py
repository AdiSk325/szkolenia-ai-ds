"""AI 101: „Następne słowo” (około 90 s). Model wybiera prawdopodobne słowo,
nie prawdziwe. Render: manim -r 1920,1080 --fps 30 scena.py NastepneSlowo
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class NastepneSlowo(ScenaCyklu):
    def slupki(self, opcje, x0=-1.0, y0=0.6):
        grupa = VGroup()
        for i, (slowo, p) in enumerate(opcje):
            y = y0 - i * 0.75
            et = tekst(slowo, 30, MGLA).move_to([x0 - 0.2, y, 0], aligned_edge=RIGHT)
            pas = Rectangle(width=max(p * 9, 0.05), height=0.42, fill_color=NIEBIESKI,
                            fill_opacity=0.9, stroke_width=0).move_to([x0 + 0.1, y, 0], aligned_edge=LEFT)
            pr = tekst(f"{int(p * 100)}%", 26, STAL).next_to(pas, RIGHT, buff=0.15)
            grupa.add(VGroup(et, pas, pr))
        return grupa

    def krok(self, zdanie, opcje, wybor, czekaj=3.0):
        tresc = zdanie.tresc
        s = self.slupki(opcje)
        self.play(LaggedStart(*[FadeIn(g, shift=RIGHT * 0.2) for g in s], lag_ratio=0.15), run_time=1.6)
        self.wait(czekaj)
        wyb = s[wybor]
        self.play(wyb[1].animate.set_fill(BURSZTYN), wyb[0].animate.set_color(BURSZTYN), run_time=0.6)
        nowe = tresc + ("" if opcje[wybor][0] in ".," else " ") + opcje[wybor][0]
        cale = self.zdanie(nowe)
        slowo = cale[len(tresc.replace(" ", "")):]
        self.play(ReplacementTransform(wyb[0].copy(), slowo), FadeOut(s), run_time=1.0)
        self.remove(zdanie, slowo)
        self.add(cale)
        return cale

    def zdanie(self, s):
        t = tekst(s, 40, BIEL).to_edge(UP, buff=1.0).to_edge(LEFT, buff=0.8)
        t.tresc = s
        return t

    def construct(self):
        self.start()
        z = self.hak("Jak skończysz to zdanie?")
        self.play(FadeOut(z), run_time=0.5)

        zdanie = self.zdanie("Po spotkaniu wyślę notatkę do")
        self.play(Write(zdanie), run_time=1.5)
        self.wait(4.0)
        zdanie = self.krok(zdanie, [("zespołu", 0.41), ("klienta", 0.28), ("piątku", 0.15), ("szefa", 0.09)], 0, czekaj=6.0)
        self.wait(2.0)
        zdanie = self.krok(zdanie, [("do", 0.38), ("jutro", 0.24), (".", 0.21), ("z", 0.10)], 1, czekaj=4.0)
        zdanie = self.krok(zdanie, [("rano", 0.46), ("po", 0.22), ("o", 0.18), (".", 0.08)], 0, czekaj=2.5)
        self.wait(5.0)

        uwaga = tekst("Za każdym razem: najbardziej prawdopodobne słowo. Albo prawie.", 30, STAL).next_to(zdanie, DOWN, buff=0.9).align_to(zdanie, LEFT)
        self.play(FadeIn(uwaga), run_time=0.8)
        self.wait(7.0)

        # to samo dla faktu, którego model nie zna
        self.play(FadeOut(zdanie), FadeOut(uwaga), run_time=0.8)
        pytanie = self.zdanie("Kurs euro w NBP dzisiaj to")
        self.play(Write(pytanie), run_time=1.2)
        self.wait(2.0)
        pytanie = self.krok(pytanie, [("4,21", 0.22), ("4,25", 0.20), ("4,30", 0.18), ("4,19", 0.15)], 0, czekaj=5.0)
        pewny = tekst("brzmi tak samo pewnie", 34, KORAL).next_to(pytanie, DOWN, buff=0.8).align_to(pytanie, LEFT)
        self.play(FadeIn(pewny, shift=UP * 0.1), run_time=0.8)
        self.wait(3.0)
        nie_wie = tekst("model nie zajrzał do NBP; wybrał liczbę, która pasuje do zdania", 30, STAL).next_to(pewny, DOWN, buff=0.35).align_to(pewny, LEFT)
        self.play(FadeIn(nie_wie), run_time=0.8)
        self.wait(8.0)

        self.puenta("Model wybiera słowo, które pasuje.", "Prawdopodobne to nie znaczy prawdziwe.", czekaj=5.0)
