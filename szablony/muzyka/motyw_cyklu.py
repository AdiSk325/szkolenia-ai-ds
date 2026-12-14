#!/usr/bin/env python3
"""Motyw cyklu szkoleń: barokowe tło muzyczne (pilot, ok. 90 s).

Jedno źródło prawdy dla:
  - partytury (LilyPond -> PDF): pełna partytura i szkic harmoniczny (chorał SATB
    z cyfrowanym basem i funkcjami),
  - nagrania (MIDI -> FluidSynth -> WAV/MP3).

Motyw: 8 dźwięków w ambitusie seksty d''–h'' (G-dur), interwały zwężają się
6↑ 5↓ 4↑ 3↓ 2↑, aż melodia „ląduje” na tonice, a potem westchnienie a''–g''.
To muzyczna wersja myśli cyklu: każda próba zawęża przestrzeń odpowiedzi.

Głosy wewnętrzne (alt, tenor) i sopran w epizodach dobiera przeszukiwanie
z regułami głosoprowadzenia (bez równoległych kwint i oktaw, także przeciwnych,
rozwiązanie septymy i dźwięku prowadzącego, odstępy, dublowania).
Bas, funkcje i melodię motywu napisał kompozytor (tu: ten plik).

Użycie:
  python motyw_cyklu.py --wyjscie build          # .ly, .mid, raport głosoprowadzenia
  lilypond -o build build/partytura.ly build/szkic.ly
  fluidsynth -ni -F build/tlo.wav -r 48000 MuseScore_General.sf3 build/tlo.mid
"""
from __future__ import annotations

import argparse
import itertools
import os
from dataclasses import dataclass, field

import mido

# ---------------------------------------------------------------- wysokości
NAZWY = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11, "H": 11}


def m(n: str) -> int:
    """'F#2' -> numer MIDI (C4 = 60)."""
    litera, reszta = n[0], n[1:]
    alter = 0
    while reszta and reszta[0] in "#b":
        alter += 1 if reszta[0] == "#" else -1
        reszta = reszta[1:]
    return 12 * (int(reszta) + 1) + NAZWY[litera] + alter


JAKOSC = {"maj": (0, 4, 7), "min": (0, 3, 7), "dim": (0, 3, 6), "7": (0, 4, 7, 10)}

TAKT = 6          # 3/4 w ósemkach
TEMPO = 50        # ćwierćnuta = 50 (Largo)


@dataclass
class Akord:
    takt: int                 # numer taktu od 1
    start: int                # w ósemkach od początku taktu
    dl: int                   # w ósemkach
    bas: str
    pryma: str
    jakosc: str
    funkcja: str              # opis dla szkicu (np. "V⁷", "I⁶")
    sopran: str | None = None # stały sopran (melodia motywu); None = dobierz
    lt: str = "F#"            # dźwięk prowadzący bieżącej tonacji
    pedal: bool = False       # bas jako pedał (nie musi należeć do akordu)
    cyfry: str | None = None  # ręczne cyfrowanie (składnia LilyPond)

    @property
    def t0(self) -> int:
        return (self.takt - 1) * TAKT + self.start

    @property
    def pcs(self) -> tuple[int, ...]:
        r = m(self.pryma + "4") % 12
        return tuple((r + i) % 12 for i in JAKOSC[self.jakosc])


def transponuj(nazwa: str, pol: int) -> str:
    """Transpozycja nazwy dźwięku o pol półtonów, pisownia krzyżykowa."""
    w = m(nazwa) + pol
    lit = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][w % 12]
    return f"{lit}{w // 12 - 1}"


def pc_nazwa(nazwa: str) -> str:
    return "".join(ch for ch in nazwa if not ch.isdigit())


# ---------------------------------------------------------------- kompozycja
MOTYW = ["D5", "B5", "E5", "A5", "F#5", "G5", "A5", "G5"]  # rytm: (ćw, pół) x 4
RYTM_MOTYWU = [2, 4, 2, 4, 2, 4, 2, 4]


