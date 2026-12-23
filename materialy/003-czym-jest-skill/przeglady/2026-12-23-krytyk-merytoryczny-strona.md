# Krytyk merytoryczny: 003. Czym jest skill, skoro mam już prompty, pliki i narzędzia? (2026-12-23)

Druga bramka: `artefakt/index.html`, porównany ze `scenariusz.md`.

Co materiał twierdzi: skill to zapisany sposób wykonania powtarzalnego zadania; warto go zrobić, gdy zadanie wraca i zależy od wiedzy, którą AI pomija, a w innych przypadkach wystarczy prompt, stała instrukcja albo skrypt.

Werdykt: do poprawy. Ocena 7/10: nie znaleziono fałszywej liczby, ale przykład „z naszej pracy” nie zgadza się z prawdziwym skillem i sam sobie przeczy, a najmocniejszy zarzut (ta sama treść w prompcie) jest pominięty. Liczby 32% i „ponad 40%” nie sprawdzono w oryginale.

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| M5 | ważne | Część 3, tabela, wiersz „W trakcie” | AI pyta: „Są dwie wersje pracy z różnymi liczbami. Którą cytujemy?”. Skill z części 2 już to rozstrzyga: „Cytujemy opublikowaną i piszemy, skąd różnica”. W oryginale `research-zrodel` też nie ma tu kroku „zatrzymaj się i zapytaj”. Przykład decyzji człowieka jest więc przykładem pytania, którego dobry skill nie zada | Dać decyzję, której skill nie rozstrzyga, np. wersji opublikowanej nie da się otworzyć: usuwamy liczbę czy szukamy zamiennika? |
| M5 | ważne | Część 2 („Tym skillem sprawdzamy źródła do naszych materiałów”), część 5 („W naszym skillu termin sprawdzenia liczy skrypt”) | `research-zrodel` obsługuje `moduly/`, a jego opis wyłącza budowanie wiedzy pod `materialy/` (to `bibliotekarz`). `audyt.py` przegląda tylko `moduly/`, więc źródeł tej strony nie wypisze | Napisać „źródła do naszych szkoleń” |
| M7 | ważne | Część 2, „…zapisać sobie dobry prompt”, i część 6 | Tytułowe pytanie brzmi „po co skill, skoro mam prompty”, a strona nie mówi, że wzrostu z 34% do 51% nie porównano z tą samą treścią wklejoną do prompta. Autorzy piszą, że zysk „could partly reflect «more context»” (SkillsBench, 6.1). Strona tematu podaje też własny pomiar: za pierwszym razem dobra prośba dała to samo co skill | Dodać jedno zdanie w części 2 albo 6: przewagi nad dobrym promptem to badanie nie mierzyło; w naszej próbie (15 prób, jeden agent) różnica pojawiła się dopiero przy kolejnym pliku |
| M6 | ważne | Część 5, „zatrzymaj się przy pierwszym «tak»” | Przy zadaniu z rachunkiem i pułapkami, np. miesięcznym raporcie, pytanie 3 („identyczny wynik”) daje „tak” i kończy na skrypcie, a wiedza z pytania 4 przepada. Pod tabelą strona mówi co innego: „Jedno zadanie często dzieli się na części” | Przed tabelą: podziel zadanie na kroki i pytaj o każdy krok albo przy pytaniu 3 dopisać „w całości” |
| M6 | ważne | Część 4, reguły D i E | Podano jedną odpowiedź, a obronią się inne. E: jedno zdanie w skillu albo w prompcie wystarczy przy pięciu kolumnach. D: stała instrukcja, jeśli ktoś w projekcie zajmuje się tylko źródłami | Dopisać do odpowiedzi „obroni się też…, gdy…” |
| D6 | ważne | „Dalej na własną rękę” | `karta.md` przyznaje, że filmów nikt nie obejrzał, a strona opisuje ich treść i dobiera odbiorców („dla osób nietechnicznych”) | Obejrzeć co najmniej pozycję „Zacznij tutaj” albo oznaczyć „znamy z opisu” |
| M6 | drobne | Część 7, prośba do skopiowania | Prośba nie każe oddać pliku w bloku kodu. Czat może wyświetlić go jako sformatowany tekst i przy kopiowaniu zginą linie `---` | Dopisać „Podaj całość w jednym bloku kodu” |
| M5 | drobne | Część 7, „To działa w każdym czacie” | Bez źródła. Wklejony tekst zadziała jako instrukcja, ale skrypty i szablony z folderu nie trafią do rozmowy | „Wklejona instrukcja działa w zwykłym czacie, ale bez skryptów i szablonów z folderu” |
| D2 | drobne | Część 2, „AI może też skill przeoczyć, więc ważny wywołuj z nazwy” | Brak przypisu, choć w bazie jest karta `gao-2026-vercel-agents-md` (56% pominięć, jedna firma) | Dodać przypis z zastrzeżeniem |
| D2 | drobne | Przypis 1 | Źródło otwierającej liczby nie ma karty w `wiedza/zrodla/`, jest tylko wiersz w module 00 | Założyć kartę |

