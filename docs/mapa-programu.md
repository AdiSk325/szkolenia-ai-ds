# Mapa programu

> Od 23 grudnia 2026 nowe materiały zaczynają się od pytania i powstają w [materialy/](../materialy/README.md). Ten plan zostaje jako mapa tematów.

Cykl ma 13 modułów na pięciu poziomach i pięć ścieżek. Otwiera go 30-minutowy kick-off 00 dla wszystkich zainteresowanych pracowników. Wspólny rdzeń (01–04) przechodzi każdy. Potem ścieżki się rozchodzą: Chapter Leaderzy idą w prowadzenie zespołu (05), Product Ownerzy w pracę z backlogiem i odkrywaniem potrzeb (12), techniczni w kodowanie i agentów, zespół danych w VS Code i Databricks. Każde szkolenie kończy się „wędką”: sprawdzonymi, bezpłatnymi materiałami po polsku i po angielsku z [biblioteki materiałów otwartych](materialy-otwarte.md), od których uczestnik zacznie szukać dalej. Nie powielamy szkoleń, których w internecie jest mnóstwo. Moduł 11 o modelach otwartych i własnej infrastrukturze jest do wyboru dla ścieżek technicznych, IT i osób decydujących o narzędziach. Pojęcia z całego cyklu zbiera [słownik](slownik.md). Każdy uczestnik przez cały cykl pracuje na jednym własnym zadaniu („zadanie kotwica”) i rozbudowuje jeden własny zestaw narzędzi, więc kolejne moduły dokładają warstwę do tego samego, zamiast zaczynać od zera.

## Poziomy i zależności

```mermaid
flowchart LR
    M00["00 Dlaczego (nie) AI?<br/>kick-off 30 min, dla wszystkich"]
    subgraph P1["Poziom 1: Fundamenty (wszyscy)"]
        M01["01 AI 101"] --> M02["02 Chatboty w praktyce"] --> M03["03 Prompty i instrukcje"]
    end
    subgraph P2["Poziom 2: Praca z AI"]
        M04["04 Skille i agenci bez kodu"]
        M05["05 Chapter Leader z AI"]
        M12["12 Product Owner z AI"]
        M06["06 AI w kodowaniu"]
    end
    subgraph P3["Poziom 3: Budowanie"]
        M07["07 Budowa agentów i skilli"]
        M08["08 Data science w VS Code"]
        M11["11 Modele otwarte i on-prem<br/>do wyboru"]
    end
    subgraph P4["Poziom 4: Platforma"]
        M09["09 Databricks z AI"]
        M10["10 Projekt końcowy"]
    end
    M00 -.-> M01
    M03 --> M04
    M02 --> M05
    M03 --> M12
    M04 -.-> M12
    M03 --> M06
    M04 --> M07
    M06 --> M07
    M06 --> M08
    M08 --> M09
    M07 -.-> M09
    M07 --> M10
    M09 --> M10
    M04 --> M11
    M06 -.-> M11
    M11 -.-> M07
```

Strzałka ciągła to wymaganie wstępne. Przerywana to zalecenie: 00 otwiera cykl dla wszystkich i warto go przejść przed 01, 04 pomaga Product Ownerom w 12, 07 przydaje się w drugiej części 09 (agenci w Databricks), 06 ułatwia pracę z API w 11, a 11 pozwala w 07 budować agentów na modelu lokalnym.

## Ścieżki

| Ścieżka | Dla kogo | Moduły | Łączny czas |
| --- | --- | --- | --- |
| Kick-off | Każdy zainteresowany pracownik, bez zapisów na ścieżkę | 00 | 30 min |
| A. Każdy | Wszyscy pracownicy i współpracownicy | 00, 01, 02, 03, 04 | 8 h |
| B. Chapter Leader | Chapter Leaderzy, kierownicy zespołów kompetencyjnych | A, 05 | 9,5 h |
| E. Product Owner | Product Ownerzy, product managerowie | A, 12 | 10 h |
| C. Twórca | Programiści, inżynierowie, automatyzujący | A, 06, 07, 10 | 19 h + projekt |
| D. Dane | Data scientists, analitycy, data engineers | A, 06, 08, 09, 10 | 22 h + projekt |
| Do wyboru | C, D, IT, architekci, osoby decydujące o narzędziach | 11 (po 04) | +3 h |

Ścieżki liderskie są osobne, bo Chapter Leader prowadzi ludzi i ich rozwój, a Product Owner prowadzi produkt i backlog: inne zadania kotwice, inne ryzyka. Lider z zespołu technicznego może przejść B i C. Moduł 06 jest wspólny dla C i D, bo kodowanie z AI to podstawa pracy w notebookach i w Databricks.

## Wymagania wstępne