def motyw_harmonia(takt: int, pol: int = 0, lt: str = "F#", nazwa_t: str = "") -> list[Akord]:
    """Harmonizacja motywu w G-dur (pol = transpozycja w półtonach).

    T.1  I ............ (d''–h'' w obrębie tonicznego akordu, bas stoi)
    T.2  ii  | V⁶       (bas a–fis, ruch przeciwny do skoków melodii)
    T.3  V   | I⁶       (fis'' -> g'': dźwięk prowadzący rozwiązany w sopranie)
    T.4  V⁷  | I        (kadencja doskonała, westchnienie a''–g'')
    """
    t = lambda n: transponuj(n, pol)  # noqa: E731
    s = [t(x) for x in MOTYW]
    a = [
        Akord(takt, 0, 2, t("G2"), pc_nazwa(t("G4")), "maj", "I", s[0], lt),
        Akord(takt, 2, 4, t("G2"), pc_nazwa(t("G4")), "maj", "I", s[1], lt),
        Akord(takt + 1, 0, 2, t("A2"), pc_nazwa(t("A4")), "min", "ii", s[2], lt),
        Akord(takt + 1, 2, 4, t("F#2"), pc_nazwa(t("D4")), "maj", "V⁶", s[3], lt),
        Akord(takt + 2, 0, 2, t("D3"), pc_nazwa(t("D4")), "maj", "V", s[4], lt),
        Akord(takt + 2, 2, 4, t("B2"), pc_nazwa(t("G4")), "maj", "I⁶", s[5], lt),
        Akord(takt + 3, 0, 2, t("D3"), pc_nazwa(t("D4")), "7", "V⁷", s[6], lt),
        Akord(takt + 3, 2, 4, t("G2"), pc_nazwa(t("G4")), "maj", "I", s[7], lt),
    ]
    if nazwa_t:
        a[0].funkcja = f"{nazwa_t}: I"
    return a


def plan() -> list[Akord]:
    A = Akord
    p: list[Akord] = []
    # 1–2 wstęp: smyczki i klawesyn
    p += [
        A(1, 0, 6, "G2", "G", "maj", "G: I"),
        A(2, 0, 2, "C3", "C", "maj", "IV"),
        A(2, 2, 4, "D3", "D", "7", "V⁷"),
    ]
    # 3–6 motyw w G-dur: flet
    p += motyw_harmonia(3)
    # 7–8 łącznik do D-dur: vi = ii(D) -> V⁷(D)
    p += [
        A(7, 0, 6, "E2", "E", "min", "vi = D: ii"),
        A(8, 0, 6, "A2", "A", "7", "V⁷", lt="C#"),
    ]
    # 9–12 motyw w D-dur (dominanta): obój
    p += motyw_harmonia(9, pol=-5, lt="C#", nazwa_t="D")
    # 13–16 epizod przez e-moll i powrót do G
    p += [
        A(13, 0, 2, "D#2", "B", "7", "e: V⁶₅", lt="D#"),
        A(13, 2, 4, "E2", "E", "min", "i", lt="D#"),
        A(14, 0, 2, "A2", "A", "min", "iv", lt="D#"),
        A(14, 2, 4, "B2", "B", "7", "V⁷", lt="D#"),
        A(15, 0, 2, "E2", "E", "min", "i = G: vi"),
        A(15, 2, 4, "A2", "A", "min", "ii"),
        A(16, 0, 2, "C3", "A", "min", "ii⁶"),
        A(16, 2, 4, "D3", "D", "7", "V⁷"),
    ]
    # 17–20 powrót motywu: flet (obój w głosie altu, I skrzypce unisono z fletem)
    p += motyw_harmonia(17, nazwa_t="G")
    # 21–24 koda na pedale toniki
    p += [
        A(21, 0, 6, "G2", "C", "maj", "IV⁶₄", cyfry="<6 4>"),
        A(22, 0, 6, "G2", "G", "maj", "I"),
        A(23, 0, 2, "G2", "D", "maj", "V (pedał)", sopran="A5", pedal=True, cyfry="<9 7>"),
        A(23, 2, 4, "G2", "G", "maj", "I", sopran="G5"),
        A(24, 0, 6, "G2", "G", "maj", "I", sopran="G5"),
    ]
    return p


# ---------------------------------------------------------------- głosoprowadzenie
ZAKRES_S = (m("B4"), m("A5"))
ZAKRES_A = (m("G3"), m("D5"))
ZAKRES_T = (m("C3"), m("G4"))
TWARDY = 10_000


