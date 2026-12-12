# Film pomocniczy: AI 101 w 5 minut (pilot)

Krótki film na YouTube do modułu 01: jak działa model językowy i gdzie się myli. Obraz to animowane plansze w stylu prezentacji modułu, a narrację nagrywa prowadzący według [scenariusza](scenariusz.md).

| | |
| --- | --- |
| Długość | około 4:50, zależnie od tempa czytania |
| Obraz | 1920×1080, 30 kl./s, H.264, bez ludzi, awatarów i prawdziwych ekranów (czat to makieta) |
| Dźwięk | nagranie prowadzącego; w repo jest tylko tymczasowy syntezator do sprawdzenia timingu |
| Napisy | `wyjscie/napisy.srt` do wgrania na YouTube |
| Status | pilot, czeka na nagranie lektora |

## Pliki

- [scenariusz.md](scenariusz.md): tekst do czytania, scena po scenie, z czasami i opisem obrazu.
- `zrodlo/sceny.json`: tekst narracji (jedno źródło prawdy dla scenariusza, napisów i timingu).
- `zrodlo/sceny.html`: obraz wszystkich scen i silnik animacji. Każdy element ma przypisane zdanie, przy którym się pojawia.
- `zrodlo/timing.js`: wyliczone czasy scen i zdań (generowany).
- `narzedzia/film.py`: timing, render, łączenie z dźwiękiem. `narzedzia/render.js`: render klatek przez Playwright.
- `wyjscie/`: wyniki (MP4, WAV, SRT). Nie trafia do repo.

## Wymagania

Python 3.9+, ffmpeg (z ffprobe), Node.js 18+ z Playwright:

```bash
npm install playwright        # w katalogu video/ albo globalnie
npx playwright install chromium
```

Syntezator `espeak-ng` jest potrzebny tylko do tymczasowego lektora.

## Jak nagrać lektora

1. Czytaj [scenariusz.md](scenariusz.md). Najprościej: **jeden plik na scenę**, nazwany jak w scenariuszu (`01-pokaz.wav`, `02-teza.wav`, …, wystarczy też `01.wav`). Pliki wrzuć do jednego katalogu, np. `video/nagrania/`.
2. Między zdaniami zostaw krótką pauzę, około pół sekundy. Po pauzach skrypt rozpoznaje, kiedy pokazać kolejny element obrazu.
3. Pomyłka w scenie? Nagraj tylko ten plik od nowa.
4. Nagrywaj w cichym pokoju, mikrofon 15–20 cm od ust. Format dowolny (wav, mp3, m4a, flac). Głośność wyrówna skrypt (cel −14 LUFS, poziom YouTube; przy mowie z pauzami wychodzi zwykle −14 do −17).

## Jak złożyć film z nagraniem

```bash
cd moduly/01-ai-101/video
python narzedzia/film.py wszystko --nagrania nagrania/
```

To jedno polecenie:

1. mierzy każde nagranie i ustawia długość sceny pod Twoje tempo (scena = nagranie + 0,8 s zapasu),
2. wykrywa pauzy między zdaniami i do nich dopasowuje animacje,
3. renderuje obraz od nowa (`wyjscie/film-bez-dzwieku.mp4`, około 10 minut na 4 rdzeniach),
4. składa dźwięk, wyrównuje głośność i zapisuje `wyjscie/film-z-lektorem.mp4` oraz `wyjscie/napisy.srt` z czasami Twojego nagrania.

Czytasz szybciej albo wolniej niż w scenariuszu? Nic nie trzeba zmieniać ręcznie: obraz dopasowuje się do nagrań.

### Wariant: jedno długie nagranie

Jeśli wolisz nagrać wszystko naraz, otwórz plik w Audacity, postaw etykietę (Ctrl+B) na początku każdej sceny z numerem sceny jako tekstem (`01`, `02`, …), wyeksportuj etykiety (Plik > Eksportuj > Eksportuj etykiety) i uruchom:

```bash
python narzedzia/film.py wszystko --lektor lektor.wav --etykiety etykiety.txt
```

Gdy animacja w jakiejś scenie rozjeżdża się z głosem, dodaj etykiety zdań: `03.2` to początek drugiego zdania sceny 3.

### Gdy masz gotowy obraz i chcesz tylko podmienić dźwięk

```bash
python narzedzia/film.py polacz --nagrania nagrania/
```

Skrypt sprawdzi, czy obraz pasuje do czasów nagrania. Jeśli nie, poprosi o `timing` i `render`.

### Ręcznie, samym ffmpeg

Gdy jedno nagranie ma dokładnie długość obrazu (np. czytane do odtwarzanego filmu):

```bash
ffmpeg -i wyjscie/film-bez-dzwieku.mp4 -i lektor.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" -shortest film.mp4
```

## Zmiany w treści

- Zmiana zdania: popraw `zrodlo/sceny.json`, potem `python narzedzia/film.py timing` (odświeża scenariusz, napisy i czasy) i `render`.
- Zmiana obrazu: popraw `zrodlo/sceny.html`. Podgląd bez renderu: otwórz `zrodlo/sceny.html#play` w przeglądarce (albo `#play=120`, żeby zacząć od 2:00).
- Szybki podgląd MP4: `python narzedzia/film.py render --szybko` (960×540, 15 kl./s) albo fragment: `render --od 60 --do 90`.
- Nowe zdanie w scenie przesuwa numerację: sprawdź atrybuty `data-cue` w tej scenie w `sceny.html`.

## Tymczasowy lektor

`python narzedzia/film.py tts` czyta scenariusz syntezatorem espeak-ng. `film.py polacz` bez nagrań składa z niego `wyjscie/film-z-lektorem-TYMCZASOWYM.mp4`. Służy wyłącznie do sprawdzenia, czy obraz nadąża za tekstem. Brzmi sztucznie i nie nadaje się do publikacji.

## Przed publikacją na YouTube

- Tytuł: „AI 101 w 5 minut: jak działa AI i gdzie się myli”. Opis: źródła z planszy (Kalai i in. 2025; Dell’Acqua i in. 2026; Walters i Wilder 2023) i link do materiałów kursu.
- Wgraj `wyjscie/napisy.srt` jako napisy po polsku.
- Kolory danych (zielone, żółte, czerwone) są wersją roboczą, jak w module 01. Po decyzji działu bezpieczeństwa popraw scenę 10.
- Fakty o narzędziach sprawdzone 12.12.2026 (zob. [weryfikacja](../materialy/claude-docs/weryfikacja-zrodel.md)).
