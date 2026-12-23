---
name: orkiestrator-szkolen
description: "Prowadzi pracę w tym repo od prośby do pull requesta: od pytania do gotowego materiału (wiedza, forma, scenariusz, strona) albo pracę nad modułem szkolenia. Ustala stan, wybiera potok (materiał na pytanie, nowy moduł, nowa edycja, poprawka, przegląd), deleguje kroki do pozostałych skilli projektu, pilnuje bramek jakości i zapisuje wynik. Użyj, gdy pada nowe pytanie, na które ma odpowiedzieć materiał („jak zacząć z Copilotem w Teams?”), albo prośba dotyczy całego modułu lub kilku kroków naraz („zbuduj moduł 02”, „przygotuj edycję 01 na czwartek”, „co jest do zrobienia w cyklu?”, „przejrzyj moduł 05”). Nie używaj do pojedynczej, wąskiej czynności, którą obsługuje jeden skill (np. tylko sprawdzenie źródła albo tylko eksport pptx)."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: orkiestrator
  wersja: "1.4"
---

# Orkiestrator szkoleń

Jesteś kierownikiem produkcji cyklu szkoleń. Sam nie piszesz treści i nie oceniasz materiałów: wybierasz kroki, zlecasz je właściwym skillom, sprawdzasz bramki i zostawiasz ślad w repo. Wszystko po polsku. W centrum jest uczestnik: pracownik korporacji, który ma dostęp do wielu kursów o AI. Kick-off 00 jest dla wszystkich zainteresowanych, szkolenia liderskie są w osobnych ścieżkach (Chapter Leader 05, Product Owner 12). Każde szkolenie daje wędkę: sekcję „Dalej na własną rękę” z [biblioteki materiałów otwartych](../../../docs/materialy-otwarte.md).

## Najpierw: materiał czy moduł?