def koszt_akordu(a: Akord, s: int, al: int, t: int) -> float:
    b = m(a.bas)
    if not (s > al > t > b) and not (a.pedal and s > al > t):
        return TWARDY
    if s - al > 12 or al - t > 12:
        return TWARDY
    pcs = a.pcs
    gora = [s, al, t] if a.pedal else [s, al, t, b]
    obecne = [x % 12 for x in gora]
    if any(x not in pcs for x in obecne):
        return TWARDY
    pryma, tercja = pcs[0], pcs[1]
    c = 0.0
    if pryma not in obecne or tercja not in obecne:
        return TWARDY
    if len(pcs) == 4 and pcs[3] not in obecne:
        return TWARDY  # septyma musi być
    if pcs[2] not in obecne:
        c += 2.5       # brak kwinty: dopuszczalny, ale gorzej
    lt = m(a.lt + "4") % 12
    if obecne.count(lt) > 1 and lt in pcs:
        return TWARDY  # podwojony dźwięk prowadzący
    if len(pcs) == 4 and obecne.count(pcs[3]) > 1:
        return TWARDY  # podwojona septyma
    # dublowanie
    bas_pc = b % 12
    if not a.pedal:
        if bas_pc == pcs[2] and len(pcs) == 3:      # kwartsekstakord: dubluj bas
            if obecne.count(bas_pc) < 2:
                c += 3
        elif bas_pc == pryma and len(pcs) == 3 and obecne.count(tercja) > 1:
            c += 1.5
        elif bas_pc == tercja and len(pcs) == 3 and obecne.count(tercja) > 1:
            c += 1.5      # sekstakord: nie dubluj tercji w basie
    if t - b > 19 and not a.pedal:
        c += 1.5
    if s == al or al == t:
        c += 5
    return c


def ruch(a0: Akord, v0: tuple[int, int, int, int], a1: Akord, v1: tuple[int, int, int, int]) -> float:
    """Koszt przejścia między głosami (S, A, T, B)."""
    c = 0.0
    for i, j in itertools.combinations(range(4), 2):
        if (a0.pedal or a1.pedal) and 3 in (i, j):
            continue
        p0, p1 = (v0[i] - v0[j]) % 12, (v1[i] - v1[j]) % 12
        ruszyly = v0[i] != v1[i] and v0[j] != v1[j]
        if ruszyly and p0 == p1 and p0 in (0, 7):
            return TWARDY  # kwinty/oktawy równoległe lub przeciwne
    # ukryte oktawy/kwinty w głosach skrajnych przy skoku sopranu
    ds, db = v1[0] - v0[0], v1[3] - v0[3]
    zmiana = (a0.sopran is None) != (a1.sopran is None)  # sopran przechodzi do innego instrumentu
    if ds * db > 0 and (v1[0] - v1[3]) % 12 in (0, 7) and abs(ds) > 2 and not (a0.pedal or a1.pedal or zmiana):
        c += 40
    # bez trytonu i skoków zwiększonych w żadnym głosie
    for k in range(3):
        if abs(v1[k] - v0[k]) == 6 and (k > 0 or a1.sopran is None):
            return TWARDY
    # gładkość głosów wewnętrznych
    for k in (1, 2):
        d = abs(v1[k] - v0[k])
        c += d * 0.6
        if d > 7:
            c += 8
        elif d > 4:
            c += 2
    # sopran dobierany: gładko, bez dużych skoków
    if a1.sopran is None:
        d = abs(v1[0] - v0[0])
        c += d * 0.9 + (6 if d > 5 else 0)
    # septyma rozwiązana w dół o sekundę
    if len(a0.pcs) == 4 and (a0.pryma, a0.jakosc) != (a1.pryma, a1.jakosc):
        sept = a0.pcs[3]
        for k in range(3):
            if v0[k] % 12 == sept and not (-2 <= v1[k] - v0[k] <= -1):
                c += 60
    # dźwięk prowadzący w dominancie -> tonika: w górę (w głosach wewnętrznych łagodniej)
    lt = m(a0.lt + "4") % 12
    if lt in a0.pcs and (a0.pcs[0] - lt) % 12 in (8, 5, 1) and (a1.pcs[0] - lt) % 12 == 1:
        for k in range(3):
            if v0[k] % 12 == lt and v1[k] - v0[k] != 1:
                c += 25 if k == 0 else 6
    return c


