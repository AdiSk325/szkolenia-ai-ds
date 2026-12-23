# 12. Product Owner z AI: backlog, głos klienta, decyzje

Konspekt trenera. Prezentacja v2 (opowieść o liście zakupów dla współlokatora, trzy animacje): [PDF](slajdy/v2/prezentacja-v2.pdf), [notatki prowadzącego](slajdy/v2/notatki-prowadzacego-v2.md), wersja żywa https://claude.ai/artifact/8cBVm5rhd1g9MjSrDTctFh. Materiał dla uczestnika po szkoleniu: [po-szkoleniu.md](materialy/po-szkoleniu.md) ([PDF](materialy/po-szkoleniu.pdf)). Poprzednia wersja: [v1](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/12-product-owner-z-ai/slajdy/v1). Ścieżka E powstała 13.12.2026, po zmianie odbiorcy kick-offu; Chapter Leaderzy mają osobny moduł [05](../05-lider-zespolu-z-ai/README.md).

| | |
| --- | --- |
| Poziom | 2 Praca z AI |
| Ścieżki | E. Product Owner |
| Czas | 120 min |
| Forma | warsztat online (Teams z pokojami dla par) lub stacjonarnie, praca w parach przy własnym komputerze |
| Liczba osób | 6–16 (parzysta liczba par do wymiany wersji) |
| Wymagania wstępne | 03 (zalecane 04) |
| Narzędzia i dostępy | Copilot Chat na koncie firmowym (albo inny zatwierdzony chatbot); własny backlog tylko do podglądu (ćwiczenie 3) |
| Status | wersja alternatywna v2 do akceptacji trenera (13.12.2026); v1 zostaje jako wersja zapasowa; przed pilotażem nagranie pokazu, test w Copilot Chat i pytania otwarte |
| Fakty o narzędziach sprawdzone | 2026-12-13 (źródła w [materialy/zrodla.md](materialy/zrodla.md)); powtórzyć przed edycją, jeśli minęło 30 dni |

## Po tym szkoleniu uczestnik…

…ma zapisany własny szablon prośby do doprecyzowania historyjki i checklistę przed refinementem, sprawdzone na jednej pozycji ze swojego backlogu (albo na historyjce zapasowej), wie z pomiaru grupy, czy historyjka z AI zostawia zespołowi mniej pytań, i wie, których decyzji produktowych nie oddaje AI.

## Teza do obalenia

„Historyjka doprecyzowana z AI i sprawdzona checklistą zostawia zespołowi mniej otwartych pytań niż historyjka pisana bez AI w tym samym czasie.” Sprawdzamy w ćwiczeniu 1: druga para, nie wiedząc, która wersja jest z AI, zapisuje pytania do obu wersji tej samej historyjki (syntetycznej). Teza przetrwa, jeśli w większości par wersja z AI dostała mniej pytań. Jeśli nie, mówimy to na głos i pytamy, czy winna była prośba, sprawdzanie czy sama historyjka. Druga miara: liczba kryteriów dopisanych przez AI bez podstawy, bo historyjka „bez pytań”, ale z wymyślonym kryterium, to nie wygrana.

## Bohater i jego poniedziałek

Product Owner, który w czwartek ma refinement, a w backlogu leży pięć historyjek w jednym zdaniu. Po szkoleniu dwie z nich doprecyzuje z AI w 20 minut, a na refinemencie zespół zada mniej pytań typu „a co, jeśli…”.

## Cele

Uczestnik potrafi:

1. doprecyzować historyjkę z AI: kontekst, kryteria akceptacji w formie „zakładając, gdy, wtedy”, przypadki brzegowe
2. sprawdzić wynik checklistą: czy każde kryterium da się przetestować, czy nic nie zostało wymyślone
3. zrobić z AI syntezę notatek z rozmów z klientami (dane syntetyczne) i odróżnić wzorzec od pojedynczego głosu
4. wskazać, czego nie oddaje AI: trzy decyzje (kolejność backlogu, cel produktu, „nie” dla interesariusza) i rozmowę z klientem
5. zaplanować zadanie kotwicę PO na dwa najbliższe sprinty z pomiarem z AI i bez AI

