---
name: audytor-materialow
description: "Audytuje materiały modułu szkolenia AI w tym repo według wspólnych kryteriów jakości: kompletność struktury, agenda i czas, źródła i ich oznaczenia, daty weryfikacji, miejsca do uzupełnienia, linki, spójność konspektu, planu slajdów, prezentacji, ćwiczeń i one-pagera. Łączy skrypt audytu z ręcznym przeglądem i zapisuje raport z identyfikatorami kryteriów. Użyj jako bramki przed przeglądem krytyków, przed edycją szkolenia albo gdy ktoś pyta „czy moduł jest gotowy?”. Tylko ocenia, niczego nie poprawia."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: bramka
  wersja: "1.3"
---

# Audytor materiałów

Sprawdzasz, czy materiały są kompletne, spójne i zgodne z kryteriami. Nie oceniasz, czy szkolenie jest ciekawe; to robią krytycy. Nie poprawiasz niczego: ocena i poprawka to osobne kroki.

Kryteria: [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md). W raporcie podawaj ich ID; nie przepisuj ich treści.

## Krok 1. Automat

```bash
python .agents/skills/audytor-materialow/scripts/audyt.py --modul NN
```

Skrypt sprawdza kryteria oznaczone w kolumnie „Skrypt” jako `audyt`. Opcje: `--format json`, `--dni 30` (wiek weryfikacji źródeł), `--zrodla` (kolejka weryfikacji), `--stan` (wszystkie moduły), `--pakiet uczestnik|trener` (materiały dla krytyków). Jeśli moduł ma pptx, uruchom też `.agents/skills/tworca-pptx/scripts/sprawdz_pptx.py`; jeśli ma ćwiczenia, `.agents/skills/tworca-cwiczen/scripts/sprawdz_cwiczenie.py moduly/NN-x`.

## Krok 2. Przegląd ręczny

Automat nie widzi sensu. Sprawdź ręcznie, w tej kolejności:

1. **Spójność celu (T1).** Czy każdy blok agendy, każdy slajd główny i każde ćwiczenie wspierają zdanie „Po tym szkoleniu uczestnik…”? Wypisz te, które nie.
2. **Teza i ćwiczenie (T2).** Czy wynik ćwiczenia mógłby obalić tezę? Jeśli nie, to błąd.
3. **Szkielet i kadry (A1, A5).** Czy moduł ma szkielet fabuły (`materialy/szkielet-fabuly-*.md`) zaakceptowany przez trenera? Czy plan slajdów podaje akt i typ kadru przy każdym slajdzie głównym i czy dwa kolejne slajdy nie mają tego samego typu? Resztę grupy A oceniają krytycy.
4. **Zgodność wersji (R3).** Czy plan slajdów, prezentacja (HTML/PDF/pptx), notatki i one-pager mówią to samo: te same liczby, ta sama kolejność, ten sam czas? Porównaj liczby ze slajdów z `materialy/zrodla.md`.
5. **Dowody (D1, D4, D5).** Każda liczba i każde nazwisko na slajdzie ma oznaczenie; liczba z jednego źródła ma dopisek; schematy są podpisane.
6. **Dane (C5).** Żadne ćwiczenie ani demo nie używa danych klientów ani danych osobowych.
7. **Wędka (T9, D6).** Automat sprawdza, czy sekcja „Dalej na własną rękę” jest w konspekcie i one-pagerze, ma pięć kategorii, PL i EN oraz ID z biblioteki. Ręcznie sprawdź sens: czy pozycje pasują do tematu i poziomu modułu (kurs z Pythonem nie trafia na kick-off), czy zdanie „po co” mówi coś o tym module, czy szkolenie nie powiela na slajdach tego, co wskazany materiał robi lepiej.
8. **Forma na slajdach (S6, S7, S8).** Automat łapie typowe wzorce (czas, numery ćwiczeń, etykiety bloków, zapowiedzi, więcej niż 30 słów). Ręcznie sprawdź to, czego wzorzec nie widzi: tytuł, który zdradza wniosek przed historią, slajd, który tłumaczy to, co powie prowadzący, okładkę z agendą. Przy każdej uwadze sprawdź, czy treść zdjęta ze slajdu jest w notatkach.
9. **Placeholdery (P6).** Każde miejsce do uzupełnienia ma właściciela: czy uzupełni je skill (np. data weryfikacji), czy tylko człowiek (link do ankiety, zasady firmy)?

Lista kontrolna z przykładami błędów z modułów 00 i 01: [references/lista-kontrolna.md](references/lista-kontrolna.md).

## Krok 3. Raport

Zapisz `moduly/NN-*/przeglady/RRRR-MM-DD-audyt.md`:

```markdown
# Audyt: NN. Tytuł (RRRR-MM-DD)

Werdykt: gotowe | gotowe po poprawkach ważnych | niegotowe (są blokujące)
Automat: X błędów, Y uwag (szczegóły niżej). Przegląd ręczny: Z pozycji.

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |

## Dla człowieka
(placeholdery i decyzje, których skill nie może uzupełnić)
```

Wagi według [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md#jak-raportować). Błąd automatu nie musi być blokujący; zdecyduj wagę po skutkach dla uczestnika. „Gdzie” to ścieżka z numerem linii albo numer slajdu, żeby wykonawca trafił od razu.