def harmonizuj(akordy: list[Akord]) -> list[tuple[int, int, int, int]]:
    kandydaci = []
    for a in akordy:
        ss = [m(a.sopran)] if a.sopran else list(range(*ZAKRES_S))
        stany = []
        for s in ss:
            for al in range(ZAKRES_A[0], ZAKRES_A[1] + 1):
                for t in range(ZAKRES_T[0], ZAKRES_T[1] + 1):
                    c = koszt_akordu(a, s, al, t)
                    if c < TWARDY:
                        stany.append(((s, al, t, m(a.bas)), c))
        if not stany:
            raise SystemExit(f"Brak układu dla taktu {a.takt}, {a.funkcja}")
        kandydaci.append(stany)
    # programowanie dynamiczne
    najl = [{v: (c, None) for v, c in kandydaci[0]}]
    for i in range(1, len(akordy)):
        warstwa = {}
        for v1, c1 in kandydaci[i]:
            best = (float("inf"), None)
            for v0, (c0, _) in najl[-1].items():
                r = ruch(akordy[i - 1], v0, akordy[i], v1)
                if r >= TWARDY:
                    continue
                tot = c0 + r + c1
                if tot < best[0]:
                    best = (tot, v0)
            if best[1] is not None:
                warstwa[v1] = best
        if not warstwa:
            raise SystemExit(f"Brak poprawnego przejścia do taktu {akordy[i].takt}")
        najl.append(warstwa)
    v = min(najl[-1], key=lambda k: najl[-1][k][0])
    wynik = [v]
    for i in range(len(akordy) - 1, 0, -1):
        v = najl[i][v][1]
        wynik.append(v)
    return wynik[::-1]


def sprawdz(akordy, glosy) -> list[str]:
    """Niezależny raport: kwinty/oktawy równoległe i przeciwne, krzyżowania."""
    uwagi = []
    nazwy = "SATB"
    for n in range(1, len(akordy)):
        a0, a1, v0, v1 = akordy[n - 1], akordy[n], glosy[n - 1], glosy[n]
        for i, j in itertools.combinations(range(4), 2):
            if (a0.pedal or a1.pedal) and j == 3:
                continue
            p0, p1 = (v0[i] - v0[j]) % 12, (v1[i] - v1[j]) % 12
            if v0[i] != v1[i] and v0[j] != v1[j] and p0 == p1 and p0 in (0, 7):
                uwagi.append(f"t.{a1.takt}: {'oktawy' if p0 == 0 else 'kwinty'} {nazwy[i]}-{nazwy[j]}")
    return uwagi


