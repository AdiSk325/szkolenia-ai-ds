# Temat: jak sprawdzać odpowiedzi AI

Stan na 23 grudnia 2026. Podstawa: 22 karty źródeł. Strona zasila pytanie „AI brzmi pewnie. Skąd mam wiedzieć, czy ma rację, zanim wyślę to dalej?”.

## W trzech zdaniach

Po tonie odpowiedzi nie poznasz, czy AI ma rację, a dobre wyjaśnienie potrafi uśpić czujność jeszcze bardziej. Najpewniej sprawdza to, co jest poza rozmową: otwarte źródło, dokument, własne przeliczenie. Nie trzeba sprawdzać wszystkiego, tylko te zdania, których błąd by zaszkodził.

## Co wiemy

| Teza | Źródła | Pewność |
| --- | --- | --- |
| Pewny ton nie mówi, czy odpowiedź jest dobra. Modele uczą się zgadywać zamiast mówić „nie wiem” | [kalai-2025-skad-halucynacje](../zrodla/kalai-2025-skad-halucynacje.md), [jazwinska-2025-cytowanie-newsow](../zrodla/jazwinska-2025-cytowanie-newsow.md) | Dość wysoka |
| Przekonujące wyjaśnienie zwiększa zaufanie także do błędnej odpowiedzi | [kim-2025-zrodla-i-wyjasnienia](../zrodla/kim-2025-zrodla-i-wyjasnienia.md) | Średnia: jedno mocne źródło, 308 osób |
| Gdy AI da odpowiedź, rzadziej szukamy sami: 19% wobec 93% pytań | [kim-2024-nie-jestem-pewien](../zrodla/kim-2024-nie-jestem-pewien.md) | Średnia: jedno źródło, deklaracje, pytania medyczne |
| Podane źródła pomagają, ale nie wystarczą: zgoda z błędną odpowiedzią spada z 78% do 68% | [kim-2025-zrodla-i-wyjasnienia](../zrodla/kim-2025-zrodla-i-wyjasnienia.md) | Średnia: jedno źródło |
| Przypis nie znaczy, że źródło potwierdza zdanie | [wu-2025-przypisy-medyczne](../zrodla/wu-2025-przypisy-medyczne.md), [ebu-bbc-2025-wiadomosci](../zrodla/ebu-bbc-2025-wiadomosci.md) | Wysoka |
| Streszczenia gubią zastrzeżenia i uogólniają | [peters-2025-streszczenia](../zrodla/peters-2025-streszczenia.md), brak kontekstu także w [ebu-bbc-2025-wiadomosci](../zrodla/ebu-bbc-2025-wiadomosci.md) | Dość wysoka; dokumentów firmowych nikt z nich nie badał |
| Sprawdzanie to głównie nawyk: jedni sprawdzają zawsze, inni nigdy | [yazan-2026-decyzja-o-sprawdzeniu](../zrodla/yazan-2026-decyzja-o-sprawdzeniu.md), zgodnie z tym [caulfield-2025-trzy-ruchy](../zrodla/caulfield-2025-trzy-ruchy.md) | Średnia |
| Ogólne „AI może się mylić” działa słabo. Lepiej rokuje wskazanie, gdzie dokładnie się myli | [blanchard-2026-przeglad-halucynacji](../zrodla/blanchard-2026-przeglad-halucynacji.md) | Średnia: przegląd, dowodów na drugą część jest mało |

## Sposoby sprawdzania, od najmocniejszego

Kolejność to nasz wniosek ze źródeł. Nikt nie porównał wszystkich sposobów w jednym badaniu.

| Sposób | Co o nim wiemy |
| --- | --- |
| **Otwórz źródło i znajdź w nim to zdanie** | Zalecają go [microsoft-walidacja-copilot](../zrodla/microsoft-walidacja-copilot.md), [openai-pl-czy-mowi-prawde](../zrodla/openai-pl-czy-mowi-prawde.md) i [caulfield-2025-trzy-ruchy](../zrodla/caulfield-2025-trzy-ruchy.md). Sam widok linku to za mało |
| **Porównaj z dokumentem, który masz** | Dobre przy streszczeniach. Szukaj tego, czego brakuje: warunków, wyjątków, „w niektórych przypadkach” |
| **Zapytaj od nowa, w nowym czacie albo w innym narzędziu** | Różne odpowiedzi to sygnał ostrzegawczy: [manakul-2023-selfcheckgpt](../zrodla/manakul-2023-selfcheckgpt.md). Zgodne nie są dowodem. Sięgnięcie po drugie AI wiązało się z lepszą trafnością: [yazan-2026-decyzja-o-sprawdzeniu](../zrodla/yazan-2026-decyzja-o-sprawdzeniu.md) |
| **Poproś AI, żeby wskazało słabe miejsca** | Pomaga znaleźć, co sprawdzić, ale niczego nie potwierdza: [microsoft-walidacja-copilot](../zrodla/microsoft-walidacja-copilot.md) |
| **Zapytaj „czy na pewno?”** | Najsłabsze. Model może zmienić dobrą odpowiedź na złą: [laban-2024-czy-na-pewno](../zrodla/laban-2024-czy-na-pewno.md), nowsze modele rzadziej: [swaybench-2026-uleganie](../zrodla/swaybench-2026-uleganie.md) |

