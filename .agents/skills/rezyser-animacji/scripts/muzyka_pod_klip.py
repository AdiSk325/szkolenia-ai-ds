#!/usr/bin/env python3
"""Podkłada motyw cyklu (szablony/muzyka/motyw_cyklu.py) pod gotowy klip.

Dobiera formę i tempo do długości klipu, renderuje MIDI przez FluidSynth
i dokleja ścieżkę: atrim do długości klipu, wejście 0,5 s, wygaszenie 3 s,
loudnorm do −32 LUFS (TP −6), czyli domyślnej głośności klipów od 14.12.2026.

Formy (takty pełnej formy z motyw_cyklu.py; szew zawsze po kadencji I w takcie 6):
  najkrotsza: takty 1–6 + 21–24: wstęp, motyw (flet), koda; 10 taktów ≈ 1860/tempo s
              (♩ = 50 → 37 s; pasuje do klipów 31–46 s).
  krotka:     takty 1–6 + 17–24: wstęp, motyw, motyw w pełnej obsadzie, koda;
              14 taktów ≈ 2580/tempo s (♩ = 50 → 52 s; klipy 43–65 s). Motyw słychać dwa razy.
  pelna:      24 takty ≈ 4380/tempo s (♩ = 50 → 88 s; klipy 73–110 s).
Tryb auto wybiera formę, której tempo wypada najbliżej ♩ = 50 (largo 40–60);
poza tym zakresem skrypt ostrzega (wtedy raczej zmień długość klipu, niż przyspieszaj sarabandę).

Użycie:
  python muzyka_pod_klip.py media/podglad/KosztProby-1080p.mp4
  python muzyka_pod_klip.py klip.mp4 --forma pelna --glosnosc -30 --drewno 0.75
Potrzebne: mido, fluidsynth, ffmpeg, soundfont MuseScore General (apt: musescore-general-soundfont).
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
MOTYW = ROOT / "szablony" / "muzyka" / "motyw_cyklu.py"
SOUNDFONTY = [Path("/usr/share/sounds/sf3/MuseScore_General_Full.sf3"),
              Path("/usr/share/sounds/sf3/MuseScore_General.sf3")]
TAKT_TICK = 6 * 240  # takt 3/4 w ósemkach po 240 tickach (TPQ 480 w motyw_cyklu.py)
FORMY = {"najkrotsza": ((1, 6), (21, 24)), "krotka": ((1, 6), (17, 24)), "pelna": ((1, 24),)}


def stala(forma: str) -> float:
    """Sekundy razy tempo: takty po 3 ćwierćnuty, ritardando w dwóch ostatnich (0,92 i 0,8 tempa)."""
    takty = sum(b - a + 1 for a, b in FORMY[forma])
    return 3 * 60 * (takty - 2 + 1 / 0.92 + 1 / 0.8)


def czas_pliku(p: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", str(p)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def skroc_midi(wej: Path, wyj: Path, zostaw):
    """Zostawia wskazane zakresy taktów i skleja je; zamyka nuty przecięte na szwie."""
    import mido

    mid = mido.MidiFile(wej)
    zakresy = [((a - 1) * TAKT_TICK, b * TAKT_TICK) for a, b in zostaw]

    def mapuj(t):
        przes = 0
        for i, (a, b) in enumerate(zakresy):
            if a <= t < b or (t == b and i == len(zakresy) - 1):
                return t - a + przes
            przes += b - a
        return None

    nowy = mido.MidiFile(ticks_per_beat=mid.ticks_per_beat, type=mid.type)
    for tr in mid.tracks:
        abs_t, zdarz, grajace = 0, [], {}
        for msg in tr:
            abs_t += msg.time
            zdarz.append((abs_t, msg))
        out = []
        for t, msg in zdarz:
            nt = mapuj(t)
            klucz = (getattr(msg, "channel", None), getattr(msg, "note", None))
            if msg.type == "note_on" and msg.velocity > 0:
                if nt is None:
                    continue
                grajace[klucz] = next(i for i, (a, b) in enumerate(zakresy) if a <= t < b)
                out.append((nt, msg))
            elif msg.type in ("note_off", "note_on"):
                if klucz not in grajace:
                    continue
                zakres = grajace.pop(klucz)
                a, b = zakresy[zakres]
                if nt is None or not (a <= t <= b):
                    nt = mapuj(b - 1) + 1  # nuta przecięta szwem: koniec na szwie
                out.append((nt, msg))
            elif msg.is_meta and msg.type == "end_of_track":
                continue
            elif nt is not None or t == 0:
                out.append((nt or 0, msg))
        out.sort(key=lambda e: e[0])
        nt_tr, teraz = mido.MidiTrack(), 0
        for t, msg in out:
            nt_tr.append(msg.copy(time=t - teraz))
            teraz = t
        nt_tr.append(mido.MetaMessage("end_of_track", time=0))
        nowy.tracks.append(nt_tr)
    nowy.save(wyj)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("klip", type=Path)
    ap.add_argument("--wyjscie", type=Path, help="domyślnie <klip>-z-muzyka.mp4")
    ap.add_argument("--forma", choices=["auto", *FORMY], default="auto")
    ap.add_argument("--tempo", type=int, help="nadpisuje tempo wyliczone z długości")
    ap.add_argument("--glosnosc", type=float, default=-32.0, help="LUFS (domyślnie −32; pętla ćwiczenia −30)")
    ap.add_argument("--drewno", type=float, default=1.0, help="mnożnik głośności drewna")
    ap.add_argument("--zachowaj-wav", action="store_true", help="zapisz też surową ścieżkę WAV obok klipu")
    a = ap.parse_args()

    dl = czas_pliku(a.klip)
    cel = max(dl - 0.5, 1)
    forma = a.forma if a.forma != "auto" else min(FORMY, key=lambda f: abs(stala(f) / cel - 50))
    tempo = a.tempo or round(stala(forma) / cel)
    print(f"Klip {dl:.1f} s → forma {forma}, ♩ = {tempo} (muzyka ≈ {stala(forma) / tempo:.1f} s)")
    if not 40 <= tempo <= 60:
        print(f"UWAGA: ♩ = {tempo} poza largo 40–60; rozważ inną formę (--forma) albo zmianę długości klipu.")
    sf = next((s for s in SOUNDFONTY if s.exists()), None)
    if sf is None:
        sys.exit("Brak soundfontu MuseScore General (apt-get install musescore-general-soundfont).")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        subprocess.run([sys.executable, str(MOTYW), "--wyjscie", str(tmp), "--tempo", str(tempo),
                        "--drewno", str(a.drewno)], check=True, stdout=subprocess.DEVNULL)
        mid = tmp / "tlo.mid"
        if forma != "pelna":
            skroc_midi(mid, tmp / "forma.mid", FORMY[forma])
            mid = tmp / "forma.mid"
        raw = tmp / "tlo_raw.wav"
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-r", "48000",
                        "-o", "synth.reverb.room-size=0.75", "-o", "synth.reverb.level=0.7",
                        "-F", str(raw), str(sf), str(mid)], check=True)
        wyj = a.wyjscie or a.klip.with_name(a.klip.stem + "-z-muzyka.mp4")
        filtr = (f"[1:a]atrim=0:{dl:.3f},afade=t=in:st=0:d=0.5,afade=t=out:st={max(dl - 3, 0):.3f}:d=3,"
                 f"loudnorm=I={a.glosnosc}:TP=-6:LRA=11[a]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(a.klip), "-i", str(raw),
                        "-filter_complex", filtr, "-map", "0:v", "-map", "[a]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(wyj)], check=True)
        if a.zachowaj_wav:
            (wyj.with_suffix(".wav")).write_bytes(raw.read_bytes())
    print(f"Gotowe: {wyj} ({czas_pliku(wyj):.1f} s, {a.glosnosc:g} LUFS)")


if __name__ == "__main__":
    main()
