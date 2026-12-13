---
name: straznik-slownika
description: "Prowadzi żywy słownik pojęć AI cyklu (docs/slownik.md) i pilnuje, żeby moduły go używały: dopisuje nowe pojęcia z oznaczonym źródłem i numerami modułów, usuwa numery wersji modeli, sprawdza sekcje „Pojęcia ze słownika” w konspektach i spójność kolumny „Moduł”. Użyj, gdy w materiałach pojawia się nowe pojęcie albo angielskie słowo, gdy ktoś pyta, jak coś nazywamy po polsku, albo przed edycją modułu. Nie używaj do pisania treści slajdów."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.0"
---

# Strażnik słownika

Słownik uczy kategorii, nie produktów. Nazwy produktów zmieniają się co kilka tygodni, kategorie (model otwartowagowy, agent kodujący) zostają. Zasady rozwijania słownika są w jego sekcji 11 („Jak rozwijać słownik”) i sekcji 10 („Decyzje językowe”) w [docs/slownik.md](../../../docs/slownik.md); czytaj je przed każdą zmianą. Kryteria J1–J2 i U4: [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md).

## Kontrola

```bash
python .agents/skills/straznik-slownika/scripts/sprawdz_slownik.py
python .agents/skills/straznik-slownika/scripts/sprawdz_slownik.py --gdzie "okno kontekstowe"
```

Pierwsze polecenie zgłasza numery wersji modeli (J2), pojęcia bez modułu albo z modułem, w którym nie padają (J1), i błędne linki w sekcjach „Pojęcia ze słownika”. Drugie pokazuje, gdzie pojęcie pada w modułach, żeby poprawić kolumnę „Moduł”.

## Nowe pojęcie

1. Sprawdź `--gdzie`, czy pojęcie już nie istnieje pod inną nazwą (synonimy, angielski odpowiednik).
2. Wybierz sekcję słownika (1–9). Wpisz wiersz `| Pojęcie, angielski odpowiednik | Co to jest: 1–2 zdania prostym językiem | NN, MM |`.
3. Polska nazwa pierwsza. Angielska zostaje tylko, gdy tak mówi się w pracy (np. prompt) albo tak nazywa się przycisk w narzędziu; decyzję dopisz w sekcji 10, jeśli jest nowa.
4. Bez numerów wersji modeli. Produkt jako przykład: „np. Copilot Chat (stan na RRRR-MM-DD)”.
5. Jeśli definicja opiera się na źródle, dodaj je w sekcji 12 z oznaczeniem z [docs/zrodla-i-oznaczenia.md](../../../docs/zrodla-i-oznaczenia.md).
6. Dopisz pojęcie w sekcji „Pojęcia ze słownika” konspektów modułów z kolumny „Moduł”, z linkiem do sekcji słownika (`../../docs/slownik.md#N-nazwa-sekcji`).
7. Zaktualizuj datę „Stan na…” na początku słownika.

## Na koniec

Skrypt nie zgłasza błędów. Uwagi J1 („nie pada w materiałach”) rozstrzygnij: dopisz pojęcie do materiałów modułu (zadanie dla `redaktor-tresci`) albo usuń numer modułu z kolumny.
