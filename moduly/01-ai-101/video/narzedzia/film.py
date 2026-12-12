#!/usr/bin/env python3
"""Składanie filmu „AI 101 w 5 minut”.

Polecenia (uruchamiaj z dowolnego miejsca):

  python film.py tts                      tymczasowy lektor z syntezatora (espeak-ng + mbrola pl1), tylko do sprawdzenia timingu
  python film.py timing [źródło]          liczy czasy scen i zdań, zapisuje zrodlo/timing.js, wyjscie/napisy.srt, scenariusz.md
  python film.py render [--szybko]        renderuje obraz do wyjscie/film-bez-dzwieku.mp4
  python film.py polacz [źródło]          łączy obraz z nagraniem w wyjscie/film-z-lektorem.mp4
  python film.py wszystko [źródło]        timing + render + polacz

Źródła czasu (to samo dla timing, polacz i wszystko):

  --nagrania DIR        jeden plik na scenę: DIR/01-pokaz.wav, DIR/02-teza.wav, ... (wav, mp3, m4a, flac).
                        Scena trwa tyle, ile nagranie, plus zapas. Granice zdań wykrywane z pauz w nagraniu.
  --lektor PLIK --etykiety ETYKIETY.txt
                        jedno długie nagranie i etykiety z Audacity (Plik > Eksportuj > Eksportuj etykiety).
                        Etykieta w miejscu startu każdej sceny, tekst etykiety = numer sceny (np. 03).
                        Opcjonalnie etykiety zdań: 03.2 = start 2. zdania sceny 3.
  (brak)                czasy z tymczasowego lektora (wyjscie/tts), a bez niego z liczby znaków.
  --tempo 0.9           mnożnik czasu dla trybu bez nagrań (0.9 = szybciej, 1.1 = wolniej).
"""
import argparse, json, math, re, shutil, subprocess, sys, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'zrodlo'
OUT = ROOT / 'wyjscie'
TTS = OUT / 'tts'
AUDIO_EXT = ('.wav', '.mp3', '.m4a', '.flac', '.ogg', '.aac')
CHARS_PER_SEC = 13.5   # tempo spokojnej polskiej narracji, około 140 słów na minutę
LEAD_IN = 0.4          # cisza przed pierwszym zdaniem sceny


def load():
    return json.loads((SRC / 'sceny.json').read_text(encoding='utf-8'))


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def duration(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                         check=True, capture_output=True, text=True).stdout.strip()
    return float(out)


def silences(path, noise='-35dB', min_d=0.25):
    """Pauzy w nagraniu: lista (start, koniec)."""
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(path), '-af', f'silencedetect=noise={noise}:d={min_d}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    return list(zip(starts, ends))


def speech_bounds(path):
    """Początek i koniec mowy (bez ciszy na brzegach)."""
    total = duration(path)
    s = silences(path, min_d=0.1)
    start, end = 0.0, total
    if s and s[0][0] <= 0.05:
        start = s[0][1]
    if s and s[-1][1] >= total - 0.05:
        end = s[-1][0]
    return start, end, total


# ---------------------------------------------------------------- TTS

def cmd_tts(a):
    if not shutil.which('espeak-ng'):
        sys.exit('Brak espeak-ng. Linux: apt install espeak-ng. To tylko tymczasowy lektor, nie jest potrzebny do nagrań.')
    voice = 'pl'  # mbrola pl1 gubi część głosek, zwykły głos espeak jest pewniejszy
    TTS.mkdir(parents=True, exist_ok=True)
    data = load()
    for sc in data['sceny']:
        for i, zd in enumerate(sc['narracja'], 1):
            f = TTS / f"{sc['id']}_{i}.wav"
            run(['espeak-ng', '-v', voice, '-s', str(a.szybkosc), '-w', str(f), zd])
    print(f'Tymczasowy lektor ({voice}) w {TTS}. To tylko podkład do sprawdzenia timingu.')


# ---------------------------------------------------------------- timing

def sentence_weights(sc):
    """Względna długość zdań: z TTS, jeśli jest, inaczej z liczby znaków."""
    w = []
    for i, zd in enumerate(sc['narracja'], 1):
        f = TTS / f"{sc['id']}_{i}.wav"
        w.append(speech_len(f) if f.exists() else len(zd) / CHARS_PER_SEC)
    return w


def speech_len(f):
    s, e, _ = speech_bounds(f)
    return max(0.2, e - s)