## Opowieść

Jeden wątek (kryteria A1–A8): Product Owner ma refinement w czwartek, a w backlogu leżą historyjki w jednym zdaniu. Metafora prowadząca: **lista zakupów dla współlokatora**. „Kup coś na obiad” przynosi serię SMS-ów ze sklepu, tak jak historyjka w jednym zdaniu przynosi serię pytań na refinemencie. Lista w czterech częściach (oczekiwanie, kontekst, forma, zasady) zostawia jeden SMS, i to dobry. Lista dopisana przez AI ma wino, o które nikt nie prosił: kryterium bez podstawy. Metafora wraca w ćwiczeniu 1 (druga para „wysyła SMS-y”), w wyniku („butelki wina”), w ćwiczeniu 3 („Twoja lista zakupów”) i w klamrze.

| Akt | Co się dzieje | Kadry |
| --- | --- | --- |
| Wstęp (0:00–0:09) | „Kup coś na obiad”, SMS-y ze sklepu, jedno zdanie w backlogu, wersja z AI z kryterium o 14 dniach, animacja „Pytania na refinemencie” | scena, pytanie, historia, przed i po, animacja |
| Budowanie (0:09–0:20) | Teza, lista w czterech częściach z winem od AI, sprawdzalne kryterium, prośba do historyjki | pytanie (teza), przed i po, szablon, schemat |
| Kulminacja (0:20–1:40) | Ćwiczenie 1 na ślepo, checklista, wynik sali (teza może przegrać), kontrargument, badanie, ćwiczenie 2 z animacją „Dwanaście notatek”, pojedynczy głos, ćwiczenie 3 | ćwiczenie, narzędzie, wynik sali, pytanie, liczba, ćwiczenie, animacja, cytat, ćwiczenie |
| Zakończenie (1:40–2:00) | Animacja „Dwa tory”, czego nie oddajesz AI, interesariusz, dwa sprinty, wędka, klamra | animacja, granica, scena, na wynos, mapa, klamra |

**Animacje** (Manim, schematy poglądowe, bez dźwięku; prowadzący mówi według scenariusza): [Pytania na refinemencie](animacje/pytania-na-refinemencie/), [Dwanaście notatek](animacje/dwanascie-notatek/) (tylko po ćwiczeniu 2, bo odsłania klucz), [Dwa tory](animacje/dwa-tory/). Pliki MP4 są poza repo, w plikach projektu `szkolenia-ai/animacje/12-product-owner/`.

**Na wynos:** szablon prośby do historyjki, checklista przed refinementem z punktem „co AI dopisało bez podstawy”, zadanie na dwa sprinty z pomiarem pytań. **Miara sukcesu:** ile osób po 30 dniach użyło szablonu w co najmniej jednym refinemencie i zmierzyło pytania z AI i bez AI.

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:02 | Hak: „Kup coś na obiad.” i SMS-y ze sklepu | scena, pytanie do czatu | Metafora prowadząca |
| 0:02–0:09 | Jedno zdanie w backlogu (historyjka pokazu, inna niż w ćwiczeniu), wersja z AI w minutę i kryterium, o które nikt nie prosił; animacja „Pytania na refinemencie” | nagranie lub pokaz na żywo, animacja | Pokaż, potem powiedz |
| 0:09–0:20 | Teza; lista zakupów w czterech częściach i wino od AI; kryterium, które da się sprawdzić; prośba do historyjki („czego nie wiesz, wpisz jako pytanie”) | 4 kadry, pytanie do sali | Cel 1, weryfikacja |
| 0:20–0:48 | Ćwiczenie 1: Historyjka z AI i bez AI, pomiar na ślepo; checklista; omówienie przy kadrze z wynikiem (0:41–0:48) | pokoje po dwie pary, ankieta, wynik sali | Cele 1, 2; sprawdza tezę |
| 0:48–0:58 | Kontrargument „wygląda kompletnie”; co mówią badania | 2 kadry | Wynik i jego granice |
| 0:58–1:23 | Ćwiczenie 2: Głos klienta z 12 notatek; omówienie z animacją „Dwanaście notatek” i pytaniem o pojedynczy głos (1:16–1:23) | indywidualnie, ankieta, animacja | Cel 3 |
| 1:23–1:40 | Ćwiczenie 3: Twoja lista zakupów (własny backlog albo historyjka zapasowa); zapis szablonu | indywidualnie | Cele 1, 2 na własnym zadaniu |
| 1:40–1:50 | Animacja „Dwa tory”; czego nie oddajesz AI; interesariusz z wymaganiami z AI | animacja, kadr, pytanie do sali | Cel 4, granica |
| 1:50–2:00 | Dwa sprinty z pomiarem, ankieta „po”, wędka, klamra („Parmezan był tylko tarty”) | wezwanie do działania, ankieta | Cel 5, pomiar |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Historyjka z AI i bez AI](cwiczenia/cw-01-historyjka-z-ai.md) | 30 min | pary | 1, 2 |
| 2 | [Głos klienta z 12 notatek](cwiczenia/cw-02-glos-klienta.md) | 25 min | indywidualnie | 3 |
| 3 | [Twoja historyjka](cwiczenia/cw-03-twoja-historyjka.md) | 17 min | indywidualnie | 1, 2 |

