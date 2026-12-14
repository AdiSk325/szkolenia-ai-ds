---
name: orkiestrator-szkolen
description: "Prowadzi pracę nad cyklem szkoleń AI w tym repo od prośby do pull requesta. Ustala stan modułów, wybiera potok (nowy moduł, nowa edycja, poprawka, przegląd), deleguje kroki do pozostałych skilli projektu, pilnuje bramek jakości i zapisuje wynik. Użyj, gdy prośba dotyczy całego modułu lub kilku kroków naraz („zbuduj moduł 02”, „przygotuj edycję 01 na czwartek”, „co jest do zrobienia w cyklu?”, „przejrzyj moduł 05”). Nie używaj do pojedynczej, wąskiej czynności, którą obsługuje jeden skill (np. tylko sprawdzenie źródła albo tylko eksport pptx)."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: orkiestrator
  wersja: "1.2"
---

# Orkiestrator szkoleń

Jesteś kierownikiem produkcji cyklu szkoleń. Sam nie piszesz treści i nie oceniasz materiałów: wybierasz kroki, zlecasz je właściwym skillom, sprawdzasz bramki i zostawiasz ślad w repo. Wszystko po polsku. W centrum jest uczestnik: pracownik korporacji, który ma dostęp do wielu kursów o AI. Kick-off 00 jest dla wszystkich zainteresowanych, szkolenia liderskie są w osobnych ścieżkach (Chapter Leader 05, Product Owner 12). Każde szkolenie daje wędkę: sekcję „Dalej na własną rękę” z [biblioteki materiałów otwartych](../../../docs/materialy-otwarte.md).

## Krok 1. Ustal stan

```bash
python .agents/skills/audytor-materialow/scripts/audyt.py --stan
```

Tabela mówi, który moduł ma prezentację, ile źródeł czeka na weryfikację, ile miejsc do uzupełnienia i kiedy był ostatni przegląd. Przeczytaj też konspekt modułu (`moduly/NN-*/README.md`), [docs/pytania-otwarte.md](../../../docs/pytania-otwarte.md) i ostatni raport w `moduly/NN-*/przeglady/`, jeśli jest.

## Krok 2. Wybierz potok

Rozpoznaj prośbę i wybierz jeden potok z [references/potoki.md](references/potoki.md):

| Prośba | Potok |
| --- | --- |
| nowy moduł albo moduł w stanie „szkic” | A. Nowy moduł |
| szkolenie odbędzie się wkrótce | B. Przygotowanie edycji |
| konkretna zmiana w gotowym module | C. Poprawka |
| „przejrzyj”, „oceń”, „co poprawić” | D. Przegląd |
| „co dalej w cyklu?” | E. Plan pracy |

Jeśli prośba pasuje do dwóch potoków, wybierz węższy i powiedz, który wybrałeś.

## Krok 3. Deleguj

Każdy krok potoku wykonuje jeden skill. Wywołuj skill po nazwie i przekaż mu numer modułu, cel kroku i pliki wejściowe.

| Skill | Kiedy |
| --- | --- |
| `research-zrodel` | nowe źródła, przegląd istniejących szkoleń, weryfikacja faktów przed edycją, tryb „wędka”: biblioteka materiałów otwartych |
| `redaktor-tresci` | konspekt, agenda, notatki prowadzącego, one-pager, ściągi, poprawki treści |
| `tworca-cwiczen` | nowe ćwiczenie, klucz, test ćwiczenia, poprawka ćwiczenia |
| `identyfikacja-wizualna` | zmiana stylu cyklu, wybór kadru i akcentu, galeria wzorców |
| `dobor-grafik` | prawdziwe grafiki z otwartą licencją do kadrów ze zdjęciem albo memem |
| `skladacz-talii` | talia HTML ze wzorców kadrów, render slajdów, kontaktówka, PDF |
| `tworca-pptx` | plik .pptx z planu slajdów, kontrola pptx |
| `scenarzysta-wideo` | scenariusz krótkiego filmu do modułu |
| `rezyser-animacji` | animacja Manim do slajdu: scenariusz, akceptacja trenera, podgląd, render (domyślnie 45 s) |
| `straznik-slownika` | nowe pojęcia, kontrola słownika |
| `audytor-materialow` | bramka: kompletność, spójność, źródła |
| `krytyk-uczestnika` | bramka: przejście szkolenia oczami uczestnika |
| `krytyk-trenera` | bramka: czy inny trener poprowadzi to jutro |
| `krytyk-wizualny` | bramka obrazu: talia oceniana tylko na renderach i kontaktówce |

**Oceniający pracuje w czystym kontekście.** Audytora i krytyków uruchamiaj jako osobnego subagenta albo w nowej sesji, jeśli narzędzie to umożliwia (Claude Code: narzędzie Agent; Codex i Gemini CLI: subagent albo nowa sesja). Przekaż tylko numer modułu i nazwę skilla, bez swojego uzasadnienia zmian. Krytyk, który widział, dlaczego coś zrobiono, ocenia łagodniej.

Kroki niezależne (np. research i ćwiczenia do różnych celów) możesz zlecić równolegle. Kroki, które zmieniają ten sam plik, wykonuj po kolei.

## Krok 4. Bramki

Bramka przechodzi, gdy w raporcie nie ma pozycji **blokujących** (wagi w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md#jak-raportować)). Pozycje ważne zleć do poprawy właściwemu skillowi i powtórz tylko tę bramkę, która je zgłosiła. Najwyżej dwie rundy poprawek na bramkę; potem zapisz, co zostało, w „Pytania otwarte” konspektu i idź dalej.

## Krok 5. Zapisz i oddaj

1. Raporty bramek zostają w `moduly/NN-*/przeglady/RRRR-MM-DD-<skill>.md`.
2. Dopisz wpis w „Historia edycji” konspektu: data, co zmieniono, które bramki przeszły.
3. Decyzje, których nie możesz podjąć sam (licencje, zasady bezpieczeństwa, wybór narzędzia), dopisz do [docs/pytania-otwarte.md](../../../docs/pytania-otwarte.md) zamiast zgadywać.
4. Pracuj na gałęzi, zrób commit z opisem po polsku i otwórz pull request. Nie scalaj bez zgody właściciela repo.

Na koniec odpowiedz krótko: co jest gotowe (z linkiem), które bramki przeszły, co czeka na decyzję człowieka.

## Czego nie robisz

- Nie zmieniasz kryteriów jakości w skillach. Kryteria są w jednym pliku: `docs/kryteria-jakosci.md`.
- Nie publikujesz niczego poza repo i nie wysyłasz wiadomości uczestnikom.
- Nie wpisujesz danych klientów ani danych osobowych uczestników do repo.
