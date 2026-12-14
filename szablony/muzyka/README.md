# Motyw cyklu: barokowe tło muzyczne (pilot)

Wspólny temat muzyczny wszystkich szkoleń cyklu, do podłożenia pod slajdy i animacje. Largo, piano, w tle.

## Motyw

Osiem dźwięków w ambitusie seksty (d''–h'', G-dur), rytm sarabandy (ćwierćnuta, półnuta):

`d'' h'' | e'' a'' | fis'' g'' | a'' g''`

Interwały zwężają się: seksta w górę, kwinta w dół, kwarta w górę, tercja w dół, sekunda w górę, aż melodia ląduje na tonice; na końcu westchnienie a''–g''. To muzyczna wersja myśli cyklu: każda próba zawęża przestrzeń odpowiedzi.

## Harmonizacja

| Takt motywu | Melodia | Funkcje | Bas |
|---|---|---|---|
| 1 | d'' h'' | I | G |
| 2 | e'' a'' | ii, V⁶ | A, Fis |
| 3 | fis'' g'' | V, I⁶ | d, H |
| 4 | a'' g'' | V⁷, I | d, G |

Bas idzie ruchem przeciwnym do skoków melodii. Głosy wewnętrzne dobiera skrypt z regułami głosoprowadzenia (bez równoległych i przeciwnych kwint i oktaw, rozwiązanie septymy i dźwięku prowadzącego, odstępy, dublowania); wynik: [glosoprowadzenie.txt](glosoprowadzenie.txt).

## Przebieg pilota (24 takty, ♩ = 50, ok. 90 s)

| Takty | Co się dzieje | Obsada |
|---|---|---|
| 1–2 | wstęp: I, IV, V⁷ | smyczki, klawesyn |
| 3–6 | motyw w G-dur | flet |
| 7–8 | łącznik do D-dur (vi = ii, V⁷) | smyczki |
| 9–12 | motyw w D-dur | obój |
| 13–16 | epizod przez e-moll i powrót do G | smyczki, fagot |
| 17–20 | motyw w G-dur | flet i I skrzypce, obój w głosie altu |
| 21–24 | koda na pedale toniki, ritardando | flet (westchnienie a''–g''), smyczki |

Wariant dla modułu: inna tonacja lub instrument motywu (np. obój w e-moll, fagot w niskim rejestrze). Zmiana planu harmonicznego to edycja funkcji `plan()`.

## Pliki

- [motyw_cyklu.py](motyw_cyklu.py): źródło (kompozycja, głosoprowadzenie, MIDI, LilyPond).
- [partytura.pdf](partytura.pdf): pełna partytura z cyfrowanym basem klawesynu.
- [motyw-i-szkic-harmoniczny.pdf](motyw-i-szkic-harmoniczny.pdf): motyw z interwałami i chorał SATB z funkcjami.
- [motyw-cyklu-tlo.mid](motyw-cyklu-tlo.mid): MIDI do własnego brzmienia (np. biblioteka orkiestrowa w DAW).
- Nagrania WAV/MP3 i animacja z muzyką są w plikach projektu `szkolenia-ai/muzyka/` (poza repo, jak filmy).

## Budowanie

```bash
pip install mido
sudo apt-get install lilypond fluidsynth musescore-general-soundfont
python motyw_cyklu.py --wyjscie build
lilypond -o build build/partytura.ly build/szkic.ly
fluidsynth -ni -q -g 0.6 -r 48000 -o synth.reverb.room-size=0.75 -o synth.reverb.level=0.7 \
  -F build/tlo_raw.wav /usr/share/sounds/sf3/MuseScore_General_Full.sf3 build/tlo.mid
ffmpeg -i build/tlo_raw.wav -af "afade=t=out:st=87.8:d=3,loudnorm=I=-20:TP=-1.5" tlo.wav
```

## Ograniczenia

Brzmienie pochodzi z darmowej biblioteki próbek General MIDI (MuseScore General). Smyczki i dęte brzmią poprawnie, ale syntetycznie: bez artykulacji, vibrata i oddechu prawdziwych muzyków. Do szkicu i testu z animacją wystarczy; do wersji finalnej lepiej podłożyć MIDI pod lepszą bibliotekę orkiestrową albo nagrać kwartet. Kompozycja jest nasza, więc nie ma kwestii licencji utworu; soundfont MuseScore General jest na licencji MIT.

## Użycie w kick-offie (v7)

Talia slajdów nie ma ścieżki dźwiękowej biegnącej przez całą prezentację; dźwięk niosą tylko klipy wideo. Dlatego muzyka jest tam, gdzie trener i tak oddaje scenę obrazowi albo pracy uczestników:

| Slajd | Klip | Tempo | Głośność |
|---|---|---|---|
| przestrzen | animacja „Przestrzeń odpowiedzi” z muzyką, 90,1 s | ♩ = 48 | −32 LUFS (pod głosem trenera) |
| koszt | animacja „Koszt próby” z muzyką, 93,5 s | ♩ = 47 | −32 LUFS |
| zostac | animacja „Zostać czy odpuścić” z muzyką, 85,5 s | ♩ = 52 | −32 LUFS |
| cwiczenie | znak motywu w rogu, pętla ok. 100 s, start kliknięciem | ♩ = 44, drewno ciszej (`--drewno 0.75`) | −30 LUFS |

```bash
python motyw_cyklu.py --wyjscie build-koszt --tempo 47
python motyw_cyklu.py --wyjscie build-cw --tempo 44 --drewno 0.75
```

Pod nowe animacje (domyślnie 45 s) muzykę dokleja skrypt `muzyka_pod_klip.py` skilla [rezyser-animacji](../../.agents/skills/rezyser-animacji/SKILL.md): wybiera formę i tempo do długości klipu. Formy skrócone to wycinki pełnej formy sklejone po kadencji w takcie 6: najkrótsza takty 1–6 + 21–24 (wstęp, motyw, koda; ok. 37 s przy ♩ = 50), krótka takty 1–6 + 17–24 (motyw dwa razy; 45 s przy ♩ ≈ 58).

Domyślna głośność od 14.12.2026 (prośba trenera: muzyka była za głośna względem prezentacji): klipy −32 LUFS, pętla do ćwiczenia −30 LUFS. Ścieżkę z muzyką dokleja się do klipu tak: `atrim` do długości klipu, `afade` na wejściu i 3 s na końcu, potem `loudnorm=I=-32:TP=-6:LRA=11`. `--tempo` przyjmuje tylko liczby całkowite (24 takty ≈ 4400/tempo s).

Pliki źródłowe slajdów kick-offu są na gałęzi PR 12; zmiany w nich (atrybut `data-video-sound="on"` i nowe klipy) przeniesiemy do repo po jego scaleniu.
