"""Animacja kick-offu: „Koszt próby” (około 90 s).

Część 1, cukiernia: zamówienie jednym zdaniem w poniedziałek; przez tydzień
cukiernik zgaduje (chmurki co kilka sekund), w sobotę tort i poprawka za późno.
Część 2, AI: ta sama prośba rośnie o kontekst, formę, zasady i oczekiwanie;
pasek jakości idzie od czerwieni do zieleni, a podgląd tortu dorysowuje się
razem z prośbą. Prośba to instrukcja dla wykonawcy.
Render: manim -r 1920,1080 --fps 30 scena.py KosztProby
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F403
from manim import ImageMobject, Polygon, Circle, Ellipse  # noqa: E402

TU = pathlib.Path(__file__).resolve().parent


class KosztProby(ScenaCyklu):
    def chmurka(self, s, rozmiar=26):
        d = self.dymek(s, rozmiar, kolor_tla=GRANAT_3, kolor=MGLA)
        k1 = Circle(radius=0.09, fill_color=GRANAT_3, fill_opacity=1, stroke_width=0).next_to(d, DOWN, buff=0.06).shift(LEFT * 0.4)
        k2 = Circle(radius=0.05, fill_color=GRANAT_3, fill_opacity=1, stroke_width=0).next_to(k1, DOWN + LEFT, buff=0.03)
        return VGroup(d, k1, k2)

    def szkic(self, pietra=1, dino=False, bez=False, napis=False):
        g = VGroup()
        dol = RoundedRectangle(corner_radius=0.08, width=2.6, height=0.9, fill_color=MGLA, fill_opacity=1, stroke_width=0)
        g.add(dol)
        gora_y = dol.get_top()[1]
        if pietra == 2:
            gora = RoundedRectangle(corner_radius=0.08, width=1.7, height=0.75, fill_color=BIEL, fill_opacity=1,
                                    stroke_width=0).next_to(dol, UP, buff=0)
            g.add(gora); gora_y = gora.get_top()[1]
        talerz = RoundedRectangle(corner_radius=0.05, width=3.3, height=0.14, fill_color=STAL, fill_opacity=1,
                                  stroke_width=0).next_to(dol, DOWN, buff=0)
        g.add(talerz)
        if dino:
            pts = [[-0.45, 0, 0], [-0.3, 0.32, 0], [0.05, 0.38, 0], [0.2, 0.62, 0], [0.42, 0.66, 0], [0.45, 0.5, 0],
                   [0.28, 0.42, 0], [0.3, 0.22, 0], [0.18, 0, 0], [0.05, 0.15, 0], [-0.15, 0.12, 0], [-0.25, 0, 0]]
            d = Polygon(*pts, fill_color=MIETA, fill_opacity=1, stroke_width=0)
            d.move_to([0.45, gora_y + 0.33, 0])
            g.add(d)
        if napis:
            t = tekst("Zosia 6", 24, BURSZTYN, waga="BOLD").move_to(g[1] if pietra == 2 else dol)
            g.add(t)
        if bez:
            b = tekst("bez orzechów", 20, KORAL).next_to(talerz, DOWN, buff=0.12)
            g.add(b)
        return g

    def construct(self):
        self.start()
        z = self.hak("Ile kosztuje poprawka?", "U cukiernika i przy AI.", czekaj=3.0)
        self.play(FadeOut(z), run_time=0.6)

        # ---------- część 1: cukiernia ----------
        y = -2.3
        et = tekst("cukiernia", 32, NIEBIESKI_JASNY, waga="BOLD").to_corner(UL, buff=0.55)
        os_ = Line([-6.0, y, 0], [6.0, y, 0], color=GRANAT_3, stroke_width=4)
        dni = ["pon", "wt", "śr", "czw", "pt", "sob"]
        xs = np.linspace(-5.5, 5.5, 6)
        kreski = VGroup(*[VGroup(Line([x, y - 0.12, 0], [x, y + 0.12, 0], color=STAL),
                                 tekst(d, 24, STAL).move_to([x, y - 0.45, 0])) for x, d in zip(xs, dni)])
        self.play(FadeIn(et), Create(os_), FadeIn(kreski), run_time=1.2)
        zam = self.dymek("Poproszę tort.", 30, kolor_tla=NIEBIESKI).next_to([xs[0], y, 0], UP, buff=1.0).shift(RIGHT * 0.6)
        self.play(FadeIn(zam, shift=DOWN * 0.1), run_time=0.7)
        self.wait(2.0)
        kropka = Dot([xs[0], y, 0], radius=0.13, color=BURSZTYN)
        kto = tekst("cukiernik zgaduje", 24, BURSZTYN).next_to(kropka, UP, buff=0.3)
        self.add(kropka)
        self.play(FadeIn(kto), zam.animate.set_opacity(0.35), run_time=0.5)
        mysli = ["Jaki tort? Biszkopt chyba.", "Dla ilu osób? Weźmy na ośmioro.", "Napis? Może „Sto lat”.",
                 "Orzechy pasują do wszystkiego.", "Dinozaury? Nikt nie mówił."]
        poprz = None
        for i, s in enumerate(mysli):
            x = xs[i] + (xs[i + 1] - xs[i]) / 2
            ch = self.chmurka(s, 30).move_to([np.clip(x, -3.8, 3.4), 0.6, 0])
            anim = [kropka.animate.move_to([x, y, 0]), kto.animate.move_to([x, y + 0.45, 0]), FadeIn(ch, shift=UP * 0.1)]
            if poprz is not None:
                anim.append(FadeOut(poprz))
            self.play(*anim, run_time=1.2, rate_func=rate_functions.linear)
            self.wait(3.3)
            poprz = ch
        self.play(kropka.animate.move_to([xs[-1], y, 0]), FadeOut(kto), FadeOut(poprz), FadeOut(zam), run_time=1.0)
        obraz = ImageMobject(str(TU / "tort.jpg")).set_height(4.0).move_to([3.0, 0.45, 0])
        self.play(FadeIn(obraz), run_time=1.0)
        bledy = VGroup(*[tekst(s, 30, KORAL) for s in ["na ośmioro, a gości dwanaścioro", "orzechy w kremie", "żadnego dinozaura"]])
        bledy.arrange(DOWN, buff=0.25, aligned_edge=RIGHT).next_to(obraz, LEFT, buff=0.5)
        self.play(LaggedStart(*[FadeIn(b, shift=LEFT * 0.1) for b in bledy], lag_ratio=0.4), run_time=1.4)
        za_pozno = tekst("sobota: na poprawkę za późno", 32, KORAL, waga="BOLD").next_to(bledy, DOWN, buff=0.45, aligned_edge=RIGHT)
        self.play(FadeIn(za_pozno), run_time=0.6)
        self.wait(5.0)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.podpis], run_time=0.8)

        # ---------- część 2: AI ----------
        et2 = tekst("AI: ta sama prośba, dopisywana w minutę", 32, NIEBIESKI_JASNY, waga="BOLD").to_corner(UL, buff=0.55)
        panel = PanelProsby("Poproszę tort.", szer=7.4, rozmiar=26).next_to(et2, DOWN, buff=0.4, aligned_edge=LEFT)
        pasek = PasekJakosci(szer=4.6).move_to([3.9, 2.55, 0])
        p_opis = tekst("przeciętny", 24, KORAL).next_to(pasek, DOWN, buff=0.15, aligned_edge=LEFT)
        czas = tekst("0 s", 28, STAL).next_to(pasek, UP, buff=0.2, aligned_edge=RIGHT)
        szk = self.szkic().move_to([3.9, -0.6, 0])
        self.play(FadeIn(et2), FadeIn(panel), FadeIn(pasek), FadeIn(p_opis), FadeIn(czas), FadeIn(szk), run_time=1.0)
        self.wait(3.0)
        kroki = [
            ("kontekst", "urodziny Zosi, 6 lat, kocha dinozaury", 0.38, "bliżej", dict(dino=True), "Dorysuj dinozaura."),
            ("forma", "dwa piętra, dla dwunastu osób", 0.6, "coraz bliżej", dict(dino=True, pietra=2), "Wyżej, dwa piętra."),
            ("zasady", "bez orzechów, jeden gość ma alergię", 0.8, "prawie", dict(dino=True, pietra=2, bez=True), None),
            ("oczekiwanie", "na sobotę 10:00, napis „Zosia 6”", 1.0, "wie, co zrobić", dict(dino=True, pietra=2, bez=True, napis=True), None),
        ]
        kol = lambda f: KORAL if f < 0.45 else (BURSZTYN if f < 0.85 else MIETA)
        for i, (kub, tr, f, opis, cechy, ty) in enumerate(kroki):
            nowy_czas = tekst(f"{(i + 1) * 15} s", 28, STAL).move_to(czas, aligned_edge=RIGHT)
            nowy_opis = tekst(opis, 24, kol(f)).next_to(pasek, DOWN, buff=0.15, aligned_edge=LEFT)
            nowy_szk = self.szkic(**cechy).move_to(szk, aligned_edge=DOWN)
            self.play(*panel.dodaj(kub, tr), run_time=1.0)
            self.play(pasek.ustaw(f), Transform(p_opis, nowy_opis), Transform(czas, nowy_czas),
                      Transform(szk, nowy_szk), run_time=1.2)
            if ty:
                b = self.dymek(ty, 24, kolor_tla=NIEBIESKI).next_to(szk, DOWN, buff=0.5)
                self.play(FadeIn(b, shift=RIGHT * 0.1), run_time=0.5)
                self.wait(2.6)
                self.play(FadeOut(b), run_time=0.4)
            else:
                self.wait(3.5)
        self.wait(2.0)
        inst = tekst("prośba = instrukcja dla wykonawcy", 34, BIEL, waga="BOLD").to_edge(DOWN, buff=0.7)
        self.play(FadeIn(inst, shift=UP * 0.1), panel.tlo.animate.set_stroke(MIETA, width=3), run_time=0.8)
        self.wait(4.0)
        porownanie = tekst("cukiernia: jedna próba na tydzień   ·   AI: poprawka co kilkanaście sekund", 26, MGLA).next_to(inst, UP, buff=0.3)
        self.play(FadeIn(porownanie), run_time=0.6)
        self.wait(4.0)
        # puenta: prompt wyznacza brzegi zadania (metafora foremki do ciastek)
        self.wyczysc()
        a = tekst("Prompt to nie zaklęcie.", 52, MGLA)
        b = tekst("To foremka.", 80, NIEBIESKI_JASNY, waga="BOLD")
        c = tekst("Wyznacza brzegi: AI zrobi to, co w środku, i nic poza nimi.", 34, MGLA)
        VGroup(a, b, c).arrange(DOWN, buff=0.55)
        c.scale_to_fit_width(min(c.width, 12.5))
        self.play(Write(a), run_time=1.5)
        self.wait(1.0)
        self.play(FadeIn(b, shift=UP * 0.2), run_time=1.0)
        self.wait(1.2)
        self.play(FadeIn(c), run_time=0.8)
        self.wait(4.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
