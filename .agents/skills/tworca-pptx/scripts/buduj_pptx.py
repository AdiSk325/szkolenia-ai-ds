#!/usr/bin/env python3
"""Buduje prezentację .pptx z pliku specyfikacji talii (YAML albo JSON).

Specyfikacja opisuje slajdy typami (okladka, sekcja, teza, liczba, lista,
porownanie, cwiczenie, zrzut, cytat, zamkniecie). Wygląd bierze z motywu
(assets/motyw.yaml), więc treść i styl są rozdzielone. Notatki prowadzącego
trafiają do notatek prelegenta, źródło i jego oznaczenie do stopki slajdu.
Slajdy z `appendix: true` trafiają na koniec, za slajdem „Appendix”.

Użycie:
  python buduj_pptx.py talia.yaml -o prezentacja.pptx [--motyw motyw.yaml]

Format specyfikacji: references/specyfikacja-talii.md. Przykład: assets/przyklad-talii.yaml.
Wymaga: python-pptx, PyYAML (pip install python-pptx pyyaml).
"""
from __future__ import annotations

import argparse
import json
import sys
import uuid
from pathlib import Path

try:
    import yaml
    from lxml import etree
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.util import Emu, Inches, Pt
except ImportError as e:  # pragma: no cover
    sys.exit(f"Brak biblioteki ({e.name}). Zainstaluj: pip install python-pptx pyyaml")

HERE = Path(__file__).resolve().parent
DEFAULT_THEME = HERE.parent / "assets" / "motyw.yaml"
W, H = Inches(13.333), Inches(7.5)
M = Inches(0.9)  # margines (128 px w talii HTML 1920×1080)
TYPES = {"okladka", "sekcja", "teza", "liczba", "lista", "porownanie", "cwiczenie", "zrzut", "cytat", "zamkniecie"}


