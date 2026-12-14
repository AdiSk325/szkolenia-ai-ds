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
