# Pilot animacji: „Przestrzeń odpowiedzi”

Klip około 90 s do kick-offu 00, w stylu cyklu ([docs/styl-wizualny.md](../../../../docs/styl-wizualny.md)). Pokazuje, dlaczego trzecia próba wygrywa z pierwszą: każdy element prośby (kontekst, forma, zasady, oczekiwanie) wycina część możliwych odpowiedzi, aż zostaje mało miejsca na zgadywanie. To kadr kulminacji ze [szkieletu fabuły](../../materialy/szkielet-fabuly-v7.md).

Status: pilot techniczny (2026-12-13), czeka na ocenę trenera. Liczby kropek są poglądowe, nie z pomiaru; kadr ma podpis „schemat poglądowy” (D5).

## Pliki

- `scena.py`: scena w Manim Community (Python, open source). Kolory i krój z [szablony/styl/styl_manim.py](../../../../szablony/styl/styl_manim.py).
- [scenariusz.md](scenariusz.md): narracja do przeczytania przez prowadzącego, z czasami.
- Render MP4 nie trafia do repo (`.gitignore`); ostatni render leży w plikach projektu: `szkolenia-ai/pilot-manim/przestrzen-odpowiedzi-pilot.mp4`.

## Render

Potrzebne: Python 3.9+, `pip install manim` (na Linuksie wcześniej pakiety `libpango1.0-dev`, `libcairo2-dev`, `pkg-config`), ffmpeg i krój Inter zainstalowany w systemie. LaTeX niepotrzebny.

```bash
cd moduly/00-dlaczego-nie-ai/animacje/pilot-przestrzen-odpowiedzi
manim -ql scena.py PrzestrzenOdpowiedzi                     # podgląd 480p, około 15 s
manim -r 1920,1080 --fps 30 scena.py PrzestrzenOdpowiedzi   # 1080p, kilka minut na 4 rdzeniach
```

Wynik trafia do `media/videos/...` (katalog w `.gitignore`).

## Jak zmieniać

- Tekst na kadrach: listy `elementy` (nazwa i przykład każdego elementu prośby) i napisy w sekcjach 1–5 metody `construct`.
- Tempo: wartości `self.wait(...)` po każdej sekcji; zmieniaj je pod nagraną narrację.
- Kolory: tylko przez `styl_manim.py`, żeby animacja zgadzała się z talią.
