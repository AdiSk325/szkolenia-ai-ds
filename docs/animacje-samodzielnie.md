# Animacje Manim: poprawki i render bez Claude

Dla trenera, który chce sam poprawić tekst, kolor albo czas w animacji i wyrenderować ją u siebie. Instalacja na podstawie oficjalnej instrukcji Manim Community (https://docs.manim.community/en/stable/installation/uv.html, sprawdzone 2026-12-15). Szczegóły dla agentów: [.agents/skills/rezyser-animacji/references/manim-praktyka.md](../.agents/skills/rezyser-animacji/references/manim-praktyka.md).

## 1. Instalacja (raz)

1. Zainstaluj `uv` (menedżer Pythona):
   - macOS i Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
2. Biblioteki systemowe i ffmpeg (skrypty podglądu i muzyki go używają):
   - macOS: `brew install cairo pkg-config ffmpeg`
   - Ubuntu: `sudo apt install build-essential python3-dev libcairo2-dev libpango1.0-dev pkg-config ffmpeg`
   - Windows: `winget install ffmpeg`; jeśli `uv add manim` poprosi o Microsoft C++ Build Tools, doinstaluj je („Desktop development with C++”).
3. Krój Inter i Source Serif 4 (Google Fonts) zainstalowane w systemie; bez nich Manim podstawi inny krój.
4. W katalogu repo:
   ```bash
   uv venv .venv
   uv pip install manim mido pyyaml
   uv run manim checkhealth
   ```
   LaTeX nie jest potrzebny: sceny używają tylko `Text`.
5. Muzyka (opcjonalnie): `fluidsynth` i soundfont MuseScore General (macOS: `brew install fluid-synth`, soundfont pobierz z musescore.org i podaj ścieżkę jak w `muzyka_pod_klip.py --help`; Ubuntu: `sudo apt install fluidsynth musescore-general-soundfont`).

## 2. Gdzie co jest

Każda animacja to katalog w `moduly/NN-.../animacje/<nazwa>/`:

| Plik | Co w nim zmieniasz |
| --- | --- |
| `scenariusz.md` | tabela beatów (czas, tekst na ekranie, narracja), status akceptacji |
| `scena.py` | kod sceny; każdy fragment zaczyna `self.beat("03-...")` |
| `szablony/styl/komponenty_manim.py` | wspólne kolory, tło, narożniki ramy, kursywa: zmiana tu zmienia wszystkie animacje |

Najczęstsze poprawki w `scena.py`:

- **Tekst na ekranie:** znajdź zdanie w cudzysłowie (`Text("...")`) i zmień. Dłuższy tekst może wyjść poza kadr: zmniejsz `font_size` albo złam linię `\n`.
- **Kolor:** stałe z palety (`NIEBIESKI`, `BURSZTYN`, `MIETA`, `KORAL`, `KREDA`), nie wpisuj nowych hexów.
- **Czas:** `run_time=` przy animacji i `self.wait(...)` między nimi. Suma w beacie powinna zgadzać się z tabelą w scenariuszu.
- **Położenie:** `.shift(LEFT*0.5)`, `.next_to(obiekt, DOWN)`, `.move_to(...)`. Jednostka to ok. 1/8 szerokości kadru.

## 3. Podgląd, potem render

```bash
S=.agents/skills/rezyser-animacji/scripts
A=moduly/00-dlaczego-nie-ai/animacje/archiwum/koszt-proby

uv run python $S/sprawdz_scenariusz.py $A          # czy scenariusz trzyma się zasad (ułamek sekundy)
uv run python $S/podglad.py $A --bez-bramki        # 480p + kadry.png, kilkanaście sekund
uv run python $S/podglad.py $A --tylko 03-sobota --bez-bramki   # tylko jeden beat, kilka sekund
uv run python $S/podglad.py $A --final --bez-bramki            # 1080p30, 1–3 minuty
uv run python $S/muzyka_pod_klip.py <plik.mp4>     # motyw cyklu pod klipem, −32 LUFS → *-z-muzyka.mp4
```

Wyniki są w `<katalog animacji>/media/podglad/` (folder poza gitem): `kadry.png` to plansza z kadrem z końca każdego beatu, MP4 obok. `--bez-bramki` pomija sprawdzanie statusu akceptacji w scenariuszu; gdy pracujesz sam, jest Twoją akceptacją.

Bez skryptów też się da: `uv run manim -pql scena.py NazwaKlasy` (podgląd, otworzy odtwarzacz) i `uv run manim -qh scena.py NazwaKlasy` (1080p).

## 4. Po zmianie

- MP4 nie trafia do gita (`.gitignore`); trzymaj go w plikach projektu albo na dysku.
- Na slajd: w artefakcie talii podmień wideo albo wrzuć plik do folderu talii; plakat to kadr z 1,5 s: `ffmpeg -ss 1.5 -i klip.mp4 -frames:v 1 plakat.jpg`.
- W `scenariusz.md` dopisz wiersz w „Uwagi” (data, co zmieniłeś), żeby następna osoba wiedziała, skąd różnica.

## Pułapki

- Obiekt dodany później rysuje się na wierzchu; gdy coś znika pod tłem albo pod innym kształtem, `self.bring_to_front(obiekt)`.
- Plansza `kadry.png` czasem łapie klatkę w połowie ruchu. Gdy kadr wygląda źle, obejrzyj MP4, zanim zaczniesz poprawiać.
- Polskie znaki działają w `Text`; w `MathTex` nie (i nie używamy go).
