"""Chapter Leader: „Sześć pytań” (około 80 s). Test kontraktu na jedną stronę:
sześć pytań, których ludzie boją się zadać, trafia do kontraktu; liczymy jasne
odpowiedzi, próg 4 z 6. Wynik poglądowy; wynik sali zostaje pusty.
Render: manim -r 1920,1080 --fps 30 scena.py SzescPytan
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403


class SzescPytan(ScenaCyklu):
    def construct(self):
        self.start()
        z = self.hak("Czy jedna strona wystarczy?", "Sprawdźmy na sześciu pytaniach.", czekaj=5.0)
        self.play(FadeOut(z), run_time=0.5)

        # kontrakt: kartka z pięcioma częściami
        czesci = ["Zachęcamy do…", "Dane: gdzie co", "Mówimy o AI tak…", "Sprawdza i odpowiada", "Bez AI uczymy się…"]
        wiersze = VGroup(*[self.karta(c, szer=4.9) for c in czesci]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        tlo = RoundedRectangle(corner_radius=0.12, width=5.4, height=wiersze.height + 0.9, fill_color=GRANAT_3,
                               fill_opacity=1, stroke_color=BURSZTYN, stroke_width=3)
        tyt = tekst("kontrakt zespołu", 26, BURSZTYN, waga="BOLD")
        kontrakt = VGroup(tlo, VGroup(tyt, wiersze).arrange(DOWN, buff=0.2)).move_to([3.75, -0.2, 0])
        kontrakt[1].move_to(tlo)
        self.play(FadeIn(kontrakt, shift=LEFT * 0.2), run_time=1.0)
        self.wait(3.0)

        pyt = ["notatka z klientem do Copilota?", "muszę mówić, że z AI?", "kto odpowiada za błąd AI?",
               "prywatny chatbot, bo lepszy?", "nowa osoba: analizy z AI od razu?", "będziesz liczyć, kto ile używa?"]
        pytania = VGroup(*[self.dymek(f"{i+1}. {s}", 22) for i, s in enumerate(pyt)]).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to([-2.45, -0.2, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.15) for p in pytania], lag_ratio=0.2), run_time=2.4)
        self.wait(3.0)

        licz = self.licznik(0, "z 6 jasno").move_to([3.6, 3.2, 0])
        self.play(FadeIn(licz), run_time=0.5)
        # (pytanie, część, ocena)
        plan = [(0, 1, "jasno"), (1, 2, "jasno"), (2, 3, "jasno"), (3, 1, "częściowo"), (4, 4, "jasno"), (5, None, "nie")]
        kolory = {"jasno": MIETA, "częściowo": BURSZTYN, "nie": KORAL}
        wynik = 0
        for q, c, o in plan:
            kol = kolory[o]
            cel = wiersze[c] if c is not None else tlo
            l = Arrow(pytania[q].get_right(), cel.get_left(), buff=0.1, color=kol, stroke_width=3, max_tip_length_to_length_ratio=0.06)
            self.play(Create(l), pytania[q][0].animate.set_stroke(kol, width=3), run_time=0.7)
            etyk = tekst(o, 20, kol, waga="BOLD").next_to(pytania[q], LEFT, buff=0.12)
            anim = [FadeIn(etyk)]
            if o == "jasno":
                wynik += 1
                anim.append(self.zmien_licznik(licz, wynik))
            self.play(*anim, run_time=0.5)
            self.wait(2.6)
            self.play(FadeOut(l), run_time=0.3)
            if q == 3:
                brak = tekst("konto firmowe czy prywatne?", 22, BURSZTYN).next_to(kontrakt, DOWN, buff=0.15)
                self.play(FadeIn(brak), run_time=0.4)
                self.wait(2.0)
                self.play(FadeOut(brak), run_time=0.3)
            if q == 5:
                brak = tekst("brakuje: mierzymy zadania, nie ludzi", 22, KORAL).next_to(kontrakt, DOWN, buff=0.15)
                self.play(FadeIn(brak), run_time=0.4)
                self.wait(3.0)
                self.play(FadeOut(brak), run_time=0.3)

        prog = tekst("teza przetrwa od 4 z 6", 26, BURSZTYN).next_to(licz, DOWN, buff=0.15)
        self.play(FadeIn(prog), run_time=0.5)
        self.wait(5.0)
        sala = tekst("Wasz kontrakt: ? z 6", 34, BIEL, waga="BOLD").move_to([-2.45, 3.2, 0])
        self.play(FadeIn(sala, shift=DOWN * 0.1), run_time=0.6)
        self.wait(7.0)
        self.puenta("Każde „nie” to brakujące zdanie.", "Dopisz je, zanim ktoś zapyta.")
