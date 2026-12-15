"""Animacja kick-offu: „Koszt próby” (45 s, scenariusz wersja 4).

Cukiernia: „Poproszę tort.”, tydzień zgadywania, w sobotę zadowolony cukiernik
oddaje zwykły tort, a klientka jest rozczarowana. „A można inaczej.”: z AI
przymierzasz tort w rozmowie (szkic zmienia się z każdą linią prośby), a na końcu
dostajesz precyzyjną treść zamówienia i obraz dokładnie tego tortu. Puenta obok nich.

Obrazy tortu: cztery przymiarki `tort-etap-1..4.jpg` z generatora obrazów (trener,
ChatGPT, prompt w scenariusz.md; wyjątek od D7 opisany w docs/kryteria-jakosci.md).
Bez plików scena rysuje tort z kształtów.
Podgląd i render: .agents/skills/rezyser-animacji/scripts/podglad.py <ten katalog> [--final]
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "szablony" / "styl"))
from komponenty_manim import *  # noqa: E402,F401,F403
from manim import Circle, Group, ImageMobject, Polygon  # noqa: E402

TU = pathlib.Path(__file__).resolve().parent
ATRAMENT_TXT = "#13294F"

ZAMOWIENIE = [
    ("Tort urodzinowy dla Zosi (6 lat)", True),
    ("2 piętra, 12 porcji", False),
    ("zielony krem, dinozaur na górze", False),
    ("napis „Zosia 6”", False),
    ("bez orzechów (alergia gościa)", False),
    ("odbiór: sobota 10:00", False),
]


class KosztProby(ScenaCyklu):
    # --- postacie i rekwizyty -----------------------------------------
    def postac(self, kolor, x, y=-0.9):
        glowa = Circle(radius=0.32, fill_color=kolor, fill_opacity=1, stroke_width=0).move_to([x, y + 1.0, 0])
        cialo = RoundedRectangle(corner_radius=0.35, width=1.1, height=1.3, fill_color=kolor, fill_opacity=1,
                                 stroke_width=0).move_to([x, y, 0])
        return VGroup(cialo, glowa)

    def chmurka(self, s, rozmiar=28, kolor=MGLA, tlo=GRANAT_3):
        d = self.dymek(s, rozmiar, kolor_tla=tlo, kolor=kolor)
        k1 = Circle(radius=0.09, fill_color=tlo, fill_opacity=1, stroke_width=0).next_to(d, DOWN, buff=0.06).shift(LEFT * 0.3)
        k2 = Circle(radius=0.05, fill_color=tlo, fill_opacity=1, stroke_width=0).next_to(k1, DOWN + LEFT, buff=0.03)
        return VGroup(d, k1, k2)

    def szkic(self, pietra=1, dino=False, bez=False, napis=None, krem=MGLA, skala=1.0):
        g = VGroup()
        dol = RoundedRectangle(corner_radius=0.08, width=2.6, height=0.9, fill_color=krem, fill_opacity=1, stroke_width=0)
        g.add(dol)
        gora = None
        gora_y = dol.get_top()[1]
        if pietra == 2:
            gora = RoundedRectangle(corner_radius=0.08, width=1.7, height=0.75, fill_color=krem, fill_opacity=1,
                                    stroke_width=0).next_to(dol, UP, buff=0)
            g.add(gora)
            gora_y = gora.get_top()[1]
        talerz = RoundedRectangle(corner_radius=0.05, width=3.3, height=0.14, fill_color=STAL, fill_opacity=1,
                                  stroke_width=0).next_to(dol, DOWN, buff=0)
        g.add(talerz)
        if dino:
            pts = [[-0.45, 0, 0], [-0.3, 0.32, 0], [0.05, 0.38, 0], [0.2, 0.62, 0], [0.42, 0.66, 0], [0.45, 0.5, 0],
                   [0.28, 0.42, 0], [0.3, 0.22, 0], [0.18, 0, 0], [0.05, 0.15, 0], [-0.15, 0.12, 0], [-0.25, 0, 0]]
            g.add(Polygon(*pts, fill_color=MIETA, fill_opacity=1, stroke_width=0).move_to([0.2, gora_y + 0.33, 0]))
        if napis:
            g.add(tekst(napis, 24, ATRAMENT_TXT, waga="BOLD").move_to(dol))
        if bez:
            g.add(tekst("bez orzechów", 20, KORAL).next_to(talerz, DOWN, buff=0.12))
        return g.scale(skala)

    def etap(self, nr, wys=3.6):
        """Przymiarka tortu nr 1–4 z generatora obrazów (trener, ChatGPT, 15.12.2026); bez pliku: szkic z kształtów."""
        plik = TU / f"tort-etap-{nr}.jpg"
        if plik.exists():
            return ImageMobject(str(plik)).set_height(wys)
        cechy = [dict(pietra=2), dict(pietra=2, krem="#8FD8B5"), dict(pietra=2, dino=True, krem="#8FD8B5"),
                 dict(pietra=2, dino=True, napis="Zosia 6", krem="#8FD8B5")][nr - 1]
        return self.szkic(**cechy)

    def obraz_tortu(self):
        return self.etap(4, wys=4.2)

    def kartka(self):
        linie = VGroup(*[tekst(s, 28 if g else 26, ATRAMENT_TXT, waga="BOLD" if g else "NORMAL") for s, g in ZAMOWIENIE])
        linie.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        et = tekst("zamówienie", 20, "#5A6884", waga="BOLD")
        tresc = VGroup(et, linie).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        tlo = RoundedRectangle(corner_radius=0.1, width=tresc.width + 0.8, height=tresc.height + 0.7,
                               fill_color=KREDA, fill_opacity=1, stroke_width=0)
        tresc.move_to(tlo)
        return VGroup(tlo, tresc)

    def construct(self):
        self.start()
        y_lada = -1.75

        # 01-hak (0:00–0:04)
        self.beat("01-hak")
        lada = Line([-6.2, y_lada, 0], [6.2, y_lada, 0], color=GRANAT_3, stroke_width=6)
        klientka = self.postac(NIEBIESKI, -4.3)
        cukiernik = self.postac(STAL, 3.6)
        czapka = RoundedRectangle(corner_radius=0.12, width=0.7, height=0.35, fill_color=BIEL, fill_opacity=1,
                                  stroke_width=0).next_to(cukiernik[1], UP, buff=-0.08)
        cukiernik.add(czapka)
        self.play(Create(lada), FadeIn(klientka), FadeIn(cukiernik), run_time=0.9)
        prosba = self.dymek("Poproszę tort.", 34, kolor_tla=NIEBIESKI).next_to(klientka, UP, buff=0.35).shift(RIGHT * 0.9)
        self.play(FadeIn(prosba, shift=DOWN * 0.1), run_time=0.6)
        self.wait(2.5)

        # 02-tydzien (0:04–0:11)
        self.beat("02-tydzien")
        y = -2.7
        dni = ["pon", "wt", "śr", "czw", "pt", "sob"]
        xs = np.linspace(-5.0, 5.0, 6)
        os_ = VGroup(Line([-5.4, y, 0], [5.4, y, 0], color=GRANAT_3, stroke_width=3),
                     *[tekst(d, 22, STAL).move_to([x, y - 0.35, 0]) for x, d in zip(xs, dni)])
        kropka = Dot([xs[0], y, 0], radius=0.11, color=BURSZTYN)
        self.play(FadeIn(os_), FadeIn(kropka), prosba.animate.set_opacity(0.4), run_time=0.6)
        poprz = None
        for i, s in enumerate(["Biszkopt chyba?", "Na ośmioro?"]):
            ch = self.chmurka(s).next_to(cukiernik, UP, buff=0.35).shift(LEFT * 0.6)
            anim = [kropka.animate.move_to([xs[2 + 2 * i], y, 0]), FadeIn(ch, shift=UP * 0.1)]
            if poprz:
                anim.append(FadeOut(poprz))
            self.play(*anim, run_time=1.0, rate_func=rate_functions.linear)
            self.wait(1.9)
            poprz = ch
        self.play(kropka.animate.move_to([xs[-1], y, 0]), FadeOut(poprz), FadeOut(prosba), run_time=0.6)

        # 03-sobota (0:11–0:19)
        self.beat("03-sobota")
        zwykly = self.szkic(napis="Sto lat", skala=1.0).next_to([2.0, y_lada, 0], UP, buff=0)
        self.play(FadeIn(zwykly, shift=LEFT * 0.4), run_time=0.8)
        gotowe = self.dymek("Gotowe! Piękny, prawda?", 30, kolor_tla=GRANAT_3).next_to(cukiernik, UP, buff=0.35).shift(LEFT * 1.2)
        self.play(FadeIn(gotowe), zwykly.animate.shift(LEFT * 2.6), run_time=1.0)
        self.wait(1.2)
        ale = self.chmurka("Ale… to nie ten.", 30, kolor=KORAL).next_to(klientka, UP, buff=0.35).shift(RIGHT * 0.5)
        self.play(FadeIn(ale, shift=UP * 0.1), klientka.animate.shift(DOWN * 0.15).set_opacity(0.7), run_time=0.8)
        self.wait(4.2)

        # 04-inaczej (0:19–0:23)
        self.beat("04-inaczej")
        sklep = VGroup(lada, klientka, cukiernik, zwykly, gotowe, ale, os_, kropka)
        self.play(sklep.animate.scale(0.3).to_corner(UL, buff=0.4).set_opacity(0.35), run_time=1.0)
        inaczej = tekst("A można inaczej.", 60, BIEL)
        self.play(AddTextLetterByLetter(inaczej, time_per_char=0.05), run_time=0.9)
        self.wait(2.1)

        # 05-przymiarka (0:23–0:33): prośba rośnie, obok kolejne przymiarki tortu z generatora obrazów
        self.beat("05-przymiarka")
        panel = PanelProsby("Poproszę tort.", szer=6.6, rozmiar=26).move_to([-3.3, 0.6, 0])
        pasek = PasekJakosci(szer=4.4).move_to([3.5, 2.75, 0])
        szk = self.etap(1).move_to([3.5, -0.15, 0])
        podpis = tekst("obrazy z generatora AI", 18, STAL).next_to(szk, DOWN, buff=0.15)
        self.play(FadeOut(inaczej), FadeOut(sklep), FadeIn(panel), FadeIn(pasek), FadeIn(szk), FadeIn(podpis), run_time=0.6)
        kroki = [  # kubełek, linia prośby, pasek, etap obrazu (None: obraz bez zmian)
            ("forma", "2 piętra, 12 osób, zielony krem", 0.35, 2),
            ("kontekst", "6-latka, kocha dinozaury", 0.6, 3),
            ("zasady", "bez orzechów", 0.8, None),
            ("oczekiwanie", "sobota 10:00, „Zosia 6”", 1.0, 4),
        ]
        for kub, tr, f, nr in kroki:
            anim = [*panel.dodaj(kub, tr), pasek.ustaw(f)]
            if nr:
                nowy = self.etap(nr).move_to(szk)
                anim += [FadeOut(szk), FadeIn(nowy)]
            else:  # zasady nie widać na obrazie, a są w zamówieniu
                nowy = szk
                znak = tekst("bez orzechów", 24, KORAL, waga="BOLD").next_to(szk, UP, buff=0.12).align_to(szk, RIGHT)
                anim.append(FadeIn(znak, shift=DOWN * 0.1))
            self.play(*anim, run_time=0.9)
            szk = nowy
            self.wait(1.38)

        # 06-zamowienie (0:33–0:39)
        self.beat("06-zamowienie")
        kartka = self.kartka().move_to([-3.4, 0.2, 0])
        obraz = self.obraz_tortu().move_to([3.4, 0.2, 0])
        podpis2 = tekst("obraz z generatora AI", 18, STAL).next_to(obraz, DOWN, buff=0.15)
        self.play(FadeOut(panel), FadeOut(pasek), FadeOut(znak), FadeOut(podpis), FadeIn(kartka, shift=UP * 0.2),
                  szk.animate.move_to([3.4, 0.2, 0]).set_height(obraz.height), run_time=0.9)
        self.remove(szk)
        self.add(obraz)
        self.play(FadeIn(podpis2), run_time=0.8)
        self.wait(4.3)

        # 07-puenta (0:39–0:45)
        self.beat("07-puenta")
        para = Group(kartka, obraz, podpis2)
        self.play(para.animate.scale(0.72).move_to([0, 1.25, 0]), run_time=0.8)
        a = tekst("Prompt to nie zaklęcie.", 44, MGLA)
        b = kursywa("To foremka.", 62)
        VGroup(a, b).arrange(RIGHT, buff=0.5).move_to([0, -2.55, 0])
        self.play(Write(a), run_time=1.0)
        self.play(FadeIn(b, shift=UP * 0.15), run_time=0.7)
        self.play(Create(Narozniki(b, buff=0.22)), run_time=0.6)
        self.wait(1.9)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not self.tlo], run_time=1.0)
