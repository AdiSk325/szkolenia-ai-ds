# 04. Skille i agenci bez kodu

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 2 Praca z AI |
| Ścieżki | A, B, C, D (wszyscy) |
| Czas | 120 min |
| Forma | warsztat przy komputerach |
| Liczba osób | do 12 |
| Wymagania wstępne | 03 |
| Narzędzia i dostępy | narzędzie do budowy agentów bez kodu dostępne w firmie (np. agenci w Microsoft 365 Copilot, GPTs, Projekty, Gemy) |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

## Po tym szkoleniu uczestnik…

…zamienia zadanie, które robi trzeci raz, w skill lub prostego agenta, testuje go na 5 przypadkach i wie, kiedy agent potrzebuje człowieka w pętli.

## Teza do obalenia

„Jeśli robisz coś trzeci raz, zamień to w skill.” Ćwiczenie 2 mierzy czas zadania kotwicy ze skillem i porównuje z promptem z modułu 03.

## Bohater i jego poniedziałek

Osoba, która ma działającą instrukcję z modułu 03 i kopiuje ją do każdej nowej rozmowy.

## Cele

Uczestnik potrafi:

1. rozróżnić prompt, instrukcję, skill, agenta i automatyzację na drabinie autonomii
2. zaprojektować skill na karcie: wejście, kroki, wyjście, kryteria, przypadki brzegowe
3. zbudować skill lub agenta w dostępnym narzędziu i przetestować go na 5 przypadkach
4. wskazać ryzyka agenta (uprawnienia, dane, kaskada błędów) i miejsce na człowieka w pętli

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:05 | Demo: agent wykonuje wieloetapowe zadanie od pliku do gotowego dokumentu | demo (nagranie) | Pokaż, potem powiedz |
| 0:05–0:10 | Teza i agenda | kadr z tezą | Obietnica |
| 0:10–0:30 | Drabina autonomii: prompt, instrukcja, skill, agent, automatyzacja; słownik | jeden schemat budowany krok po kroku | Wspólny język |
| 0:30–0:40 | Gdzie to jest w naszych narzędziach; platformy bez kodu i low-code (Copilot Studio, n8n) jako kolejny szczebel | zrzuty ekranu | Uczestnik widzi swoje narzędzie |
| 0:40–1:05 | Ćwiczenie 1: Karta skilla dla zadania kotwicy | ćwiczenie indywidualne | Projekt przed budową |
| 1:05–1:10 | Przerwa |  |  |
| 1:10–1:35 | Ćwiczenie 2: Zbuduj i przetestuj na 5 przypadkach | ćwiczenie indywidualne | Sprawdza tezę |
| 1:35–1:50 | Ryzyka agentów: uprawnienia, dane, kaskada błędów, człowiek w pętli | kadry z przykładami | Granica |
| 1:50–2:00 | Podsumowanie, ścieżki dalej (05, 06), ankieta | wezwanie do działania | Miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Karta skilla](cwiczenia/cw-01-karta-skilla.md) | 25 min | indywidualnie | 2 |
| 2 | [Zbuduj i przetestuj](cwiczenia/cw-02-zbuduj-i-przetestuj.md) | 25 min | indywidualnie | 3 |

## Kąt lidera

Lider decyduje, które skille zespołu są wspólne, kto je utrzymuje i kto zatwierdza agenta z dostępem do danych lub możliwością wysyłania wiadomości.

## Gdzie AI nie pomaga

Agent nie powinien sam wysyłać wiadomości na zewnątrz, zmieniać danych produkcyjnych ani podejmować decyzji o ludziach. Zadanie robione raz nie potrzebuje skilla.

## Najsilniejszy kontrargument

> To przecież tylko zapisany prompt.

Odpowiedź: Na pierwszym szczeblu tak. Różnica pojawia się, gdy skill ma przykłady, kryteria, przypadki testowe i narzędzia, a zespół może go używać bez autora. Test na 5 przypadkach to pokazuje.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [skill, ewaluacja](../../docs/slownik.md#5-praca-z-modelem-prompty-instrukcje-skille)
- [agent, narzędzie, człowiek w pętli; platformy bez kodu: Copilot Studio, n8n](../../docs/slownik.md#6-agenci-i-narzędzia-do-budowy-agentów)
- [RAG, dedykowany chatbot](../../docs/slownik.md#4-sposoby-dostępu-do-modeli)

## Powiązania w cyklu

- Korzysta z: 03: instrukcja z checklistą
- Przygotowuje do: 05 (liderzy), 06 (techniczni), 07: skille w kodzie zamiast w interfejsie
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Czy potrafisz wyjaśnić różnicę między skillem a agentem?
    - Czy masz zadanie, które warto zamienić w skill?
- Ćwiczenie sprawdzające tezę: ćwiczenie 2 „Zbuduj i przetestuj”
- Miara po 30 dniach: Liczba skilli i agentów w bibliotece zespołu; ile z nich używa ktoś inny niż autor

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Ściąga dla uczestników: [materialy/sciaga-skill.md](materialy/sciaga-skill.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| W firmie nie ma narzędzia do budowy agentów bez kodu | Wariant: skill jako dokument z instrukcją i przykładami wklejany do chatbota lub projektu |
| Narzędzia agentowe zmieniają się co kwartał | Uczyć drabiny i karty skilla, a narzędzie pokazywać jako jedną realizację |

## Pytania otwarte

- [ ] Które narzędzie do budowy agentów jest dostępne i zatwierdzone (np. agenci w M365 Copilot, wymaga licencji?)
- [ ] Zasady zatwierdzania agentów z dostępem do danych
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