| Moduł | Wymaga | Uczestnik przychodzi z |
| --- | --- | --- |
| 00 | nic | ciekawością albo sceptycyzmem i jednym prostym zadaniem z dnia pracy |
| 01 | nic | dostępem do zatwierdzonego chatbota (np. Copilot Chat) |
| 02 | 01 | wybranym zadaniem kotwicą i jego czasem bazowym |
| 03 | 02 | wynikiem zadania kotwicy z chatbotem |
| 04 | 03 | biblioteką co najmniej 3 własnych promptów |
| 05 | 02 | listą obaw zespołu wobec AI i swoim zadaniem kotwicą |
| 06 | 03 + praca z kodem | VS Code z Copilotem, dostępem do repo ćwiczeniowego |
| 07 | 04, 06 | plikiem instrukcji repo z modułu 06 |
| 08 | 06 + Python, pandas | środowiskiem Python w VS Code |
| 09 | 08 (zalecane 07) | dostępem do workspace'u Databricks ćwiczeniowego |
| 10 | 07 lub 09 | pomysłem na problem zespołu do rozwiązania |
| 12 | 03 (zalecane 04) | jednym zadaniem PO jako zadaniem kotwicą (historyjka, notatka z rozmowy z klientem, komunikat o roadmapie) |
| 11 | 04 (zalecane 06) | laptopem z min. 16 GB RAM i zgodą IT na LM Studio lub Ollama |

## Jak moduły się uzupełniają

Trzy nici przechodzą przez cały cykl. Każdy moduł dodaje do nich jedną warstwę i odwołuje się do poprzedniej.

### Nić 1: osobisty zestaw narzędzi (od promptu do agenta)

| Moduł | Uczestnik wychodzi z |
| --- | --- |
| 00 | jednym prostym zadaniem z dnia sprawdzonym z AI w trzech próbach i trzema materiałami, od których zacznie szukać dalej |
| 01 | wybranym zadaniem kotwicą i zmierzonym czasem bazowym |
| 02 | zadaniem kotwicą zrobionym w chatbocie i porównaniem dwóch narzędzi |
| 03 | biblioteką promptów i stałą instrukcją z checklistą weryfikacji |
| 04 | pierwszym skillem zbudowanym bez kodu |
| 05 | kontraktem zespołu i dwiema miarami adopcji AI |
| 12 | szablonem doprecyzowania historyjki z kryteriami akceptacji i checklistą weryfikacji |
| 06 | plikiem instrukcji repo (`copilot-instructions.md` lub `AGENTS.md`) |
| 07 | własnym skillem, agentem i serwerem MCP w repo zespołu |
| 08 | skillem „raport EDA” i checklistą weryfikacji analizy |
| 09 | przestrzenią Genie i prostym agentem w Databricks |
| 11 | modelem otwartowagowym na własnym komputerze i kartą decyzji chmura / on-prem |
| 10 | działającym rozwiązaniem dla swojego zespołu |

### Nić 2: weryfikacja („co jest naszym Lean?”)

Pytanie z szkolenia 00 wraca w każdym module jako pytanie o mechaniczne sprawdzanie: w 01 łapiemy halucynacje, w 03 piszemy checklisty, w 04 testujemy skill na 5 przypadkach, w 06 i 07 testy, CI i ewaluacje agentów, w 08 testy danych i zasadzony błąd metodologiczny, w 09 ewaluacja w MLflow.

### Nić 3: reguła „spróbuj z AI, zostań, jeśli wygrywa”

Teza szkolenia 00 jest regułą działania w całym cyklu. Każdy moduł ma ćwiczenie z pomiarem z AI i bez AI, a jego wyniki zbieramy w [pomiarze skuteczności](pomiar-skutecznosci.md).

### Wątki przekrojowe

| Wątek | Gdzie główny | Gdzie wraca |
| --- | --- | --- |
| Bezpieczeństwo danych (zielone, żółte, czerwone) | 01 | 02, 04, 05, 06, 07, 09 |
| Gdzie AI nie pomaga | 00, 01 | każdy moduł: slajd granicy |
| Kąt lidera | 05, 12 | każdy moduł: sekcja „Kąt lidera” w konspekcie |
| Dalej na własną rękę (wędka) | 00 | każdy moduł: sekcja w konspekcie i one-pagerze, pozycje z [biblioteki](materialy-otwarte.md) |
| Iteracja: nie oceniaj AI po jednej próbie | 00 | 02, 03, 04 |
| Rozwój juniorów i deskilling | 05 | 06, 08 |
| Koszty i licencje | 02 | 07, 09, 11 |
| Modele, dostawcy i sposoby dostępu ([słownik](slownik.md)) | 01, 02 | 06, 09, 11 |
| Dane, które nie mogą wyjść z firmy | 11 | 01, 02, 09 |

## Proponowana kolejność wdrożenia

| Etap | Moduły | Uwagi |
| --- | --- | --- |
| 1. Kick-off | 00 dla wszystkich chętnych | Otwarte zapisy, kilka terminów; kto chce więcej, zapisuje się na 01 |
| 2. Rdzeń | 01–04, co 2 tygodnie | Przerwa między modułami to czas na pracę z zadaniem kotwicą |
| 3. Ścieżki | 05 i 12 równolegle z 04; 06 po 03 | 05 najlepiej po tym, jak zespoły przeszły 01–02 |
| 4. Budowanie | 07, 08, 11 | Grupy do 12 osób, warsztat przy komputerach; 11 przed 07, jeśli agenci mają działać na modelu lokalnym |
| 5. Platforma i projekt | 09, potem 10 | Projekt 4 tygodnie z konsultacjami, na koniec demo day |

Pilotaż każdego modułu w małej grupie (4–6 osób) przed pierwszą pełną edycją. Szczegóły do ustalenia w [pytaniach otwartych](pytania-otwarte.md).
