"""Product Owner: „Dwanaście notatek” (około 80 s). Dwanaście notatek z rozmów
z klientami (dane syntetyczne z materialy/notatki-klientow.md) układa się
w trzy wzorce i dwa pojedyncze głosy; podsumowanie AI z jednym błędnym numerem
sprawdzamy mechanicznie po numerach; na końcu pytania, których nikt nie zadał.
Pokazywać po ćwiczeniu 2 (to odsłona klucza).
Render: manim -r 1920,1080 --fps 30 scena.py DwanascieNotatek
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403
from manim import DashedVMobject, Indicate  # noqa: E402

NOTATKI = {1: "przepisuję do Excela", 2: "za dużo powiadomień", 3: "za drogo dla 5 osób",
           4: "eksport godzin do rozliczeń", 5: "które powiadomienia ważne?", 6: "przyciski za małe",
           7: "wystarczy eksport do pliku", 8: "płacić za aktywnych", 9: "kadry: Excel co tydzień",
           10: "powiadomienia o cudzych", 11: "dyżury w kalendarzu", 12: "raport godzin co miesiąc"}


class DwanascieNotatek(ScenaCyklu):
    def notatka(self, nr):
        t = VGroup(tekst(str(nr), 22, NIEBIESKI_JASNY, waga="BOLD"), tekst(NOTATKI[nr], 18, MGLA)).arrange(RIGHT, buff=0.15)
        r = RoundedRectangle(corner_radius=0.08, width=3.1, height=0.5, fill_color=GRANAT_2, fill_opacity=1, stroke_width=0)
        t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.15)
        if t.width > 2.85:
            t.scale_to_fit_width(2.85).align_to(r, LEFT).shift(RIGHT * 0.15)
        return VGroup(r, t)

    def construct(self):
        self.start()
        z = self.hak("Dwanaście rozmów z klientami.", "Co z tego idzie do backlogu?", czekaj=4.0)
        self.play(FadeOut(z), run_time=0.5)

        n = {k: self.notatka(k) for k in NOTATKI}
        siatka = VGroup(*[n[k] for k in sorted(n)]).arrange_in_grid(rows=4, cols=3, buff=(0.35, 0.3)).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(m, scale=0.9) for m in siatka], lag_ratio=0.12), run_time=3.0)
        self.wait(6.0)

        # wzorce
        grupy = [("eksport i raport godzin", [1, 4, 7, 9, 12], BURSZTYN), ("powiadomienia", [2, 5, 10], NIEBIESKI_JASNY),
                 ("cena", [3, 8], MGLA), ("pojedyncze głosy", [6, 11], STAL)]
        xs = [-4.85, -1.55, 1.75, 5.15]
        naglowki = VGroup()
        anim = []
        for (nazwa, nry, kol), x in zip(grupy, xs):
            h = tekst(nazwa, 22, kol, waga="BOLD").move_to([x, 2.9, 0])
            if h.width > 2.8:
                h.scale_to_fit_width(2.8)
            naglowki.add(h)
            for j, nr in enumerate(nry):
                anim.append(n[nr].animate.move_to([x, 2.2 - j * 0.62, 0]))
        self.play(*anim, run_time=2.0)
        self.play(LaggedStart(*[FadeIn(h, shift=DOWN * 0.1) for h in naglowki], lag_ratio=0.2), run_time=1.2)
        liczby = VGroup(*[tekst(f"{len(g[1])}", 34, g[2], waga="BOLD").next_to(naglowki[i], LEFT, buff=0.15)
                          for i, g in enumerate(grupy[:3])])
        self.play(FadeIn(liczby), run_time=0.6)
        self.wait(6.0)

        # podsumowanie AI z jednym błędnym numerem
        ai = self.dymek("AI: eksport godzin, 6 notatek: 1, 4, 7, 9, 11, 12", 24, kolor_tla=GRANAT_3).move_to([0, -2.4, 0])
        self.play(FadeIn(ai, shift=UP * 0.15), run_time=0.8)
        self.wait(4.0)
        spr = tekst("sprawdzasz po numerach, nie na wiarę", 24, NIEBIESKI_JASNY).next_to(ai, DOWN, buff=0.2)
        self.play(FadeIn(spr), run_time=0.5)
        for nr in [1, 4, 7, 9]:
            self.play(Indicate(n[nr], color=MIETA, scale_factor=1.06), run_time=0.45)
        self.play(n[11][0].animate.set_stroke(KORAL, width=4), run_time=0.5)
        zly = tekst("notatka 11 mówi o kalendarzu", 22, KORAL, waga="BOLD").next_to(n[11], DOWN, buff=0.15).to_edge(RIGHT, buff=0.3)
        self.play(FadeIn(zly), run_time=0.5)
        self.wait(5.0)
        ai2 = self.dymek("eksport godzin: 5 notatek: 1, 4, 7, 9, 12", 24, kolor_tla=GRANAT_3).move_to(ai)
        self.play(Transform(ai, ai2), FadeOut(spr), run_time=0.8)
        self.wait(4.0)

        # pojedynczy głos
        self.play(FadeOut(zly), n[11][0].animate.set_stroke(width=0), run_time=0.4)
        self.play(n[6][0].animate.set_stroke(BURSZTYN, width=4), run_time=0.5)
        jeden = tekst("jeden głos, ale kto go usłyszy?", 22, BURSZTYN).next_to(n[11], DOWN, buff=0.15).to_edge(RIGHT, buff=0.3)
        self.play(FadeIn(jeden), run_time=0.5)
        self.wait(6.0)

        # czego nie ma w notatkach
        self.play(FadeOut(ai), FadeOut(jeden), run_time=0.5)
        brak = ["jak często zmienia się grafik?", "kto zatwierdza zmiany?", "z jakich telefonów korzystają?"]
        duchy = VGroup()
        for s in brak:
            t = tekst(s, 22, STAL)
            r = DashedVMobject(RoundedRectangle(corner_radius=0.08, width=t.width + 0.5, height=0.55, stroke_color=STAL, stroke_width=2), num_dashes=40)
            t.move_to(r)
            duchy.add(VGroup(r, t))
        duchy.arrange(RIGHT, buff=0.3).move_to([0, -2.75, 0])
        if duchy.width > 13.4:
            duchy.scale_to_fit_width(13.4)
        tyt = tekst("czego w notatkach nie ma", 24, MGLA, waga="BOLD").next_to(duchy, UP, buff=0.2)
        self.play(FadeIn(tyt), LaggedStart(*[Create(d[0]) for d in duchy], lag_ratio=0.3), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(d[1]) for d in duchy], lag_ratio=0.3), run_time=1.2)
        self.wait(9.0)
        self.puenta("Synteza mówi, co klienci powiedzieli.", "Nie mówi, czego nie powiedzieli.", czekaj=6.0)