## Jakich błędów szukać

1. **Zmyślone źródło**: publikacja, przepis albo cytat, który nie istnieje. Przykład z Polski: [notes-from-poland-2025-exdrog](../zrodla/notes-from-poland-2025-exdrog.md).
2. **Prawdziwe źródło, inna treść**: link działa, ale zdania tam nie ma.
3. **Zły szczegół**: data, liczba, nazwisko.
4. **Za szeroki wniosek**: „w tej grupie” zamienia się w „zawsze”.
5. **Pominięty warunek**: streszczenie jest prawdziwe, ale brakuje w nim wyjątku.
6. **Przytakiwanie**: AI przyjmuje błędne założenie z pytania. Więcej: [biecek-2025-czterej-jezdzcy](../zrodla/biecek-2025-czterej-jezdzcy.md).

Lista to nasze uporządkowanie, a nie klasyfikacja z jednego źródła.

## Gdzie źródła się nie zgadzają

**Czy AI może sprawdzać AI?** [huang-2024-samokorekta](../zrodla/huang-2024-samokorekta.md) pokazuje, że samo „sprawdź się” bez nowej informacji nie pomaga. [yazan-2026-decyzja-o-sprawdzeniu](../zrodla/yazan-2026-decyzja-o-sprawdzeniu.md) i [caulfield-2025-trzy-ruchy](../zrodla/caulfield-2025-trzy-ruchy.md) widzą wartość w dodatkowym narzędziu AI. Da się to pogodzić: liczy się, czy sprawdzenie wnosi coś nowego (inne źródło, wyszukiwanie), a nie to, kto sprawdza.

**Czy „czy na pewno?” nadal szkodzi?** W modelach z 2023 r. odpowiedź zmieniała się w 46% przypadków. W najnowszych pod naciskiem ustępuje 2–19% poprawnych odpowiedzi o faktach. Badania mierzyły co innego, więc nie wolno zestawiać tych liczb jako spadku.

**Czy szukanie w sieci wystarcza?** W [yazan-2026-decyzja-o-sprawdzeniu](../zrodla/yazan-2026-decyzja-o-sprawdzeniu.md) odwiedzanie zwykłych stron nie wiązało się z lepszą trafnością. Pytania były jednak podchwytliwe, a badacze nie wiedzą, co uczestnicy przeczytali. Wniosek praktyczny: szukaj źródła tego konkretnego zdania, a nie „czegoś na ten temat”.

## Głosy krytyczne

- Sprawdzanie wszystkiego zjada zysk z AI, dlatego potrzebny jest wybór: [caulfield-2025-trzy-ruchy](../zrodla/caulfield-2025-trzy-ruchy.md).
- AI nie jest z zasady gorsze od wyszukiwarki. W teście omawianym przez [demagog-2026-chatboty](../zrodla/demagog-2026-chatboty.md) osoby z chatbotem nauczyły się podobnie dużo co osoby z Google.
- Jakość rośnie: w części BBC istotne problemy spadły z 51% do 37%: [ebu-bbc-2025-wiadomosci](../zrodla/ebu-bbc-2025-wiadomosci.md).

## Czego nie wiemy

- Jak często myli się Copilot Chat w zwykłych zadaniach biurowych po polsku. Liczby pochodzą z wiadomości, medycyny i nauki.
- Czy krótkie ćwiczenie szukania błędów daje trwały nawyk. Nie znaleźliśmy badania takiego ćwiczenia.
- Ile czasu warto poświęcić na sprawdzanie. Zasady doboru do stawki będą naszą praktyczną radą.
- Brakuje świeżej debaty na ten temat. Z rozmów mamy [radio-naukowe-2026-biecek](../zrodla/radio-naukowe-2026-biecek.md), której jeszcze nikt z nas nie przesłuchał.
- Jak pokazuje źródła konkretna firmowa instalacja: [microsoft-copilot-chat-zrodla](../zrodla/microsoft-copilot-chat-zrodla.md) zależy od ustawień administratora.

## Dodatkowo

Ludzie sprawdzają głównie dla siebie i przed przekazaniem dalej (52%), ale zawsze sprawdza tylko 14 osób na 1000: [warren-2026-wskazniki-wiarygodnosci](../zrodla/warren-2026-wskazniki-wiarygodnosci.md). Moment „zanim wyślę dalej” jest więc dobrym zaczepem dla całego materiału.