# ---------------------------------------------------------------- linie instrumentów
@dataclass
class Linia:
    nazwa: str
    nuty: list = field(default_factory=list)  # (start, dl, midi)

    def dodaj(self, t0, dl, p):
        self.nuty.append((t0, dl, p))

    def scal(self, przez_takty=True):
        """Łączy powtórzone dźwięki w jeden wydłużony (smyczki trzymają wspólne)."""
        out = []
        for t0, dl, p in sorted(self.nuty):
            if out and out[-1][2] == p and out[-1][0] + out[-1][1] == t0:
                if przez_takty or (out[-1][0] // TAKT == t0 // TAKT):
                    out[-1] = (out[-1][0], out[-1][1] + dl, p)
                    continue
            out.append((t0, dl, p))
        self.nuty = out
        return self


def melodia_motywu(takt: int, pol: int = 0):
    t0 = (takt - 1) * TAKT
    out = []
    for n, d in zip(MOTYW, RYTM_MOTYWU):
        out.append((t0, d, m(transponuj(n, pol))))
        t0 += d
    return out


SEKCJE_MOTYWU = {3: ("Flauto", 0), 9: ("Oboe", -5), 17: ("Flauto", 0)}


def instrumenty(akordy, glosy):
    L = {k: Linia(k) for k in ["Flauto", "Oboe", "Fagotto", "Cembalo", "Violino I",
                               "Violino II", "Viola", "Violoncello", "Contrabbasso"]}
    w_motywie = set()
    for takt, (instr, pol) in SEKCJE_MOTYWU.items():
        for t0, d, p in melodia_motywu(takt, pol):
            L[instr].dodaj(t0, d, p)
        w_motywie |= set(range(takt, takt + 4))
    # powrót: I skrzypce unisono z fletem, obój dubluje alt
    for t0, d, p in melodia_motywu(17):
        L["Violino I"].dodaj(t0, d, p)
    for a, v in zip(akordy, glosy):
        s, al, t, b = v
        if a.takt not in w_motywie and a.takt < 23:
            L["Violino I"].dodaj(a.t0, a.dl, s)
        if a.takt >= 23:
            L["Flauto"].dodaj(a.t0, a.dl, s)
        L["Violino II"].dodaj(a.t0, a.dl, al)
        L["Viola"].dodaj(a.t0, a.dl, t)
        L["Violoncello"].dodaj(a.t0, a.dl, b)
        L["Contrabbasso"].dodaj(a.t0, a.dl, b - 12 if b - 12 >= m("E1") else b)
        if 17 <= a.takt <= 20:
            L["Oboe"].dodaj(a.t0, a.dl, al)
        if a.takt >= 13:
            L["Fagotto"].dodaj(a.t0, a.dl, b)
    for k in L:
        if k not in ("Flauto", "Oboe", "Cembalo"):
            L[k].scal()
    L["Flauto"].scal()
    return L


def cembalo(akordy, glosy):
    """Realizacja continuo: w motywie akordy łamane w rozkładzie (arpeggiando),
    we wstępie, epizodach i kodzie spokojne ósemki."""
    zdarzenia = []  # (start w ósemkach (float), dl, midi, vel)
    w_motywie = set()
    for takt in SEKCJE_MOTYWU:
        w_motywie |= set(range(takt, takt + 4))
    for a, v in zip(akordy, glosy):
        b = m(a.bas)
        pcs = a.pcs
        prawa = sorted({p for p in range(m("D4"), m("D5") + 1) if p % 12 in pcs})[:4]
        lewa = [b] + ([b - 12] if b - 12 >= m("C2") and a.takt in (1, 24) else [])
        if a.takt in w_motywie or a.dl < 6:
            for k, p in enumerate(lewa + prawa):
                zdarzenia.append((a.t0 + k * 0.12, a.dl - k * 0.12, p, 44 if k else 50))
        else:
            wzor = [b] + prawa[:3] + [prawa[min(3, len(prawa) - 1)], prawa[1]]
            for k, p in enumerate(wzor):
                zdarzenia.append((a.t0 + k, 1.0, p, 48 if k == 0 else 40))
            for p in lewa[1:]:
                zdarzenia.append((a.t0, 6, p, 40))
    return zdarzenia


# ---------------------------------------------------------------- MIDI
PROGRAM = {  # General MIDI
    "Flauto": 73, "Oboe": 68, "Fagotto": 70, "Cembalo": 6,
    "Violino I": 48, "Violino II": 48, "Viola": 48, "Violoncello": 42, "Contrabbasso": 43,
}
GLOSNOSC = {  # CC7: miks „piano, w tle”
    "Flauto": 84, "Oboe": 70, "Fagotto": 52, "Cembalo": 86,
    "Violino I": 70, "Violino II": 66, "Viola": 64, "Violoncello": 68, "Contrabbasso": 50,
}
PANORAMA = {
    "Flauto": 52, "Oboe": 76, "Fagotto": 72, "Cembalo": 40,
    "Violino I": 34, "Violino II": 48, "Viola": 80, "Violoncello": 92, "Contrabbasso": 96,
}
TPQ = 480
OSEMKA = TPQ // 2


def tempo_w(t_osemki: float) -> int:
    """Tempo (ćwierćnuta/min) z ritardando w dwóch ostatnich taktach."""
    takt = int(t_osemki // TAKT) + 1
    return {23: round(TEMPO * 0.92), 24: round(TEMPO * 0.8)}.get(takt, TEMPO)


def zapisz_midi(L, cemb, sciezka, drewno=1.0):
    mid = mido.MidiFile(ticks_per_beat=TPQ)
    tr0 = mido.MidiTrack()
    mid.tracks.append(tr0)
    tr0.append(mido.MetaMessage("time_signature", numerator=3, denominator=4, time=0))
    poprz = None
    zdarz_tempo = []
    for takt in range(1, 26):
        bpm = tempo_w((takt - 1) * TAKT)
        if bpm != poprz:
            zdarz_tempo.append(((takt - 1) * TAKT * OSEMKA, bpm))
            poprz = bpm
    t_last = 0
    for tick, bpm in zdarz_tempo:
        tr0.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=tick - t_last))
        t_last = tick

    for kanal, nazwa in enumerate(["Flauto", "Oboe", "Fagotto", "Cembalo", "Violino I",
                                   "Violino II", "Viola", "Violoncello", "Contrabbasso"]):
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("track_name", name=nazwa, time=0))
        ev = [(0, 0, mido.Message("program_change", channel=kanal, program=PROGRAM[nazwa]))]
        glos = GLOSNOSC[nazwa] * (drewno if nazwa in ("Flauto", "Oboe", "Fagotto") else 1.0)
        ev.append((0, 1, mido.Message("control_change", channel=kanal, control=7, value=min(127, int(glos)))))
        ev.append((0, 1, mido.Message("control_change", channel=kanal, control=10, value=PANORAMA[nazwa])))
        ev.append((0, 1, mido.Message("control_change", channel=kanal, control=91, value=80)))
        ev.append((0, 1, mido.Message("control_change", channel=kanal, control=93, value=20)))
        if nazwa == "Cembalo":
            for t0, dl, p, vel in cemb:
                a, b = int(t0 * OSEMKA), int((t0 + dl) * OSEMKA) - 10
                ev.append((a, 3, mido.Message("note_on", channel=kanal, note=p, velocity=vel)))
                ev.append((b, 2, mido.Message("note_off", channel=kanal, note=p, velocity=0)))
        else:
            dete = nazwa in ("Flauto", "Oboe", "Fagotto")
            for t0, dl, p in L[nazwa].nuty:
                a, b = t0 * OSEMKA, (t0 + dl) * OSEMKA
                vel = 52 if dete else 46
                ev.append((a, 3, mido.Message("note_on", channel=kanal, note=p, velocity=vel)))
                ev.append((b - (30 if dete else 0), 2, mido.Message("note_off", channel=kanal, note=p, velocity=0)))
                # messa di voce: łagodne narastanie i wygaszanie (CC11)
                kroki = 12
                for k in range(kroki + 1):
                    x = k / kroki
                    szczyt = 0.4
                    obw = x / szczyt if x < szczyt else (1 - x) / (1 - szczyt)
                    val = int(78 + 26 * obw) if dete else int(84 + 18 * obw)
                    ev.append((a + int(x * (b - a - 20)), 1,
                               mido.Message("control_change", channel=kanal, control=11, value=val)))
        ev.sort(key=lambda e: (e[0], e[1]))
        teraz = 0
        for tick, _, msg in ev:
            tr.append(msg.copy(time=tick - teraz))
            teraz = tick
    mid.save(sciezka)