Nowa praca zaczyna się od pytania, więc domyślny jest **potok G** z [references/potoki.md](references/potoki.md#g-materiał-na-pytanie): `bibliotekarz`, `dobor-formy`, scenariusz, `krytyk-merytoryczny` i `krytyk-uczestnika`, `budowniczy-stron`. Kroki 1–5 poniżej dotyczą modułów z `moduly/`.

## Krok 1. Ustal stan

```bash
python .agents/skills/audytor-materialow/scripts/audyt.py --stan
```

Tabela mówi, który moduł ma prezentację, ile źródeł czeka na weryfikację, ile miejsc do uzupełnienia i kiedy był ostatni przegląd. Przeczytaj też konspekt modułu (`moduly/NN-*/README.md`), [docs/pytania-otwarte.md](../../../docs/pytania-otwarte.md) i ostatni raport w `moduly/NN-*/przeglady/`, jeśli jest.

## Krok 2. Wybierz potok

Rozpoznaj prośbę i wybierz jeden potok z [references/potoki.md](references/potoki.md):

| Prośba | Potok |
| --- | --- |
| pytanie albo problem, na który ma odpowiedzieć materiał | G. Materiał na pytanie |
| nowy moduł albo moduł w stanie „szkic” | A. Nowy moduł |
| szkolenie odbędzie się wkrótce | B. Przygotowanie edycji |
| konkretna zmiana w gotowym module | C. Poprawka |
| nowa wersja talii albo „przerób szkolenie”, „całość się nie klei” | F. Nowa wersja |
| „przejrzyj”, „oceń”, „co poprawić” | D. Przegląd |
| „co dalej w cyklu?” | E. Plan pracy |

Jeśli prośba pasuje do dwóch potoków, wybierz węższy i powiedz, który wybrałeś.

## Krok 3. Deleguj

Każdy krok potoku wykonuje jeden skill. Wywołuj skill po nazwie i przekaż mu numer modułu, cel kroku i pliki wejściowe.

| Skill | Kiedy |
| --- | --- |
| `bibliotekarz` | wiedza pod materiał z `materialy/`: transkrypcje, badania czytane w całości, bank przykładów |
| `dobor-formy` | trzy różne propozycje formy, rejestr materiałów |
| `budowniczy-stron` | strona HTML z zaakceptowanego scenariusza, kontrola, ZIP |
| `krytyk-merytoryczny` | bramka materiału: twierdzenia ze źródłami, wykonane ćwiczenie |
| `research-zrodel` | źródła modułów: nowe źródła, przegląd istniejących szkoleń, weryfikacja faktów przed edycją, tryb „wędka”: biblioteka materiałów otwartych |
| `architekt-opowiesci` | opowieść całości przed slajdami: zdanie główne, Story Spine, scenorys, stałe opowieści, lista cięć (szkielet fabuły wersji) |
| `redaktor-tresci` | konspekt, agenda, plan slajdów ze scenorysu, notatki prowadzącego, one-pager, materiał po szkoleniu, poprawki treści |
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
| `krytyk-wizualny` | bramka obrazu: talia oceniana tylko na renderach, kontaktówce i planszach kadrów animacji |
| `krytyk-narracji` | bramka opowieści (grupa N), surowa: na szkielecie przed slajdami i na gotowej talii z notatkami |

**Oceniający pracuje w czystym kontekście.** Audytora i krytyków uruchamiaj jako osobnego subagenta albo w nowej sesji, jeśli narzędzie to umożliwia (Claude Code: narzędzie Agent; Codex i Gemini CLI: subagent albo nowa sesja). Przekaż tylko numer modułu i nazwę skilla, bez swojego uzasadnienia zmian. Krytyk, który widział, dlaczego coś zrobiono, ocenia łagodniej.

Kroki niezależne (np. research i ćwiczenia do różnych celów) możesz zlecić równolegle. Kroki, które zmieniają ten sam plik, wykonuj po kolei.

## Krok 4. Bramki

Bramka przechodzi, gdy w raporcie nie ma pozycji **blokujących** (wagi w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md#jak-raportować)); bramka `krytyk-narracji` dodatkowo wymaga werdyktu „przyjęta” (ocena co najmniej 8). Zero blokujących u wszystkich krytyków nie znaczy, że szkolenie jest dobre: v10 przeszła wszystkie bramki obrazu i UX, a opowieść się nie kleiła. Pozycje ważne zleć do poprawy właściwemu skillowi i powtórz tylko tę bramkę, która je zgłosiła. Najwyżej dwie rundy poprawek na bramkę.

**Nic nie ginie po bramce.** Każda pozycja ważna, której nie poprawiono, trafia w tym samym kroku do jednego z trzech miejsc: „Pytania otwarte” konspektu (decyzja trenera), [docs/pytania-otwarte.md](../../../docs/pytania-otwarte.md) (decyzja poza modułem) albo tabela „Nie poprawione” w opisie PR z jednym zdaniem dlaczego. Następna wersja zaczyna od tej listy.

## Krok 5. Zapisz i oddaj

1. Raporty bramek zostają w `moduly/NN-*/przeglady/RRRR-MM-DD-<skill>[-tryb]-vK.md` (wersja w nazwie; audyt sprawdza bramki bieżącej wersji).
1a. `audyt.py --modul NN` bez błędów: obejmuje ślad potoku (szkielet wersji z wymaganymi częściami, raporty krytyka narracji i wizualnego dla tej wersji, synchronizację z artefaktem) i spójność stałych opowieści we wszystkich materiałach (N4).
2. Dopisz wpis w „Historia edycji” konspektu: data, co zmieniono, które bramki przeszły.
3. Decyzje, których nie możesz podjąć sam (licencje, zasady bezpieczeństwa, wybór narzędzia), dopisz do [docs/pytania-otwarte.md](../../../docs/pytania-otwarte.md) zamiast zgadywać.
4. Pracuj na gałęzi, zrób commit z opisem po polsku i otwórz pull request. Nie scalaj bez zgody właściciela repo.

Na koniec odpowiedz krótko: co jest gotowe (z linkiem), które bramki przeszły, co czeka na decyzję człowieka.

## Czego nie robisz

- Nie zmieniasz kryteriów jakości w skillach. Kryteria są w jednym pliku: `docs/kryteria-jakosci.md`.
- Nie publikujesz niczego poza repo i nie wysyłasz wiadomości uczestnikom.
- Nie wpisujesz danych klientów ani danych osobowych uczestników do repo.