def split_by_pauses(audio, offset, length, weights):
    """Dzieli mowę na zdania: oczekiwane granice z proporcji, dociągnięte do najbliższych pauz."""
    total_w = sum(weights)
    cuts, acc = [], 0.0
    for w in weights[:-1]:
        acc += w
        cuts.append(offset + length * acc / total_w)
    pauses = [((s + e) / 2, e - s) for s, e in silences(audio, min_d=0.25) if offset < (s + e) / 2 < offset + length]
    used = set()
    snapped = []
    for c in cuts:
        best = None
        for j, (m, d) in enumerate(pauses):
            if j in used or abs(m - c) > 1.8:
                continue
            score = abs(m - c) - 0.5 * d
            if best is None or score < best[0]:
                best = (score, j)
        if best:
            used.add(best[1])
            m, d = pauses[best[1]]
            snapped.append(m + d / 2 - 0.15)  # tuż przed początkiem kolejnego zdania
        else:
            snapped.append(c)
    snapped = sorted(snapped)
    bounds = [offset] + snapped + [offset + length]
    return [(bounds[i], bounds[i + 1] - bounds[i]) for i in range(len(weights))]


def build_timing(a):
    data = load()
    gap, tail = data['przerwa_miedzy_zdaniami'], data['zapas_na_koncu_sceny']
    scenes, t = [], 0.0
    audio_map = []  # (scene_start, file, file_offset, length) do składania dźwięku

    if a.lektor and a.etykiety:
        labels = parse_labels(a.etykiety)
        total_audio = duration(a.lektor)
        ids = [sc['id'] for sc in data['sceny']]
        starts = []
        for sc in data['sceny']:
            num = sc['id'].split('-')[0]
            if num not in labels['sceny']:
                sys.exit(f'Brak etykiety dla sceny {num} w {a.etykiety}')
            starts.append(labels['sceny'][num])
        starts.append(total_audio)
        for k, sc in enumerate(data['sceny']):
            st, en = starts[k], starts[k + 1]
            num = sc['id'].split('-')[0]
            n = len(sc['narracja'])
            manual = labels['zdania'].get(num, {})
            if len(manual) >= n - 1:
                b = [st] + [manual[i] for i in range(2, n + 1)] + [en]
                cues = [(b[i] - st, b[i + 1] - b[i]) for i in range(n)]
            else:
                s0, e0 = speech_in(a.lektor, st, en)
                parts = split_by_pauses(a.lektor, s0, e0 - s0, sentence_weights(sc))
                cues = [(p[0] - st, p[1]) for p in parts]
            scenes.append(scene_entry(sc, st, en - st, cues))
        audio_map = [('single', Path(a.lektor))]
        total = total_audio + tail
    elif a.nagrania:
        d = Path(a.nagrania)
        for sc in data['sceny']:
            f = find_audio(d, sc['id'])
            s0, e0, flen = speech_bounds(f)
            parts = split_by_pauses(f, s0, e0 - s0, sentence_weights(sc))
            # nagranie zaczyna się LEAD_IN po starcie sceny, ze swoją ciszą na początku przyciętą
            shift = LEAD_IN - s0
            cues = [(p[0] + shift, p[1]) for p in parts]
            dur = LEAD_IN + (e0 - s0) + tail
            scenes.append(scene_entry(sc, t, dur, cues))
            audio_map.append((t + LEAD_IN, f, s0, e0 - s0))
            t += dur
        total = t
    else:
        for sc in data['sceny']:
            w = [x * a.tempo for x in sentence_weights(sc)]
            cues, lt = [], LEAD_IN
            for x in w:
                cues.append((lt, x))
                lt += x + gap
            dur = lt - gap + tail
            scenes.append(scene_entry(sc, t, dur, cues))
            if (TTS / f"{sc['id']}_1.wav").exists():
                for i, (cs, _) in enumerate(cues, 1):
                    f = TTS / f"{sc['id']}_{i}.wav"
                    s0, e0, _ = speech_bounds(f)
                    audio_map.append((t + cs, f, s0, e0 - s0))
            t += dur
        total = t

    timing = {'fps': data['fps'], 'total': round(total, 3), 'scenes': scenes}
    return data, timing, audio_map


def speech_in(audio, st, en):
    """Początek i koniec mowy w przedziale [st, en] długiego nagrania."""
    s = [p for p in silences(audio, min_d=0.1) if p[1] > st and p[0] < en]
    a, b = st, en
    for p in s:
        if p[0] <= a + 0.05 and p[1] > a:
            a = min(p[1], en)
        if p[1] >= b - 0.05 and p[0] < b:
            b = max(p[0], a)
    return a, b


def scene_entry(sc, start, dur, cues):
    return {'id': sc['id'], 'rozdzial': sc['rozdzial'], 'start': round(start, 3), 'dur': round(dur, 3),
            'cues': [{'start': round(c[0], 3), 'dur': round(c[1], 3)} for c in cues]}


