# Temat: od pisania kodu do pracy z agentami

Stan na 23 grudnia 2026. Strona zasila pytanie „Mam agenta w VS Code. Jak zlecić mu pierwsze zadanie i nie stracić kontroli nad kodem?”.

## W trzech zdaniach

Środek ekranu przesuwa się z pliku na rozmowę: programista coraz mniej pisze, a coraz więcej zleca i sprawdza. Doświadczeni programiści w badaniach nie oddają kontroli, tylko dzielą pracę na małe kroki i oglądają zmiany. Najtrudniejsze jest to, czego nie widać w pojedynczej zmianie: ciche decyzje agenta i obraz całego projektu.

## Cztery etapy

Podział pochodzi z filmu [arjancodes-2026-t3-code](../zrodla/arjancodes-2026-t3-code.md). To doświadczenie jednej osoby, a nie klasyfikacja z badań. Trzecia kolumna to nasze przełożenie na dokumentację [vscode-dobre-praktyki-agentow](../zrodla/vscode-dobre-praktyki-agentow.md) i [vscode-okno-agentow](../zrodla/vscode-okno-agentow.md).

| Etap | Co jest w środku ekranu | W VS Code |
| --- | --- | --- |
| 1. Piszę sam | Plik z kodem | Edytor |
| 2. AI podpowiada | Plik, a obok czat, z którego kopiuję | Podpowiedzi, czat w linii, pytania w czacie |
| 3. Agent zmienia pliki | Diff do przejrzenia | Agent w widoku czatu |
| 4. Prowadzę agentów | Rozmowa i lista zadań, kod w panelu | Okno agentów, kilka sesji naraz |

To nie jest drabina, na której wyżej znaczy lepiej. Dokumentacja VS Code zaleca dobór sposobu do zadania i mówi wprost, kiedy edytować ręcznie.

## Co wiemy

| Teza | Źródła | Pewność |
| --- | --- | --- |
| Doświadczeni programiści sprawdzają, co robi agent, i zlecają małe kroki | [huang-2025-kontroluja-nie-vibe](../zrodla/huang-2025-kontroluja-nie-vibe.md), [chou-2026-menedzerowie-agentow](../zrodla/chou-2026-menedzerowie-agentow.md) | Dość wysoka; małe próby |
| Praca przesuwa się z pisania na sprawdzanie | [chou-2026-menedzerowie-agentow](../zrodla/chou-2026-menedzerowie-agentow.md), [dora-2026-napiecia-ai](../zrodla/dora-2026-napiecia-ai.md) | Dość wysoka |
| Kto starannie czyta kod, nadal często zatwierdza działania agenta bez sprawdzenia (61%) | [wu-2026-zgody-dla-agentow](../zrodla/wu-2026-zgody-dla-agentow.md) | Średnia: jedno źródło, deklaracje |
| Agent po cichu podejmuje decyzje, których nikt mu nie zlecił | [opanujai-2026-myslenie-o-kodzie](../zrodla/opanujai-2026-myslenie-o-kodzie.md), „zmiany ponad prośbę” w [wu-2026-zgody-dla-agentow](../zrodla/wu-2026-zgody-dla-agentow.md) | Średnia |
| Przy zlecaniu całości słabiej rozumie się nowy kod | [shen-2026-nauka-kodowania](../zrodla/shen-2026-nauka-kodowania.md) | Średnia: 52 osoby, czat zamiast agenta |
| Widok zadań zamiast plików zabiera obraz całego projektu | [arjancodes-2026-t3-code](../zrodla/arjancodes-2026-t3-code.md) | Niska: jedna osoba |
| Agent naśladuje także złe wzorce z repozytorium | [kennedy-makai-2025-agenci-w-kodzie](../zrodla/kennedy-makai-2025-agenci-w-kodzie.md) | Niska: doświadczenie jednej osoby |

## Jak zaleca pracować dokumentacja VS Code

1. **Zacznij mało:** jedno zadanie w znanym projekcie, stan zapisany w Git, jasny wynik: [vscode-dobre-praktyki-agentow](../zrodla/vscode-dobre-praktyki-agentow.md).
2. **Zostań na ręcznych zgodach.** To ustawienie domyślne: [vscode-zgody-agentow](../zrodla/vscode-zgody-agentow.md).
3. **Większą zmianę najpierw zaplanuj:** poznaj kod, plan, wykonanie z testami, diff: [vscode-planowanie](../zrodla/vscode-planowanie.md).
4. **Reaguj od razu,** gdy agent zbacza: [vscode-agent-zbacza](../zrodla/vscode-agent-zbacza.md).
5. **Sprawdź diff i uruchom testy.** Punkt przywracania nie cofnie poleceń z terminala: [vscode-przeglad-zmian](../zrodla/vscode-przeglad-zmian.md).
6. **Kilka sesji naraz dopiero potem.** Osobna kopia repo chroni pliki, ale nie ogranicza poleceń ani sieci: [vscode-okno-agentow](../zrodla/vscode-okno-agentow.md).

## Szum wokół filmów

- Film o T3 Code (18 grudnia) wywołał gniewne komentarze i odejścia subskrybentów. Autor odpowiedział cztery dni później: [arjancodes-2026-wyjasnienie](../zrodla/arjancodes-2026-wyjasnienie.md).
- Zarzuty, które sam wymienia: vibe coding, porzucenie jakości, zarabianie na modzie. Odpowiada, że agent bez kontroli robi z kodu bałagan i że właśnie jakością chce się zająć.
- Osobny spór dotyczy samego T3 Code: [biggo-2026-t3-code-telemetria](../zrodla/biggo-2026-t3-code-telemetria.md). W materiale nie polecamy więc T3 Code do pracy służbowej.

## Gdzie źródła się nie zgadzają

**Czy trzeba czytać kod?** ArjanCodes w etapie 4 prawie go nie czyta i opiera się na testach. [willison-2026-antywzorce](../zrodla/willison-2026-antywzorce.md) i [vscode-dobre-praktyki-agentow](../zrodla/vscode-dobre-praktyki-agentow.md) każą czytać, zanim kod pójdzie dalej. W materiale przyjmujemy drugie stanowisko: kod, który trafia do innych, ktoś musi przeczytać.

**Czy agenci przyspieszają pracę?** Nie wiadomo, o ile. [metr-2026-zmiana-badania](../zrodla/metr-2026-zmiana-badania.md) sam nazywa swoje nowsze dane bardzo słabym dowodem. W materiale nie obiecujemy procentów.

## Czego nie wiemy

- Co dokładnie pisali widzowie. Komentarze były ukryte w trybie ograniczonego dostępu, a dyskusji o tych filmach poza YouTube nie znaleźliśmy.
- Co jest włączone w firmowym VS Code: okno agentów, poziomy zgód, inne środowiska niż Copilot. Zależy to od administratora: [vscode-srodowiska-agentow](../zrodla/vscode-srodowiska-agentow.md).
- Jak praca z agentem wpływa na jakość kodu po miesiącach. Badania powyżej to pojedyncze sesje i ankiety.
- Większość stron VS Code znamy ze streszczeń. Na żywo otworzyliśmy planowanie i pierwsze zadanie.

Historie i analogie do kolejnych części: [bank przykładów](../przyklady/kennedy-makai-2025-agenci-w-kodzie.md).

Wątek poboczny: skille opisuje osobna strona tematu, przygotowywana równolegle.