def load(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    return json.loads(text) if path.suffix == ".json" else yaml.safe_load(text)


def rgb(hexstr: str) -> RGBColor:
    return RGBColor.from_string(hexstr.lstrip("#").upper())


class Deck:
    def __init__(self, theme: dict):
        self.t = theme
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = W, H
        self.blank = self.prs.slide_layouts[6]
        self.sections: list[tuple[str, list[int]]] = []

    # ---------------------------------------------------------- prymitywy
    def colors(self, dark: bool) -> dict:
        c = self.t["kolory"]
        if dark:
            return dict(bg=c["ciemne_tlo"], fg=c["jasny_tekst"], muted=c["jasny_tekst_2"], accent=c["akcent_na_ciemnym"])
        return dict(bg=c["tlo"], fg=c["tekst"], muted=c["tekst_2"], accent=c["akcent"])

    def new_slide(self, section: str, dark=False):
        s = self.prs.slides.add_slide(self.blank)
        bg = s.background.fill
        bg.solid()
        bg.fore_color.rgb = rgb(self.colors(dark)["bg"])
        sid = s.slide_id
        if not self.sections or self.sections[-1][0] != section:
            self.sections.append((section, []))
        self.sections[-1][1].append(sid)
        return s

    def text(self, slide, name, x, y, w, h, runs, size, color, *, bold=False, head=False, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, italic=False, spacing=1.1, accent=None):
        """runs: str albo lista akapitów (str); **tekst** w akapicie to pogrubienie (w kolorze akcentu, jeśli podany)."""
        tb = slide.shapes.add_textbox(x, y, w, h)
        tb.name = name
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = anchor
        paras = runs if isinstance(runs, list) else [runs]
        for i, para in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = spacing
            if i:
                p.space_before = Pt(size * 0.6)
            parts = str(para).split("**")
            for j, part in enumerate(parts):
                if not part:
                    continue
                r = p.add_run()
                r.text = part
                f = r.font
                f.size = Pt(size)
                f.bold = bold or (j % 2 == 1)
                f.italic = italic
                f.name = self.t["fonty"]["naglowki" if head else "tekst"]
                accent_c = accent or getattr(self, "_accent", None)
                f.color.rgb = rgb(accent_c if (j % 2 == 1 and accent_c) else color)
        return tb

    def chrome(self, slide, d: dict, dark: bool):
        """Nadtytuł (sekcja), stopka ze źródłem i oznaczenie dowodu."""
        c = self.colors(dark)
        # Sekcja porządkuje plik dla prowadzącego; na slajd trafia tylko jawny nadtytuł (S7).
        if d.get("nadtytul"):
            self.text(slide, "nadtytul", M, Inches(0.55), W - 2 * M, Inches(0.4),
                      str(d["nadtytul"]).upper(), 14, c["accent"], bold=True)
        src, tag = d.get("zrodlo"), d.get("oznaczenie")
        if tag:
            label = f"[{tag}]"
            box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, W - M - Inches(2.6), Inches(0.5), Inches(2.6), Inches(0.42))
            box.name = "oznaczenie"
            box.fill.background()
            box.shadow.inherit = False
            box.line.color.rgb = rgb(c["accent"])
            box.line.width = Pt(1.25)
            tf = box.text_frame
            tf.margin_top = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = label
            r.font.size, r.font.bold, r.font.name = Pt(12), True, self.t["fonty"]["tekst"]
            r.font.color.rgb = rgb(c["accent"])
        if src:
            line = f"{src} [{tag}]" if tag else str(src)
            self.text(slide, "zrodlo", M, H - Inches(0.75), W - 2 * M, Inches(0.4), line, 12, c["muted"])
        if d.get("notatki"):
            slide.notes_slide.notes_text_frame.text = str(d["notatki"]).strip()

    # ---------------------------------------------------------- typy slajdów
    def build(self, d: dict, appendix=False):
        typ = d.get("typ", "teza")
        if typ not in TYPES:
            raise SystemExit(f"Nieznany typ slajdu „{typ}”. Dozwolone: {', '.join(sorted(TYPES))}")
        dark = bool(d.get("ciemny", typ in ("teza", "sekcja", "zamkniecie")))
        section = "Appendix" if appendix else str(d.get("sekcja") or "Główna część")
        s = self.new_slide(section, dark)
        c = self.colors(dark)
        self._accent = c["accent"]
        title = d.get("tytul", "")
        top = Inches(1.25)
        body_w = W - 2 * M
        if typ == "okladka":
            self.text(s, "tytul", M, Inches(2.0), body_w, Inches(2.6), title, 66, c["fg"], bold=True, head=True,
                      anchor=MSO_ANCHOR.BOTTOM, spacing=0.95)
            if d.get("tekst"):
                self.text(s, "tekst", M, Inches(4.9), body_w * 0.8, Inches(1.2), d["tekst"], 24, c["muted"])
        elif typ == "sekcja":
            self.text(s, "tytul", M, Inches(2.4), body_w, Inches(2.4), title, 60, c["fg"], bold=True, head=True,
                      anchor=MSO_ANCHOR.MIDDLE, spacing=0.95)
        elif typ in ("teza", "zamkniecie"):
            self.text(s, "tytul", M, Inches(1.6), body_w, Inches(3.4), title, 54, c["fg"], bold=True, head=True,
                      anchor=MSO_ANCHOR.MIDDLE, spacing=1.0)
            if d.get("tekst"):
                self.text(s, "tekst", M, Inches(5.2), body_w * 0.85, Inches(1.2), d["tekst"], 24, c["muted"])
        elif typ == "liczba":
            self.text(s, "liczba", M, Inches(1.4), body_w, Inches(2.6), str(d.get("liczba", "?")), 120, c["accent"],
                      bold=True, head=True, anchor=MSO_ANCHOR.BOTTOM, spacing=0.9)
            self.text(s, "tytul", M, Inches(4.2), body_w * 0.85, Inches(1.6), title, 36, c["fg"], bold=True, head=True)
            if d.get("tekst"):
                self.text(s, "tekst", M, Inches(5.6), body_w * 0.85, Inches(0.9), d["tekst"], 20, c["muted"])
        elif typ in ("lista", "cwiczenie"):
            self.text(s, "tytul", M, top, body_w, Inches(1.6), title, 44, c["fg"], bold=True, head=True, spacing=1.0)
            items = d.get("punkty", [])
            if typ == "cwiczenie":
                items = [f"**{i}.** {x}" for i, x in enumerate(items, 1)]
                if d.get("czas"):
                    self.text(s, "czas", W - M - Inches(3), Inches(6.2), Inches(3), Inches(0.5), f"⏱ {d['czas']}", 20,
                              c["accent"], bold=True, align=PP_ALIGN.RIGHT)
            else:
                items = [f"•  {x}" for x in items]
            self.text(s, "punkty", M, Inches(3.0), body_w * 0.9, Inches(3.4), items, 24, c["fg"], spacing=1.15)
        elif typ == "porownanie":
            self.text(s, "tytul", M, top, body_w, Inches(1.4), title, 40, c["fg"], bold=True, head=True)
            cols = d.get("kolumny", [])[:3] or [{"naglowek": "?", "punkty": []}]
            gap = Inches(0.4)
            cw = int((body_w - gap * (len(cols) - 1)) / len(cols))
            for i, col in enumerate(cols):
                x = M + i * (cw + gap)
                card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(2.9), cw, Inches(3.6))
                card.name = f"karta-{i + 1}"
                card.adjustments[0] = 0.06
                card.fill.solid()
                card.fill.fore_color.rgb = rgb(self.t["kolory"]["karta_ciemna" if dark else "karta"])
                card.line.fill.background()
                card.shadow.inherit = False
                self.text(s, f"karta-{i + 1}-naglowek", x + Inches(0.3), Inches(3.15), cw - Inches(0.6), Inches(0.7),
                          col.get("naglowek", ""), 26, c["accent"], bold=True, head=True)
                self.text(s, f"karta-{i + 1}-tekst", x + Inches(0.3), Inches(3.95), cw - Inches(0.6), Inches(2.4),
                          col.get("punkty", []), 20, c["fg"])
        elif typ == "zrzut":
            self.text(s, "tytul", M, top, body_w, Inches(1.2), title, 36, c["fg"], bold=True, head=True)
            img = d.get("obraz")
            area = (M, Inches(2.6), body_w, Inches(3.9))
            if img and Path(img).exists():
                pic = s.shapes.add_picture(str(img), area[0], area[1], height=area[3])
                if pic.width > area[2]:
                    ratio = area[2] / pic.width
                    pic.width, pic.height = int(area[2]), int(pic.height * ratio)
                pic.left = int(M + (body_w - pic.width) / 2)
                pic.name = "zrzut"
            else:
                ph = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, *area)
                ph.name = "zrzut-do-wstawienia"
                ph.fill.solid()
                ph.fill.fore_color.rgb = rgb(self.t["kolory"]["karta"])
                ph.line.color.rgb = rgb(c["muted"])
                ph.shadow.inherit = False
                ph.text_frame.text = f"[zrzut do wstawienia: {d.get('obraz_opis') or img or d.get('kadr', 'opis kadru')}]"
                for r in ph.text_frame.paragraphs[0].runs:
                    r.font.size, r.font.color.rgb = Pt(20), rgb(c["muted"])
        elif typ == "cytat":
            self.text(s, "cytat", M, Inches(1.6), body_w * 0.9, Inches(3.4), f"„{title}”", 44, c["fg"], head=False,
                      italic=True, anchor=MSO_ANCHOR.MIDDLE)
            if d.get("autor"):
                self.text(s, "autor", M, Inches(5.3), body_w, Inches(0.6), f"— {d['autor']}", 22, c["muted"])
        self.chrome(s, d, dark)
        return s

    # ---------------------------------------------------------- sekcje PowerPoint (p14)
    def write_sections(self):
        P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
        P = "http://schemas.openxmlformats.org/presentationml/2006/main"
        pres = self.prs.part._element
        ext_lst = pres.find(f"{{{P}}}extLst")
        if ext_lst is None:
            ext_lst = etree.SubElement(pres, f"{{{P}}}extLst")
        ext = etree.SubElement(ext_lst, f"{{{P}}}ext", uri="{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
        lst = etree.SubElement(ext, f"{{{P14}}}sectionLst", nsmap={"p14": P14})
        for name, ids in self.sections:
            sec = etree.SubElement(lst, f"{{{P14}}}section", name=name, id="{" + str(uuid.uuid4()).upper() + "}")
            sl = etree.SubElement(sec, f"{{{P14}}}sldIdLst")
            for i in ids:
                etree.SubElement(sl, f"{{{P14}}}sldId", id=str(i))

    def merge_sections(self):
        merged: dict[str, list[int]] = {}
        for name, ids in self.sections:
            merged.setdefault(name, []).extend(ids)
        self.sections = list(merged.items())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    ap.add_argument("--motyw", type=Path, default=DEFAULT_THEME)
    a = ap.parse_args()
    spec = load(a.spec)
    theme = load(a.motyw)
    deck = Deck(theme)
    slides = spec.get("slajdy") or []
    if not slides:
        sys.exit("Specyfikacja nie ma listy „slajdy”.")
    base = a.spec.parent
    for d in slides:
        if d.get("obraz") and not Path(d["obraz"]).is_absolute():
            d["obraz_opis"] = d["obraz"]
            d["obraz"] = str((base / d["obraz"]).resolve())
    main_s = [d for d in slides if not d.get("appendix")]
    app_s = [d for d in slides if d.get("appendix")]
    for d in main_s:
        deck.build(d)
    if app_s:
        deck.build({"typ": "sekcja", "tytul": "Appendix", "sekcja": "Appendix", "notatki": "Slajdy na pytania z sali."}, appendix=True)
        for d in app_s:
            deck.build(d, appendix=True)
    deck.merge_sections()
    deck.write_sections()
    cp = deck.prs.core_properties
    cp.title = spec.get("tytul", "")
    cp.author = spec.get("autor", "")
    cp.language = "pl-PL"
    a.out.parent.mkdir(parents=True, exist_ok=True)
    deck.prs.save(a.out)
    print(f"Zapisano {a.out}: {len(main_s)} slajdów głównych, {len(app_s)} w appendixie.")


if __name__ == "__main__":
    main()
