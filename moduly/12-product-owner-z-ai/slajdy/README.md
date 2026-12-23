# Plan slajdów: 12. Product Owner z AI (v2)

> W repo jest tylko najnowsza wersja, v2. Starsze pliki, o których mowa niżej, są w [historii gita](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/12-product-owner-z-ai/slajdy).

Wersja alternatywna: jedna opowieść z metaforą listy zakupów dla współlokatora. Styl: [docs/styl-wizualny.md](../../../docs/styl-wizualny.md). Kolumny „Akt” i „Typ kadru” są dla prowadzącego (kryteria A1, A5). Prezentacja: [v2/](v2/) ([PDF](v2/prezentacja-v2.pdf), [notatki](v2/notatki-prowadzacego-v2.md)) i wersja żywa: https://claude.ai/artifact/8cBVm5rhd1g9MjSrDTctFh. Appendix: prosta prośba czy proces (81% i 67%), AI w narzędziu do backlogu, szablon prośby, źródła.

| # | Akt | Myśl slajdu | Typ kadru | Źródło | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Wstęp | „Kup coś na obiad.” Telefon zaraz zawibruje | scena | metafora | v2 |
| 2 | Wstęp | Każdy SMS to pytanie, na które znałeś odpowiedź | pytanie |  | v2 |
| 3 | Wstęp | Jedno zdanie w backlogu: ile SMS-ów przyśle zespół? | historia | zmyślona historyjka | v2 |
| 4 | Wstęp | Wersja z AI ma kryterium, o które nikt nie prosił | przed i po | przykład odpowiedzi | v2 |
| 5 | Wstęp | Dopisek bez podstawy to pytanie w przebraniu | animacja „Pytania na refinemencie” | schemat poglądowy | v2 |
| 6 | Budowanie | Historyjka z AI i checklistą zostawia mniej pytań | pytanie (teza) |  | v2 |
| 7 | Budowanie | Lista w czterech częściach; AI dopisało wino | przed i po | metafora | v2 |
| 8 | Budowanie | Kryterium, które da się sprawdzić. Albo nie | szablon |  | v2 |
| 9 | Budowanie | Prośba do historyjki: czego nie wiesz, wpisz jako pytanie | schemat |  | v2 |
| 10 | Kulminacja | Ta sama historyjka, dwie wersje, druga para na ślepo | ćwiczenie |  | v2 |
| 11 | Kulminacja | Checklista przed refinementem | narzędzie |  | v2 |
| 12 | Kulminacja | Ile SMS-ów przysłałaby druga para? | wynik sali | własny pomiar | v2 |
| 13 | Kulminacja | Wygląda kompletnie. Szkic, nie zamiast refinementu | pytanie (kontrargument) |  | v2 |
| 14 | Kulminacja | Historyjki z dziesięciu modeli | liczba | Quattrocchi i in. [badanie] | v2 |
| 15 | Kulminacja | Dwanaście rozmów z klientami | ćwiczenie | dane syntetyczne | v2 |
| 16 | Kulminacja | Synteza mówi, co powiedzieli, nie czego nie powiedzieli | animacja „Dwanaście notatek” | schemat poglądowy | v2 |
| 17 | Kulminacja | Jeden głos: bierzesz do backlogu? | cytat | dane syntetyczne | v2 |
| 18 | Kulminacja | Twoja lista zakupów | ćwiczenie |  | v2 |
| 19 | Zakończenie | AI pisze szybciej, Ty decydujesz, co warto pisać | animacja „Dwa tory” | Scrum Guide 2020 [dokumentacja] | v2 |
| 20 | Zakończenie | Tego nie oddajesz AI | granica | Scrum Guide 2020 [dokumentacja] | v2 |
| 21 | Zakończenie | Interesariusz z trzema stronami: jaki problem? | scena |  | v2 |
| 22 | Zakończenie | Najbliższe dwa sprinty | na wynos |  | v2 |
| 23 | Zakończenie | Dalej na własną rękę | mapa | materiały otwarte | v2 |
| 24 | Zakończenie | Dobra lista zostawia SMS-y, które warto zadać | klamra |  | v2 |

