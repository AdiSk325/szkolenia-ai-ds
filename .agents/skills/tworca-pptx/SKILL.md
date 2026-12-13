---
name: tworca-pptx
description: "Buduje prezentacje PowerPoint (.pptx) dla szkoleń AI w tym repo z planu slajdów modułu, w stylu cyklu (jedna myśl na slajd, tekst co najmniej 20 pt, oznaczenie źródła na slajdzie, notatki prowadzącego w notatkach prelegenta, appendix na końcu) i sprawdza gotowy plik skryptem. Użyj, gdy trzeba zrobić, odświeżyć albo sprawdzić plik pptx modułu, także gdy trener prosi o wersję do edycji w PowerPoint. Nie używaj do pisania treści slajdów ani planu kadrów (to redaktor-tresci)."
license: Proprietary
compatibility: Wymaga Pythona 3.9+ z python-pptx i PyYAML (pip install python-pptx pyyaml). LibreOffice opcjonalnie, do podglądu PDF.
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.1"
---

# Twórca prezentacji pptx

Treść slajdów przychodzi z planu (`moduly/NN-*/slajdy/README.md`) i notatek prowadzącego. Ty zamieniasz ją na plik, który trener otworzy i poprowadzi bez poprawiania układu. Nie wymyślasz treści: brak treści to pytanie do `redaktor-tresci`.

## Potok

```bash
S=.agents/skills/tworca-pptx/scripts
# 1. szkic specyfikacji z planu slajdów
python $S/plan_do_specyfikacji.py moduly/NN-x/slajdy/README.md -o moduly/NN-x/slajdy/vK/talia.yaml
# 2. uzupełnij talia.yaml (patrz niżej), potem zbuduj
python $S/buduj_pptx.py moduly/NN-x/slajdy/vK/talia.yaml -o moduly/NN-x/slajdy/vK/prezentacja-vK.pptx
# 3. sprawdź; popraw talia.yaml i zbuduj ponownie, aż nie ma błędów
python $S/sprawdz_pptx.py moduly/NN-x/slajdy/vK/prezentacja-vK.pptx --minuty 90
```

Krok 2 to Twoja praca: szkic z planu ma `TODO` w notatkach, punktach i kolumnach.

- **Notatki**: przenieś z `notatki-prowadzacego-vK.md`, jeśli są. Jeśli nie, poproś `redaktor-tresci`. Slajd bez notatek nie przechodzi kontroli (S4).
- **Typ slajdu**: popraw zgadnięty typ, gdy nie pasuje do kadru. Typy i pola: [references/specyfikacja-talii.md](references/specyfikacja-talii.md). Przykład pełnej talii: [assets/przyklad-talii.yaml](assets/przyklad-talii.yaml).
- **Zrzuty ekranu**: pole `obraz` ze ścieżką względną do pliku talii. Brak pliku daje ramkę „do wstawienia”, którą kontrola zgłasza jako P6. Nie zastępuj zrzutu narzędzia grafiką z internetu (S5).
- **Forma zostaje w notatkach** (S7, S8). Pole `sekcja` porządkuje plik i nie pojawia się na slajdzie; `nadtytul` dawaj tylko, gdy niesie treść (np. „Hipoteza Riemanna · listopad 2026”), nigdy nazwę bloku, numer ćwiczenia ani czas. `czas` na slajdzie ćwiczenia to czas pracy uczestnika, nie długość bloku; jeśli prowadzący i tak go mówi, pomiń pole. Okładka ma tytuł bez czasu szkolenia i bez agendy.
- **Wygląd** jest w [assets/motyw.yaml](assets/motyw.yaml): kolory z talii HTML modułów 00 i 01, fonty systemowe Windows, progi kontroli. Zmiana stylu to zmiana motywu, nie skryptu.

## Jak czytać wynik kontroli

`sprawdz_pptx.py` zwraca listę z identyfikatorami z [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md):

| Wynik | Co robisz |
| --- | --- |
| S2 błąd: tekst za mały, kształt poza slajdem | skróć tekst w talia.yaml; nie zmniejszaj fontu |
| S1 uwaga: za dużo słów | przenieś szczegóły do notatek albo rozbij na dwa slajdy, jeśli budżet S3 pozwala |
| S4 błąd: brak notatek | uzupełnij notatki |
| D1 błąd: źródło bez oznaczenia | dodaj `oznaczenie`; jeśli nie wiesz jakie, zleć `research-zrodel` |
| S3 uwaga: za dużo slajdów | zgłoś redaktorowi, które slajdy przenieść do appendixu; sam nie wycinasz treści |
| S7 uwaga: forma na slajdzie | przenieś czas, numer ćwiczenia, nazwę bloku albo zapowiedź do notatek |
| P6 uwaga: ramka do wstawienia | zostaw, jeśli zrzut jeszcze nie istnieje, i dopisz do „Pytania otwarte” konspektu |

Kontrola nie widzi wszystkiego. Przed oddaniem obejrzyj podgląd (jeśli jest LibreOffice):

```bash
soffice --headless --convert-to pdf --outdir /tmp moduly/NN-x/slajdy/vK/prezentacja-vK.pptx
```

Sprawdź na podglądzie: czy tekst nie nachodzi na inne elementy, czy myśl slajdu czyta się w 3 sekundy, czy kontrast jest dobry na ciemnych slajdach.

## Wynik

- `slajdy/vK/talia.yaml` (źródło, wersjonowane w repo) i `slajdy/vK/prezentacja-vK.pptx`.
- Wiersz „Pliki” w `slajdy/README.md` z linkiem do pptx i datą.
- Gdy moduł ma też talię HTML (`slajdy/vK/zrodlo/`), pptx jest wersją do edycji w PowerPoint, a HTML pozostaje wersją główną. Nie zmieniaj treści tylko w jednej z nich; rozbieżność zgłoś redaktorowi.