def parse_labels(path):
    res = {'sceny': {}, 'zdania': {}}
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        parts = line.split('\t')
        if len(parts) < 3:
            continue
        t, name = float(parts[0].replace(',', '.')), parts[2].strip()
        m = re.fullmatch(r'(\d{1,2})(?:\.(\d+))?(?:-.*)?', name)
        if not m:
            continue
        num = m.group(1).zfill(2)
        if m.group(2):
            res['zdania'].setdefault(num, {})[int(m.group(2))] = t
        else:
            res['sceny'][num] = t
    return res


def find_audio(d, sid):
    num = sid.split('-')[0]
    for f in sorted(d.iterdir()):
        if f.suffix.lower() in AUDIO_EXT and (f.stem == sid or f.stem.split('-')[0].split('_')[0].zfill(2) == num):
            return f
    sys.exit(f'Brak nagrania dla sceny {sid} w {d} (oczekiwana nazwa np. {sid}.wav albo {num}.wav)')


def tc(t, sep=','):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f'{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)) % 1000:03d}'


def mmss(t):
    return f'{int(t // 60)}:{int(t % 60):02d}'


def write_outputs(data, timing):
    OUT.mkdir(parents=True, exist_ok=True)
    (SRC / 'timing.js').write_text('// Wygenerowane przez narzedzia/film.py timing. Nie edytuj ręcznie.\nwindow.TIMING = '
                                   + json.dumps(timing, ensure_ascii=False, indent=1) + ';\n', encoding='utf-8')
    (OUT / 'timing.json').write_text(json.dumps(timing, ensure_ascii=False, indent=1), encoding='utf-8')
    # napisy
    srt, n = [], 1
    for sc, tm in zip(data['sceny'], timing['scenes']):
        for zd, c in zip(sc['narracja'], tm['cues']):
            for chunk, a, b in split_caption(zd, tm['start'] + c['start'], c['dur']):
                srt.append(f'{n}\n{tc(a)} --> {tc(b)}\n{chunk}\n')
                n += 1
    (OUT / 'napisy.srt').write_text('\n'.join(srt), encoding='utf-8')
    write_script(data, timing)


def split_caption(text, start, dur, maxlen=84):
    """Dzieli długie zdanie na kawałki do napisów, proporcjonalnie do długości."""
    words, chunks, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > maxlen:
            chunks.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    chunks.append(cur)
    total = sum(len(c) for c in chunks)
    out, t = [], start
    for c in chunks:
        d = dur * len(c) / total
        out.append((c, t, t + d))
        t += d
    return out


def write_script(data, timing):
    words = sum(len(z.split()) for sc in data['sceny'] for z in sc['narracja'])
    L = [f"# Scenariusz: {data['tytul']}", '',
         'Film pomocniczy do modułu 01 AI 101. Czytaj zdania tak, jak są zapisane. Każda scena to osobny plik nagrania '
         '(np. `01-pokaz.wav`), a między zdaniami zostaw krótką pauzę, około pół sekundy: po niej skrypt rozpoznaje, kiedy pokazać kolejny element obrazu.',
         '', f"Długość: około {mmss(timing['total'])} (czasy poniżej z ostatniego `film.py timing`). Narracja: {words} słów.", '',
         'Wskazówki do czytania:', '',
         '- Tempo spokojne, jak w rozmowie z jedną osobą. Około 140 słów na minutę.',
         '- Liczby czytaj tak, jak są zapisane słownie w tekście.',
         '- Po dwukropku krótka pauza, po kropce na końcu sceny dłuższa.',
         '- Jeśli zdanie nie brzmi naturalnie w Twoich ustach, zmień je w `zrodlo/sceny.json` i uruchom `film.py timing`. Obraz dopasuje się sam.', '']
    for sc, tm in zip(data['sceny'], timing['scenes']):
        L += [f"## {sc['id'].split('-')[0]}. {sc['rozdzial']}  ·  {mmss(tm['start'])}–{mmss(tm['start'] + tm['dur'])}", '',
              f"*Obraz:* {sc['obraz']}", '', f"*Plik nagrania:* `{sc['id']}.wav`", '']
        for i, (zd, c) in enumerate(zip(sc['narracja'], tm['cues']), 1):
            L.append(f"{i}. `{mmss(tm['start'] + c['start'])}` {zd}")
        L.append('')
    (ROOT / 'scenariusz.md').write_text('\n'.join(L), encoding='utf-8')


def cmd_timing(a):
    data, timing, _ = build_timing(a)
    write_outputs(data, timing)
    print(f"Timing: {len(timing['scenes'])} scen, {mmss(timing['total'])} ({timing['total']:.1f} s). Zapisano zrodlo/timing.js, scenariusz.md, wyjscie/napisy.srt")
    for s in timing['scenes']:
        print(f"  {s['id']:<20} {mmss(s['start'])}  {s['dur']:5.1f} s")
    return data, timing