---

# Plan slajdów: 12. Product Owner z AI

Talia v1 (13.12.2026): 19 slajdów głównych i appendix. Slajd wspiera narrację trenera: forma szkolenia (czasy, agenda, numery ćwiczeń) jest w notatkach, nie na slajdach (zasada 12, kryteria S7 i S8). Puenty odsłaniane na klik (`fragment`).

- Podgląd talii (prywatny, do prowadzenia z przeglądarki): https://claude.ai/artifact/6Tj7w1kn3WiYa5k8C55cZf
- Źródło: [v1/zrodlo/](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/12-product-owner-z-ai/slajdy/v1/zrodlo) (deck.json, deck.css, slides/*.html z notatkami w `<aside>`)
- Eksporty: [prezentacja-v1.html](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/12-product-owner-z-ai/slajdy/v1/prezentacja-v1.html), [prezentacja-v1.pdf](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/12-product-owner-z-ai/slajdy/v1/prezentacja-v1.pdf) (plan B), [notatki-prowadzacego-v1.md](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/12-product-owner-z-ai/slajdy/v1/notatki-prowadzacego-v1.md)

| # | Id | Myśl slajdu | Źródło i oznaczenie |
| --- | --- | --- | --- |
| 1 | cover | Historyjka przed czwartkiem | |
| 2 | jedno-zdanie | Historyjka w jednym zdaniu: ile pytań zada zespół? | historyjka syntetyczna |
| 3 | wersja-ai | Wersja z AI wygląda dobrze; jedno kryterium jest wymyślone | nagranie demo |
| 4 | teza | Historyjka z AI i checklistą zostawia zespołowi mniej pytań | teza do sprawdzenia |
| 5 | lean-po | Testowalne kryterium: da się sprawdzić albo nie | |
| 6 | prosba | Prośba w czterech częściach; czego nie wiesz, wpisz jako pytanie | |
| 7 | cw1 | Ta sama historyjka, dwie wersje, druga para liczy pytania | ćwiczenie 1 |
| 8 | checklista | Pięć punktów przed refinementem | |
| 9 | wynik | Ile pytań zadała druga para? | własny pomiar grupy |
| 10 | kompletne | Wygląda kompletnie: szkic do refinementu, nie zamiast | kontrargument |
| 11 | badanie | Historyjki z modeli: podobne, mniej różnorodne, rzadziej spełniają kryteria | Quattrocchi i in. 2025 [badanie, preprint] |
| 12 | cw2 | Dwanaście rozmów z klientami | ćwiczenie 2, dane syntetyczne |
| 13 | synteza | Wzorzec czy pojedynczy głos (notatka 6) | |
| 14 | cw3 | Twoja historyjka i Twój szablon | ćwiczenie 3 |
| 15 | granica | Tego nie oddajesz AI | Scrum Guide 2020 [dokumentacja] |
| 16 | interesariusz | Wymagania z AI: zapytaj o problem | |
| 17 | dwa-tygodnie | Najbliższe dwa sprinty: z AI, bez AI, policz pytania | |
| 18 | wedka | Gdzie szukać dalej | biblioteka materiałów otwartych |
| 19 | finale | Zdanie zostaje Twoje | klamra |

## Appendix

| Id | Po co |
| --- | --- |
| sep-app | separator |
| gherkin | prosta prośba czy rozbudowany proces: 81% vs 67% przypadków brzegowych (Siddeeq i in. 2026, preprint) |
| narzedzie | AI wbudowane w narzędzie do backlogu: szablon działa wszędzie, licencja i zasady danych firmy |
| szablon | pełny szablon prośby do skopiowania |
| zrodla | źródła |