Cel 4 sprawdza pytanie do sali przy slajdzie „czego nie oddajesz” (czat: jedna decyzja z ostatniego sprintu, której nie oddałbyś AI), cel 5 pole „zadanie kotwica” w ankiecie „po”.

## Kąt lidera

Product Owner prowadzi zespół i rozmowy z interesariuszami, choć nie jest ich przełożonym. Gdy interesariusz przynosi wymagania „napisane przez AI”, PO pyta o problem, nie o tekst. Gdy zespół dostaje historyjki doprecyzowane z AI, PO mówi o tym jawnie i odpowiada za ich treść tak samo jak bez AI.

## Gdzie AI nie pomaga

Kolejność backlogu i cel produktu to decyzje PO; według Scrum Guide PO odpowiada za maksymalizację wartości produktu i zarządzanie backlogiem (oznaczenie: dokumentacja). AI nie zastąpi rozmowy z klientem: synteza notatek pokazuje, co powiedzieli, a nie, czego nie powiedzieli. AI nie powie „nie” interesariuszowi za Ciebie.

## Najsilniejszy kontrargument

> Historyjka z AI wygląda kompletnie, więc zespół przestaje zadawać pytania. To gorzej niż krótka historyjka, która zmusza do rozmowy.

Odpowiedź (prowadzący mówi ją przy wyniku ćwiczenia 1, zanim zrobi to sala): dlatego w ćwiczeniu liczymy pytania drugiej pary, a checklista ma punkt „co AI dopisało bez podstawy”. Doprecyzowanie z AI to szkic do refinementu, nie jego zastępstwo. Jeśli w Twoim zespole rozmowa ginie, wracasz do krótszej historyjki: reguła „Spróbuj z AI. Zostań, jeśli wygrywa” działa w obie strony. Zastrzeżenie do badań: preprint o historyjkach z 10 modeli (2025) mówi, że są podobne do ludzkich, ale mniej różnorodne i rzadziej spełniają kryteria akceptacji; to inne modele niż Copilot Chat i symulowane wywiady, więc nie obiecujemy wyniku, tylko mierzymy go na sali.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [halucynacja, zadanie kotwica, weryfikacja formalna](../../docs/slownik.md#1-podstawy)
- [Product Owner, backlog, refinement, sprint, historyjka użytkownika, kryteria akceptacji, preprint](../../docs/slownik.md#10-decyzje-językowe)
- [prompt, instrukcja stała, skill](../../docs/slownik.md#5-praca-z-modelem-prompty-instrukcje-skille)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Sztuczna inteligencja i zarządzanie produktem](https://www.atlassian.com/pl/agile/product-management/pm-and-ai) (MO-D13)<br>[Anthropic Academy: AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/) (MO-D4)<br>[OpenAI Academy](https://academy.openai.com) (MO-D5) | PL, EN | po polsku: przegląd zastosowań AI w pracy produktowej, discovery i wymagania (tego nie robimy na sali; tekst dostawcy); kurs o nawykach dobrej pracy z AI; ścieżki „Apply AI at Work” i „Lead AI Adoption” |
| Kursy i szkolenia | [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) (MO-K2)<br>PL: brak sprawdzonego kursu dla Product Ownerów (stan 2026-12-13) | EN, PL | jak ekspert pracuje z modelami: dobre do własnych notatek z discovery |
| Podcasty | [AI and the Future of Product Ownership](https://www.scrum.org/resources/ai-and-future-product-ownership) (MO-P6)<br>[Lenny's Podcast](https://podcasts.apple.com/us/podcast/lennys-podcast-product-career-growth/id1627920305) (MO-P4)<br>[AI CODZIENNIE, czyli co słychać w sztucznej inteligencji](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig) (MO-P1) | EN, PL | 40 minut o tym, jak AI zmienia rolę PO; wywiady z liderami produktu o pracy z AI; po polsku, ogólnie o AI |
| Wywiady i rozmowy | [Lenny's Podcast](https://podcasts.apple.com/us/podcast/lennys-podcast-product-career-growth/id1627920305) (MO-P4)<br>PL: brak sprawdzonej rozmowy dla Product Ownerów (stan 2026-12-13) | EN | odcinki z gośćmi, np. o roli product managera w erze AI |
| Debaty | [The Hopkins Forum: Will AI Make Work Obsolete?](https://opentodebate.substack.com/p/the-hopkins-forum-will-ai-make-work) (MO-B1)<br>[Czy sztuczna inteligencja pomoże Polsce?](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2) | EN, PL | debata o pracy: argumenty do rozmów z interesariuszami; po polsku: panel o AI w gospodarce |

## Powiązania w cyklu

- Korzysta z: 00 (próbuj kilka razy, zasady i forma), 03 (prompt i stała instrukcja), zalecane 04 (skill)
- Przygotowuje do: zamiany szablonu historyjki w skill zespołu (04), projektu końcowego (10) jako odbiorca demo
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Ile historyjek w ostatnim sprincie doprecyzowałeś z AI?
    - Czy masz checklistę, którą sprawdzasz historyjkę przed refinementem?
- Ćwiczenie sprawdzające tezę: liczba pytań drugiej pary do wersji z AI i bez AI oraz liczba dopisków bez podstawy (ćwiczenie 1), zbiorczo w „Historii edycji”; w ćwiczeniu 2 odsetek osób, u których AI dobrze policzyło sprawdzany problem
- Ankieta „przed”: z zaproszeniem dzień wcześniej; ankieta „po”: minuty 1:50–1:53 i po 30 dniach
- Miara po 30 dniach: odsetek uczestników, którzy używają szablonu w co najmniej jednym refinemencie; ich deklarowana liczba pytań „a co, jeśli…” na refinemencie przed i po

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Prezentacja v2: [slajdy/v2/](slajdy/v2/) (HTML, PDF, notatki prowadzącego, kadry animacji, źródło w `zrodlo/`); v1 zapasowa: [slajdy/v1/](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/12-product-owner-z-ai/slajdy/v1)
- Animacje: [animacje/](animacje/) (scena Manim i scenariusz narracji dla każdej)
- Materiał po szkoleniu: [materialy/po-szkoleniu.md](materialy/po-szkoleniu.md) ([PDF](materialy/po-szkoleniu.pdf))
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Historyjka ćwiczeniowa, checklista i historyjka zapasowa: [materialy/historyjka-cwiczeniowa.md](materialy/historyjka-cwiczeniowa.md)
- Notatki klientów: [materialy/notatki-klientow.md](materialy/notatki-klientow.md)
- Klucze do ćwiczeń 1–3 (tylko dla trenera, nie wysyłać przed ćwiczeniami): [materialy/klucze-trenera.md](materialy/klucze-trenera.md)
- Ściąga z szablonem prośby: [materialy/sciaga-12.md](materialy/sciaga-12.md)
- Teksty do czatu: [materialy/teksty-do-czatu.md](materialy/teksty-do-czatu.md); scenariusz nagrania: [materialy/nagranie-12.md](materialy/nagranie-12.md)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md); benchmark: [materialy/benchmark.md](materialy/benchmark.md)
- One-pager: [one-pagery/szkolenia/12-product-owner-z-ai.md](../../one-pagery/szkolenia/12-product-owner-z-ai.md)

## Przygotowanie trenera

- Tydzień przed: sprawdzić źródła starsze niż 30 dni i linki z „Dalej na własną rękę”; zapytać organizatora, jakie narzędzie do backlogu ma firma i czy uczestnicy mogą na szkoleniu otworzyć własny backlog do podglądu.
- Nagranie pokazu według [scenariusza](materialy/nagranie-12.md); test ćwiczeń 1 i 2 w Copilot Chat na koncie bez licencji Microsoft 365 Copilot (czy dopisuje kryteria, czy dobrze liczy notatki); wynik testu do klucza.
- Z czego prezentujesz: z artefaktu Slides w trybie prezentacji (odsłony na klik działają tylko tam) albo z pptx pobranego z artefaktu (Udostępnij, Eksport). Artefakt jest prywatny dla autora: trener zastępczy prosi właściciela (Adrian) o udostępnienie albo o pptx najpóźniej dwa dni przed szkoleniem. Plan B: PDF z repo; odsłony są w nim od razu, więc przy slajdach z odsłoną najpierw zadaj pytanie, a dopiero potem przełącz slajd.
- Gdy nie ma nagrania i testu w Copilot Chat: pokaz na żywo jest możliwy, a slajd „wersja z AI” jest oznaczony jako przykład; notatki slajdu mówią, co powiedzieć, gdy model niczego nie dopisze. Klucze do ćwiczeń są w [klucze-trenera.md](materialy/klucze-trenera.md); nie wysyłaj ich przed ćwiczeniami.
- Dzień wcześniej: ankieta „przed” z zaproszeniem (rdzeń i dwa pytania modułowe); w spotkaniu trzy ankiety: „Wynik ćwiczenia 1” (trzy liczby na parę, anonimowa), „Czy AI dobrze policzyło?” (tak, nie), „po” (rdzeń, pytania modułowe, pole „zadanie kotwica”); pokoje dla par w Teams; [teksty do czatu](materialy/teksty-do-czatu.md) w kolejności.
- W zaproszeniu: prośba, żeby każdy miał pod ręką jedną pozycję z własnego backlogu w jednym zdaniu, bez nazw klientów, z dopiskiem „jeśli zasady danych firmy na to pozwolą; jeśli nie, dostaniesz historyjkę zapasową”. Przed szkoleniem ustal z organizatorem, który wariant bloku 4 wklejasz.
- Zasada danych na dziś, dopóki firma nie zatwierdzi zasad zielone, żółte, czerwone: bez nazw klientów, danych osobowych i umów; w razie wątpliwości historyjka zapasowa.
- Po szkoleniu: wiadomość z [materiałem po szkoleniu](materialy/po-szkoleniu.pdf), [ściągą](materialy/sciaga-12.md) i wynikiem grupy z ćwiczenia 1.

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Uczestnicy chcą wkleić prawdziwe historyjki z danymi klientów | Ćwiczymy na historyjce syntetycznej; prawdziwą pozycję backlogu tylko po usunięciu nazw klientów i danych, według zasad firmy |
| Chatbot niedostępny | Pary pracują na odpowiedzi typowej z klucza (wklejonej do czatu) i porównują ją z własną wersją; w ćwiczeniu 2 synteza ręczna przez 10 minut i porównanie z kluczem |
| Nieparzysta liczba par | Pokój na trzy osoby: para pisze, trzecia osoba zadaje pytania (dalej na ślepo); w ostateczności para wymienia się z prowadzącym |
| Część osób bez dostępu do Copilot Chat | W ćwiczeniu 1 ich para pisze obie wersje bez AI i nie liczy się do tezy; w ćwiczeniach 2 i 3 pracują w parze z osobą, która ma dostęp |
| Cisza na czacie przy pytaniach do sali | Prowadzący czyta przykładową odpowiedź z notatek slajdu i pyta jedną osobę z imienia, która wcześniej zgłosiła się w ćwiczeniu |
| Copilot Chat nie dopisuje niczego bez podstawy | To też wynik: granica się przesuwa. Omów, co zrobiła zasada „nie zgaduj”, i sprawdź, czy kryteria są testowalne |
| Pytanie o AI wbudowane w narzędzie do backlogu (np. Jira, Azure DevOps) | Nie oceniamy narzędzia, którego nie sprawdziliśmy; szablon prośby i checklista działają w każdym. Pytanie do listy pytań otwartych |
| Start opóźniony o 10 minut | Pokaz bez nagrania (sam slajd z odsłoną), slajd z badaniem pominięty, ćwiczenie 3 skrócone do 10 minut |
| Spór „Scrum czy nie Scrum” | Szkolenie nie uczy metodyki; historyjka i kryteria akceptacji to forma, którą zespół zna, niezależnie od ramy |

## Pytania otwarte

- [ ] Które narzędzie do backlogu jest w firmie i czy ma wbudowane AI (licencja, zasady danych)?
- [ ] Nagranie pokazu według [scenariusza](materialy/nagranie-12.md) (właściciel: Adrian)
- [ ] Test ćwiczeń 1 i 2 w Copilot Chat (czy dopisuje kryteria, czy dobrze liczy notatki); wynik do kluczy
- [ ] Linki do ankiet „przed”, „po” i po 30 dniach
- [ ] Czy uczestnicy mogą na szkoleniu użyć pozycji z własnego backlogu (zasady danych firmy); do decyzji ćwiczenie 3 domyślnie na historyjce zapasowej, własna pozycja tylko, gdy organizator potwierdzi
- [ ] Pilotaż w grupie 4–6 PO

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (szkic) | | | Moduł powstał po decyzji, że szkolenia liderskie są osobne dla Chapter Leaderów i Product Ownerów | Pilotaż w grupie 4–6 PO |
| 2026-12-13 | (v1, przed pilotażem) | | | Pełny potok skilli: research i benchmark, konspekt, ćwiczenia (nowe ćwiczenie 3 na własnej historyjce), prezentacja v1, audyt, krytyk uczestnika, krytyk trenera; raporty w [przeglady/](przeglady/) | Pomiar tezy na ślepo (wersje X i Y), szablon prośby w czterech częściach, historyjka zapasowa z syntezy notatek, dwa badania z zastrzeżeniami, polska pozycja dostawcy w wędce |
| 2026-12-13 | (v1 po bramkach) | | | Bramki przeszły: audytor 0 blokujących, krytyk uczestnika 0, krytyk trenera 1 blokująca w rundzie 1 i 0 w rundzie 2; decyzje w [przeglady/2026-12-13-odpowiedz-redakcji.md](przeglady/2026-12-13-odpowiedz-redakcji.md) | Ślepa próba z odsłoną, pokoje w Teams, klucze tylko dla trenera, osobna historyjka pokazu, notatki klientów w czacie; przed pilotażem nagranie i test w Copilot Chat |
| 2026-12-13 | (v2, alternatywa) | | | Wersja alternatywna według kryteriów A: jedna opowieść z metaforą listy zakupów dla współlokatora, trzy animacje Manim (pytania na refinemencie, dwanaście notatek, dwa tory), prezentacja v2 w stylu cyklu, materiał po szkoleniu z bibliografią | Akceptacja trenera; wybór v1 albo v2 przed pilotażem; nagranie pokazu i test w Copilot Chat bez zmian |
| 2026-12-23 | porządek w repo (decyzja właściciela) | | | Starsze wersje prezentacji zajmowały większość miejsca | Zostaje tylko v2; poprzednie są w [historii gita](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/12-product-owner-z-ai/slajdy) |