## Twierdzenia

| Twierdzenie | Źródło | Wynik |
| --- | --- | --- |
| 32% w wersji opublikowanej, „ponad 40%” w roboczej, 758 konsultantów | wiersz w `zrodla.md` modułu 00; oryginałów nie otwarto | zgodne z zapisem w repo, w oryginale nie da się sprawdzić |
| Hasło, dwie osoby z Anthropic, koniec 2025 | tytuł, data (8.12.2025) i opis filmu | zgodne |
| Argument o brakującej wiedzy fachowej i jednym agencie | opis filmu; nagrania nie obejrzano | zgodne |
| Skill to folder z `SKILL.md`, obok pliki dodatkowe | artykuł Anthropic otwarty, specyfikacja z karty | zgodne |
| AI widzi nazwę i opis od początku, resztę czyta później | artykuł Anthropic | zgodne |
| Fragment skilla `research-zrodel` | plik skilla | zgodne w krokach i pułapkach, niezgodne co do zakresu |
| `audyt.py` wypisuje źródła niesprawdzone albo dawno sprawdzone | uruchomiony | zgodne, tylko dla `moduly/` |
| Kruchy krok do skryptu, ocena do instrukcji | Anthropic, best practices, pełny tekst | zgodne (zalecenie, bez danych) |
| 98 skilli, przy 92 bez istotnej różnicy; pomagały procedury pomijane przez AI | SWE-Skills-Bench v2, PDF | zgodne |
| Z 34% do 51% | SkillsBench v4, PDF: 33,9% i 50,5% | zgodne |
| 87 zadań, 13 z pogorszeniem, odrzucanie zadań bez różnicy | SkillsBench, 5.1.3 i opis filtrowania | zgodne |
| Skille napisane przez AI pogorszyły wynik, częściowo przez nieużywanie | SkillsBench, D.6: od −8,1 do −11,5 pkt proc.; 10 z 12 prześledzonych prób | zgodne |
| Obcy skill może uruchomić kod albo wysłać dane | artykuł Anthropic | zgodne |
| „AI samo z siebie często tego nie sprawdzi” (reguła D) | brak | bez źródła |
| AI może przeoczyć skill | na stronie brak, karta w bazie jest | bez źródła |
| „To działa w każdym czacie” | brak | bez źródła |

## Ćwiczenie

- **Sześć reguł:** sprawdzone względem definicji z części 4, ale z widocznym kluczem (tekst strony czytano w całości), więc to nie jest próba w ciemno. A, B, C i F są jednoznaczne, D i E nie.
- **Cztery pytania:** sprawdzone na zmyślonym zadaniu „miesięczny raport reklamacji”. Trzeba było zgadywać przy pytaniu 3: liczby mają być identyczne, a komentarz do nich nie.
- **Prośba o wywiad:** przejrzana, nie przeprowadzona z drugą osobą. Wymienia sześć tematów, więc limit ośmiu pytań wystarcza. Trzeba się domyślić, jak skopiować plik bez utraty nagłówka.
- **Linki:** kotwice na stronie i link do materiału 002 działają. Pięć filmów istnieje, a tytuły się zgadzają (na stronie bez dopisków w nawiasach).

## Czego nie dało się sprawdzić

- `doi.org`, `mitsloan.mit.edu`, `agentskills.io` i `academy.claude.com` były zablokowane w sieci tej sesji. Przed publikacją człowiek powinien otworzyć oba źródła z przypisu 1.
- Długości i treści polecanych filmów oraz tego, czy kurs jest bezpłatny.
- Kroku „otwórz nową rozmowę i wklej plik” oraz przycisku kopiowania w przeglądarce.
- Czasu „10 minut”: to szacunek autora.