# ---------------------------------------------------------------- LilyPond
LILY = ["c", "cis", "d", "dis", "e", "f", "fis", "g", "gis", "a", "ais", "b"]
DL = {1: "8", 2: "4", 3: "4.", 4: "2", 6: "2."}


def ly_nuta(p: int) -> str:
    okt = p // 12 - 1 - 3
    return LILY[p % 12] + ("'" * okt if okt > 0 else "," * (-okt))


def ly_linia(nuty, takty=24) -> str:
    """Nuty (start, dl, midi) w ósemkach -> tekst LilyPond z pauzami i łukami."""
    out, t = [], 0
    koniec = takty * TAKT
    nuty = sorted(nuty)

    def wypelnij(od, do, wyraz, tie=False):
        kaw = []
        x = od
        while x < do:
            gran = (x // TAKT + 1) * TAKT
            d = min(do, gran) - x
            # rozkład d na dostępne wartości (od początku taktu)
            while d > 0:
                for kand in (6, 4, 3, 2, 1):
                    if kand <= d and (kand != 4 or x % TAKT in (0, 2)) and (kand != 3 or x % 2 == 0):
                        kaw.append((x, kand))
                        x += kand
                        d -= kand
                        break
        teksty = []
        for k, (x0, d0) in enumerate(kaw):
            if wyraz is None:
                teksty.append(("R1*3/4" if d0 == 6 and x0 % TAKT == 0 else "r" + DL[d0]))
            else:
                teksty.append(wyraz + DL[d0] + ("~" if k < len(kaw) - 1 else ""))
        return teksty

    for t0, dl, p in nuty:
        if t0 > t:
            out += wypelnij(t, t0, None)
        out += wypelnij(t0, t0 + dl, ly_nuta(p))
        t = t0 + dl
    if t < koniec:
        out += wypelnij(t, koniec, None)
    return " ".join(out)


def cyfrowanie(a: Akord) -> str:
    if a.cyfry:
        return a.cyfry
    pcs = a.pcs
    b = m(a.bas) % 12
    inw = pcs.index(b)
    if len(pcs) == 3:
        f = ["", "6", "6 4"][inw]
    else:
        f = ["7", "6 5", "4 3", "4 2"][inw]
    # znaki chromatyczne względem G-dur (fis)
    diatonika = {0, 2, 4, 6, 7, 9, 11}
    dod = []
    for pc in pcs:
        if pc not in diatonika and pc != b:
            iv = (pc - b) % 12
            num = {3: 3, 4: 3, 8: 6, 9: 6, 7: 5, 6: 5, 10: 7, 11: 7, 5: 4, 2: 2, 1: 2}[iv]
            if str(num) in f.split():
                f = " ".join(x + "+" if x == str(num) else x for x in f.split())
            else:
                dod.append("_+")
    tekst = " ".join([x for x in [f] + dod if x])
    return f"<{tekst}>" if tekst else ""


def ly_cyfry(akordy) -> str:
    out = []
    for a in akordy:
        c = cyfrowanie(a)
        out.append((c if c else "s") + DL[a.dl] if c else "s" + DL[a.dl])
    return " ".join(out)


NAGLOWEK = r"""\version "2.24.0"
\header {
  title = "Motyw cyklu"
  subtitle = "Largo dla smyczków, klawesynu i drewna (pilot tła, ok. 90 s)"
  composer = "Szkolenia AI, 2026"
  tagline = ##f
}
"""

GLOBAL = r"""global = { \key g \major \time 3/4 \tempo "Largo" 4 = 50 }"""


def partytura(L, akordy) -> str:
    def staff(nazwa, krotka, klucz, nuty, dyn="\\p"):
        tekst = ly_linia(nuty)
        # dynamika przy pierwszej nucie
        czesci = tekst.split(" ")
        for i, c in enumerate(czesci):
            if not c.startswith("R") and not c.startswith("r"):
                czesci[i] = c + dyn
                break
        return (f'\\new Staff \\with {{ instrumentName = "{nazwa}" shortInstrumentName = "{krotka}" }} '
                f'{{ \\global \\clef {klucz} {" ".join(czesci)} \\bar "|." }}')

    cemb_bas = [(a.t0, a.dl, m(a.bas)) for a in akordy]
    cemb = Linia("c")
    for x in cemb_bas:
        cemb.dodaj(*x)
    cemb.scal(przez_takty=False)
    cembalo_staff = (
        '\\new Staff \\with { instrumentName = "Cembalo" shortInstrumentName = "Cemb." } '
        f'<< {{ \\global \\clef bass {ly_linia([(a.t0, a.dl, m(a.bas)) for a in akordy])} \\bar "|." }} '
        f'\\figuremode {{ {ly_cyfry(akordy)} }} >>'
    )
    smyczki = [
        staff("Violino I", "Vl. I", "treble", L["Violino I"].nuty),
        staff("Violino II", "Vl. II", "treble", L["Violino II"].nuty),
        staff("Viola", "Va.", "alto", L["Viola"].nuty),
        staff("Violoncello e Contrabbasso", "Vc. Cb.", "bass", L["Violoncello"].nuty),
    ]
    drewno = [
        staff("Flauto", "Fl.", "treble", L["Flauto"].nuty, "\\p"),
        staff("Oboe", "Ob.", "treble", L["Oboe"].nuty, "\\p"),
        staff("Fagotto", "Fg.", "bass", L["Fagotto"].nuty, "\\pp"),
    ]
    znaczniki = r"""
\new Dynamics { s2.*2 s2.^\markup \bold "Motyw (G)" s2.*5 s2.^\markup \bold "Motyw (D)" s2.*7 s2.^\markup \bold "Motyw (G)" s2.*3 s2.^\markup \bold "Koda" }
"""
    return NAGLOWEK + GLOBAL + r"""
\paper { #(set-paper-size "a4") left-margin = 12\mm right-margin = 10\mm }
\layout { \context { \Score \override BarNumber.break-visibility = ##(#t #t #t) } }
\score {
  <<
""" + znaczniki + r"""
    \new StaffGroup << """ + "\n".join(drewno) + r""" >>
    """ + cembalo_staff + r"""
    \new StaffGroup << """ + "\n".join(smyczki) + r""" >>
  >>
  \layout { }
}
"""


def szkic(akordy, glosy) -> str:
    S = [(a.t0, a.dl, v[0]) for a, v in zip(akordy, glosy)]
    A = [(a.t0, a.dl, v[1]) for a, v in zip(akordy, glosy)]
    T = [(a.t0, a.dl, v[2]) for a, v in zip(akordy, glosy)]
    B = [(a.t0, a.dl, v[3]) for a, v in zip(akordy, glosy)]
    funkcje = " ".join(f'"{a.funkcja}"{DL[a.dl]}' for a in akordy)
    motyw = " ".join(ly_nuta(m(n)) + DL[d] for n, d in zip(MOTYW, RYTM_MOTYWU))
    interwaly = ' _ "6↑" "5↓" "4↑" "3↓" "2↑" "2↑" "2↓"'
    return NAGLOWEK.replace("Largo dla smyczków, klawesynu i drewna (pilot tła, ok. 90 s)",
                            "Motyw i szkic harmoniczny (chorał SATB, cyfrowany bas, funkcje)") + GLOBAL + r"""
\paper { #(set-paper-size "a4") }
\markup \vspace #1
\markup \bold "1. Motyw: 8 dźwięków, ambitus seksty (d''–h''), interwały zwężają się 6–5–4–3–2"
\score {
  <<
    \new Staff { \global \clef treble """ + motyw + r""" \bar "|." }
    \addlyrics { \override LyricText.font-size = #-1 """ + interwaly + r""" }
  >>
  \layout { indent = 0 }
}
\markup \vspace #1
\markup \bold "2. Szkielet całego utworu: chorał czterogłosowy, funkcje i cyfrowany bas"
\score {
  <<
    \new PianoStaff <<
      \new Staff << \global \clef treble
        \new Voice { \voiceOne """ + ly_linia(S) + r""" \bar "|." }
        \new Voice { \voiceTwo """ + ly_linia(A) + r""" } >>
      \new Staff << \global \clef bass
        \new Voice = "bas" { \voiceOne """ + ly_linia(T) + r""" }
        \new Voice = "b" { \voiceTwo """ + ly_linia(B) + r""" } >>
      \new Lyrics \with { alignBelowContext = "bas" } \lyricmode { \override LyricText.font-size = #-2 """ + funkcje + r""" }
      \new FiguredBass \figuremode { """ + ly_cyfry(akordy) + r""" }
    >>
  >>
  \layout { indent = 0 }
}
"""


# ---------------------------------------------------------------- main
def main():
    global TEMPO
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--wyjscie", default="build")
    ap.add_argument("--tempo", type=int, default=TEMPO,
                    help="ćwierćnuty na minutę (dopasowanie do długości klipu: 24 takty ≈ 4400/tempo s)")
    ap.add_argument("--drewno", type=float, default=1.0,
                    help="mnożnik głośności drewna (np. 0.75 w wersji pod ćwiczenie)")
    args = ap.parse_args()
    TEMPO = args.tempo
    os.makedirs(args.wyjscie, exist_ok=True)
    akordy = plan()
    glosy = harmonizuj(akordy)
    uwagi = sprawdz(akordy, glosy)
    raport = [f"t.{a.takt}.{a.start // 2 + 1}  {a.funkcja:14s} S={v[0]} A={v[1]} T={v[2]} B={v[3]}"
              for a, v in zip(akordy, glosy)]
    raport.append("Uwagi: " + ("; ".join(uwagi) if uwagi else "brak równoległych kwint i oktaw"))
    with open(os.path.join(args.wyjscie, "glosoprowadzenie.txt"), "w") as f:
        f.write("\n".join(raport) + "\n")
    print("\n".join(raport[-3:]))
    L = instrumenty(akordy, glosy)
    cemb = cembalo(akordy, glosy)
    zapisz_midi(L, cemb, os.path.join(args.wyjscie, "tlo.mid"), args.drewno)
    with open(os.path.join(args.wyjscie, "partytura.ly"), "w") as f:
        f.write(partytura(L, akordy))
    with open(os.path.join(args.wyjscie, "szkic.ly"), "w") as f:
        f.write(szkic(akordy, glosy))


if __name__ == "__main__":
    main()