# ---------------------------------------------------------------- render

def cmd_render(a):
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / ('podglad-bez-dzwieku.mp4' if a.szybko else 'film-bez-dzwieku.mp4')
    cmd = ['node', str(ROOT / 'narzedzia' / 'render.js'), str(SRC / 'sceny.html'), str(out)]
    if a.szybko:
        cmd += ['--fps', '15', '--skala', '0.5']
    if a.od is not None:
        cmd += ['--od', str(a.od)]
    if a.do is not None:
        cmd += ['--do', str(a.do)]
    run(cmd)
    return out


# ---------------------------------------------------------------- dźwięk

def build_audio(audio_map, total, out):
    """Składa ścieżkę lektora na osi czasu filmu (adelay + amix), normalizuje do -14 LUFS (YouTube)."""
    if audio_map and audio_map[0][0] == 'single':
        src = audio_map[0][1]
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(src), '-af',
             f'apad,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', str(out)])
        return
    inputs, filters = [], []
    for k, (at, f, off, length) in enumerate(audio_map):
        inputs += ['-i', str(f)]
        ms = int(round(at * 1000))
        filters.append(f'[{k}:a]atrim={off:.3f}:{off + length + 0.15:.3f},asetpts=PTS-STARTPTS,aresample=48000,'
                       f'aformat=channel_layouts=mono,adelay={ms}:all=1[a{k}]')
    mix = ''.join(f'[a{k}]' for k in range(len(audio_map)))
    filters.append(f'{mix}amix=inputs={len(audio_map)}:normalize=0:dropout_transition=0,apad,atrim=0:{total:.3f},'
                   f'loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[out]')
    script = OUT / 'mix-filter.txt'
    script.write_text(';\n'.join(filters), encoding='utf-8')
    run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex_script', str(script), '-map', '[out]', '-ar', '48000', str(out)])


def cmd_polacz(a, timing_ready=None):
    data, timing, audio_map = build_timing(a)
    if not audio_map:
        sys.exit('Brak nagrań. Podaj --nagrania DIR albo --lektor PLIK --etykiety PLIK (albo uruchom film.py tts dla tymczasowego lektora).')
    video = OUT / 'film-bez-dzwieku.mp4'
    if not video.exists():
        sys.exit('Brak wyjscie/film-bez-dzwieku.mp4. Uruchom najpierw: film.py render')
    vlen = duration(video)
    if abs(vlen - timing['total']) > 0.5:
        sys.exit(f"Obraz ({vlen:.1f} s) nie pasuje do timingu ({timing['total']:.1f} s). Uruchom: film.py timing (z tym samym źródłem), potem film.py render.")
    temp = not (a.nagrania or a.lektor)
    wav = OUT / ('lektor-tymczasowy.wav' if temp else 'lektor.wav')
    build_audio(audio_map, timing['total'], wav)
    out = OUT / ('film-z-lektorem-TYMCZASOWYM.mp4' if temp else 'film-z-lektorem.mp4')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(video), '-i', str(wav), '-map', '0:v', '-map', '1:a',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(out)])
    print(f'Gotowe: {out}')
    if temp:
        print('UWAGA: to syntezator mowy tylko do sprawdzenia timingu, nie do publikacji.')


def cmd_wszystko(a):
    cmd_timing(a)
    a.szybko, a.od, a.do = False, None, None
    cmd_render(a)
    cmd_polacz(a)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)

    def src_args(sp):
        sp.add_argument('--nagrania', help='katalog z nagraniem każdej sceny (01-pokaz.wav, ...)')
        sp.add_argument('--lektor', help='jedno długie nagranie')
        sp.add_argument('--etykiety', help='etykiety Audacity dla --lektor')
        sp.add_argument('--tempo', type=float, default=1.0, help='mnożnik czasu bez nagrań')

    t = sub.add_parser('tts'); t.add_argument('--szybkosc', type=int, default=160, help='słowa na minutę (espeak mówi wolniej niż nominalnie)')
    src_args(sub.add_parser('timing'))
    r = sub.add_parser('render'); r.add_argument('--szybko', action='store_true', help='podgląd 960x540, 15 fps')
    r.add_argument('--od', type=float); r.add_argument('--do', type=float)
    src_args(sub.add_parser('polacz'))
    src_args(sub.add_parser('wszystko'))
    a = p.parse_args()
    if a.cmd in ('polacz', 'wszystko') or a.cmd == 'timing':
        if bool(a.lektor) != bool(a.etykiety):
            sys.exit('--lektor i --etykiety podaje się razem.')
    {'tts': cmd_tts, 'timing': cmd_timing, 'render': cmd_render, 'polacz': cmd_polacz, 'wszystko': cmd_wszystko}[a.cmd](a)


if __name__ == '__main__':
    main()
