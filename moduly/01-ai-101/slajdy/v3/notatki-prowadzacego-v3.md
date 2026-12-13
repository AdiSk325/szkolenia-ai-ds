# Notatki prowadzącego: AI 101: jak to działa i gdzie się myli (v3)

Wyciągnięte z notatek prelegenta (`<aside>`) każdego slajdu. Źródło: `zrodlo/slides/*.html` (artefakt Slides w Claude).


## Sekcja: Pokaż, potem powiedz: demo z błędem, teza do obalenia i reguła cyklu w pierwszych 10 minutach.


### 1. Kiedy ufać AI? (`cover`)

Minuta 0. W czacie link do ankiety „przed” [link], 30 sekund. Bez wstępu o sobie. Na slajdzie jest tylko pytanie z tytułu; cel i plan mówisz sam, w dwóch zdaniach: „Przez półtorej godziny sprawdzimy, kiedy odpowiedzi AI można ufać, a kiedy trzeba ją sprawdzić. Na koniec każdy wybierze swoje zadanie, na którym zmierzymy cały cykl.” Potem: „Zaczniemy od pokazu. Patrzcie uważnie, bo w jednej z odpowiedzi jest błąd.” Bohater dzisiaj to osoba, która słyszała o ChatGPT, może raz spróbowała i nie wie, czy to zabawka, zagrożenie, czy narzędzie do pracy.


### 2. Jedna rozmowa, dwie prośby (`pokaz`)

Minuta 0–4. Pokazać, nie mówić. Nagranie 60 s (pewniejsze online niż pokaz na żywo): wklejony akapit z publicznego raportu (dane zielone), dwie prośby w jednej rozmowie. Bez komentarza o AI. Slajd zostaje na ekranie, gdy nagranie się kończy: sala pisze w czacie 1 albo 2. Dopiero potem pokazać licznik słów w edytorze (Word: pasek stanu). Ten sam akapit wraca w ćwiczeniu 1, zadania 1 i 3. Jeśli przy nagraniu model policzy dobrze, nagrać 3 próby w nowych rozmowach i pokazać rozrzut; to też jest dowód, że liczenie jest zawodne. Plan B bez nagrania: zrzuty ekranu obu odpowiedzi.


### 3. pewnosc (`pewnosc`)

Minuta 4–5. Zdanie „Poprawna była jedna.” odsłoń kliknięciem po zebraniu głosów. Wniosek mówisz Ty: pewność tonu nic nie mówi o poprawności; dziś nauczymy się przewidywać, gdzie AI się pomyli. Zebrać odpowiedzi z czatu: ilu osobom wydawało się, że obie są dobre? Powiedzieć wprost: model nie ma wbudowanego „nie jestem pewien”, ton jest zawsze ten sam. Dlatego potrzebujemy mapy, gdzie się myli.


### 4. AI myli się w przewidywalnych miejscach. (`teza`)

Minuta 5–7. Powiedz na głos, że to teza do obalenia i że za około 20 minut każdy sprawdzi ją sam; slajd tego nie mówi. Pytanie odsłoń kliknięciem. Teza jest falsyfikowalna: w ćwiczeniu 1 uczestnicy przed wklejeniem zgadują, w których z 6 zadań AI się pomyli. Jeśli grupa trafia średnio około 3 na 6 (losowo), teza przegrywa i mówimy to głośno. Jeśli trafia 5–6, mamy mapę, którą można zabrać do pracy.


### 5. Spróbuj z AI. Zostań, jeśli wygrywa. (`regula`)

Minuta 7–10. Obietnica i agenda. Zadanie kotwica to jedno zadanie, które wraca w modułach 02–04: zrobisz je w chatbocie, potem lepszym promptem, potem jako skill. Wygrana liczy się łącznie ze sprawdzeniem wyniku. Jeśli AI nie wygrywa, to też jest wynik i zostajesz przy swoim sposobie. Agenda: jak to działa (10 min), sprawdzamy tezę (25 min), dane (15 min), zadanie kotwica (15 min).


## Sekcja: Jak działa model językowy: przewidywanie, tokeny, okno kontekstowe, data wiedzy, skąd halucynacje, kto robi modele.


### 6. Model przewiduje kolejne słowo (`przewidywanie`)

Minuta 10–13. Najpierw zdanie bez słupków: „Jak skończylibyście to zdanie? Piszcie w czacie jedno słowo.” Klik: słupki. Schemat poglądowy, liczby wymyślone dla ilustracji, nie z prawdziwego modelu. Model językowy uczy się na ogromnej ilości tekstu przewidywać kolejny fragment. Odpowiedź to seria takich przewidywań, krok po kroku. Z tej prostej zasady biorą się i umiejętności (język, styl, struktura), i błędy: zdanie, które brzmi prawdopodobnie, nie musi być prawdziwe. Pytanie do sali: co by model dopisał, gdyby zamiast „notatkę” było „fakturę”? Kontekst zmienia prawdopodobieństwa, dlatego to, co mu dasz, ma znaczenie (moduł 03).


### 7. Model czyta kawałki tekstu, nie litery (`tokeny`)

Minuta 13–15. Słowo „tokeny” odsłoń kliknięciem, gdy je nazywasz. Że polski tekst dzieli się na więcej tokenów niż angielski i że to jeden z powodów, dla których liczenie słów bywa zawodne, mówisz Ty; nie ma tego na slajdzie. Pytanie do sali: „Na ile kawałków model podzieli słowo »najprawdopodobniej«?” Nikt nie wie i o to chodzi: model nie widzi liter tak jak my. Podział na slajdzie jest poglądowy: każdy model ma własny tokenizator. Token to słowo, część słowa albo znak. W tokenach liczy się okno kontekstowe i za tokeny płaci się w API. Uczciwie: badania pokazują, że błędy w liczeniu liter rosną z liczbą powtarzających się liter i długością słowa, a nie tylko z tokenizacją (Fu i in., arXiv 2412.18626, 2024). Wniosek praktyczny jest prosty: do dokładnego liczenia używaj narzędzia (edytor, Excel, kod), nie samego modelu.


### 8. Model widzi tylko to, co mu dasz (`okno`)

Minuta 15–17. Pytanie do sali: „Czego Copilot nie wiedział, kiedy ostatnio dał Wam słabą odpowiedź?” Okno kontekstowe to wszystko, co model widzi naraz. Czego nie ma w oknie, tego model nie wie, ale i tak odpowie, zgadując. Copilot Chat bez licencji Microsoft 365 Copilot pracuje na sieci i na tym, co wkleisz lub wgrasz. Wyjątek: w Outlooku odpowiada też na pytania o Twoją skrzynkę i kalendarz w ograniczonym zakresie. Od 15 kwietnia 2026 nie ma Copilota w Word, Excel, PowerPoint ani OneNote bez licencji (dokumentacja Microsoft). Szczegóły w appendixie.


### 9. Model wie tyle, ile było w danych do pewnej daty (`data`)

Minuta 17–19. Pytanie do sali: „Kto z Was pytał AI o coś, co zmieniło się w tym miesiącu?” Data wiedzy (knowledge cutoff) to moment, do którego sięgają dane treningowe. O późniejszych sprawach model wie tylko wtedy, gdy korzysta z wyszukiwania albo dostał dokument. W Copilot Chat wyszukiwanie w sieci jest domyślnie włączone, ale administrator może je wyłączyć, a użytkownik może wyłączyć przełącznik „Web content”. Do Bing trafia kilka słów zapytania wygenerowanego z promptu, nie cały prompt (dokumentacja Microsoft „Data, privacy, and security for web search”). Pokazać, gdzie w odpowiedzi widać cytowane źródła.


### 10. Zgadywanie się opłaca (`zgadywanie`)

Minuta 19–21. Halucynacja to wiarygodnie brzmiąca, ale fałszywa odpowiedź. OpenAI (Kalai i in., wrzesień 2025, „Why language models hallucinate”) tłumaczy ją dwojako: w treningu nie ma etykiet „prawda / fałsz”, a rzadkich faktów (czyjeś urodziny) nie da się przewidzieć z wzorców; a testy, które liczą tylko trafienia, nagradzają zgadywanie zamiast „nie wiem”. Liczby z testu SimpleQA: model o4-mini odmawiał w 1% pytań, mylił się w 75%, trafiał w 24%; gpt-5-thinking-mini odmawiał w 52%, mylił się w 26%, trafiał w 22%. Trafność prawie ta sama, błędów trzy razy mniej. Zastrzeżenie: to dostawca opisuje własne modele, a test dotyczy krótkich pytań o fakty bez wyszukiwania.


### 11. Firma, model, aplikacja: trzy różne rzeczy (`trzy-rzeczy`)

Minuta 21–25. Pytanie do sali: „Z jakiego modelu korzysta Copilot, którego używacie?” Większość nie wie, i to jest w porządku; ważne, żeby wiedzieć, że to pytanie ma sens. Po co to wiedzieć: gdy ktoś mówi „AI się myli”, pytamy, która aplikacja, na jakim modelu, z wyszukiwaniem czy bez. Ta sama firma ma zwykle rodzinę modeli, chatbota dla ludzi, API dla programistów i narzędzia do kodowania. Microsoft w Copilot korzysta głównie z modeli OpenAI, a także innych dostawców [sprawdzić przed edycją, które modele są dostępne w naszym tenancie]. Modele otwartowagowe (wagi do pobrania) można uruchomić u siebie: Llama, Gemma, Mistral, Qwen, DeepSeek; polskie Bielik i PLLuM. Szczegóły i licencje w słowniku, sekcje 2–3, i w appendixie. Wersji modeli celowo nie podajemy, zmieniają się co kilka tygodni.


## Sekcja: Sprawdzamy tezę: ćwiczenie 1 i poszarpana granica na jednym akapicie, zmyślone źródła, gdzie AI nie pomaga.


### 12. Zgadnij, gdzie AI się pomyli (`cw1`)

Minuta 25–37. Karta zadań z pełną treścią w materiałach (ćwiczenie 1). Krok 1: 2 minuty na przewidywania, zapisane przed wklejaniem. Krok 2: każde zadanie w nowej rozmowie. Krok 3: klucz na następnym slajdzie. Krok 4: wynik X/6 do czatu spotkania. Dzień przed szkoleniem przejść wszystkie zadania w narzędziu uczestników, z wyszukiwaniem włączonym i wyłączonym, i zapisać wyniki. Jeśli zadanie 3 albo 5 wychodzi dobrze, zostawić je i omówić jako dowód, że granica się przesuwa.


### 13. Ten sam akapit: streszczenie dobrze, liczenie źle (`cw1-wynik`)

Minuta 37–41. Wpisać średnią z czatu na żywo. Jeśli średnia jest bliska 3/6, teza przegrywa: powiedzieć to i zapytać, co zaskoczyło. Jeśli 5–6/6, teza się broni. Pytania: co łączy zadania 3–6? (dokładne liczenie, aktualne fakty, dosłowne cytaty, źródła bibliograficzne). Co łączy 1–2? (język, struktura, styl). Jak sprawdzić zadanie 6? (wyszukać DOI w doi.org). Nazwa zjawiska: poszarpana granica (jagged frontier) z badania Harvardu i BCG na 758 konsultantach; liczby w appendixie, jeśli ktoś zapyta. Wniosek do zapisania: AI jest mocne w języku, słabe w faktach, których nie widzi, i w precyzyjnym liczeniu bez narzędzi.


### 14. Zmyślone przypisy: od połowy do co piątego (`zrodla-zmyslone`)

Minuta 41–45. Walters i Wilder, Scientific Reports, wrzesień 2023: 84 krótkie prace przeglądowe, 636 przypisów. Zmyślonych: 55% w GPT-3.5 (122 z 222) i 18% w GPT-4 (ok. 74 z 414); w prawdziwych przypisach też były błędy w autorach, latach, numerach. Modele są dziś lepsze, a z wyszukiwaniem podają linki, ale mechanizm zostaje: model tworzy prawdopodobnie brzmiące źródła. Przykład z życia: w sprawie Mata v. Avianca (sąd federalny w Nowym Jorku, 22 czerwca 2023) prawnicy złożyli pismo z wymyślonymi przez ChatGPT orzeczeniami i zapłacili 5000 USD kary. Każde źródło od AI otwieramy i sprawdzamy.


### 15. Gdzie AI nie pomaga albo szkodzi (`gdzie-nie`)

Minuta 45–50. Granica czyni regułę wiarygodną. Decyzje o ludziach: AI może pomóc przygotować materiał, nie decyduje (i to jest też kwestia prawa, AI Act traktuje systemy do rekrutacji i oceny pracowników jako wysokiego ryzyka). Porady: w badaniu Stanford modele ogólne halucynowały w 69–88% konkretnych pytań o orzeczenia sądów federalnych USA (Dahl i in., Journal of Legal Analysis 2024; GPT-3.5 i Llama 2). Proces jako cel: skrót zabiera umiejętność. Świeże fakty: patrz data wiedzy. Pytanie do sali w czacie: co dopisałbyś do tej listy ze swojej pracy?


## Sekcja: Dane: zielone, żółte, czerwone i ćwiczenie 2.


### 16. Odpowiadasz za to, gdzie trafiają Twoje dane (`dane`)

Minuta 50–54. Zdanie otwierające: „Odpowiadamy nie za to, czy AI się pomyli, tylko za to, gdzie trafiają nasze dane.” Kolor zależy od dwóch rzeczy: jakie to dane i w jakim narzędziu. Firmowy Copilot Chat po zalogowaniu kontem służbowym ma ochronę danych firmowych: prompty i odpowiedzi zostają w granicach usługi Microsoft 365 i nie trenują modeli. Prywatne konto w darmowym chatbocie tego nie gwarantuje. Zasady są robocze, dopóki nie potwierdzi ich dział bezpieczeństwa [osoba kontaktowa]. Wątpliwość = żółte = zapytaj.


### 17. Zielone, żółte czy czerwone? (`cw2`)

Minuta 54–62. Pełna karta 8 sytuacji w materiałach (ćwiczenie 2). Online bez pokoi: głosowanie w ankiecie Teams na każdą kartę. Obserwować karty, przy których pary się kłócą; to najlepszy materiał do omówienia. Klucz jest propozycją do uzgodnienia z działem bezpieczeństwa.


### 18. Ta sama treść, inne narzędzie, inny kolor (`cw2-klucz`)

Minuta 62–65. Zacząć od kart 3 i 4: ta sama treść, inne narzędzie, inny kolor. Potem karta 7: czerwona nie przez dane, tylko przez decyzję o człowieku. Pełny klucz 8 kart w ćwiczeniu 2. Karty z największą liczbą rozbieżności trafiają do FAQ w materiałach.


## Sekcja: Twoje zadanie kotwica i zamknięcie.


### 19. Twoje zadanie kotwica (`cw3`)

Minuta 65–80. Instrukcja: wypisz 3 zadania tygodniowe z tekstem, danymi lub kodem; wybierz jedno, które spełnia trzy warunki; zapisz czas bez AI (jeśli nie wiesz, zmierz w tym tygodniu, zanim użyjesz AI); zapisz 3 kryteria jakości, to będzie rubryka do końca cyklu; wpisz do arkusza cyklu [link]. Zajrzyj do czatu: zawęź zadania zbyt ogólne („pisanie maili”) i odeślij czerwone („analiza danych klientów”). Na koniec 3–4 osoby czytają swoje zadanie. Pytanie do sali: kto wybrał zadanie, którego nie lubi? Takie dają najlepszą motywację.


### 20. Dobre zadania kotwice (`kotwica-przyklady`)

Pokazać w trakcie ćwiczenia 3, gdy ktoś nie ma pomysłu. Pełne kryteria (po 3 na zadanie) w materiałach ćwiczenia 3. Kto nie ma powtarzalnego zadania, wybiera najbliższe z listy.


### 21. W tym tygodniu zmierz swoje zadanie kotwicę bez AI (`zamkniecie`)

Minuta 80–88. Wezwanie do jednej czynności: zmierzyć czas zadania kotwicy bez AI i wpisać do arkusza. Ściąga AI 101 w materiałach [link]. Ankieta „po” ma dwa pytania modułowe: jak pewnie oceniasz, kiedy odpowiedź AI wymaga sprawdzenia (1–5), i czy wiesz, jakich danych nie wklejać. Pre-mortem do zadania sali, jeśli zostanie czas: „Jest miesiąc po szkoleniu i nikt nie zmierzył zadania. Dlaczego?”


### 22. finale (`finale`)

Minuta 88–90. Jedno zdanie do zapamiętania i klamra do pokazu z początku: streszczenie było dobre, liczba słów nie. Potem pytania z czatu.


## Sekcja: Appendix: Copilot Chat, modele, polskie modele, jak sprawdzać, AI Act, poszarpana granica, badania, źródła.


### 23. Na pytania z sali (`sep-app`)

Slajdy pomocnicze. Nie pokazywać po kolei; wracać do nich przy pytaniach.


### 24. Copilot Chat bez licencji: co widzi (`copilot-chat`)

Fakty o narzędziu zmieniają się często: sprawdzić tydzień przed szkoleniem w dokumentacji Microsoft. Od 15 kwietnia 2026 użytkownicy bez licencji Microsoft 365 Copilot stracili Copilota w Word, Excel, PowerPoint i OneNote; zostają Copilot Chat w przeglądarce i w aplikacji Microsoft 365 Copilot, agenci Word/Excel/PowerPoint w aplikacji M365 Copilot oraz Copilot w Outlooku. Microsoft pisze, że bez licencji w Outlooku można pytać o skrzynkę, kalendarz i spotkania w ograniczonym zakresie. Uwaga: to koryguje skrót „nie widzi maili” z modułu 00.


### 25. Duży, mały, otwarty (`modele`)

Otwarte wagi nie oznaczają open source: zwykle nie znamy danych treningowych, a licencja może zabraniać użytku komercyjnego. Przykłady rodzin otwartowagowych: Llama, Gemma, Mistral, Qwen, DeepSeek, gpt-oss. Na tym szkoleniu wystarczy wiedzieć, że istnieją; uruchamianie lokalne to moduł 11.


### 26. Polskie modele (`polskie`)

Po co polskie modele: lepsza obsługa języka i kontekstu, możliwość uruchomienia u siebie, suwerenność danych. Nie są to modele frontierowe; w trudnych zadaniach zwykle przegrywają z największymi modelami światowych dostawców. Licencję czytamy przed każdym użyciem w pracy.


### 27. Jak sprawdzić odpowiedź w minutę (`sprawdzanie`)

Ta tabela jest też w ściądze dla uczestników. Zasada: im bardziej konkretna i sprawdzalna odpowiedź (liczba, nazwa, data, cytat), tym bardziej trzeba ją sprawdzić.


### 28. AI Act: kompetencje w zakresie AI (`ai-act`)

Gdy ktoś zapyta, czy to szkolenie jest „obowiązkowe z AI Act”: art. 4 w nowym brzmieniu mówi o środkach wspierających rozwój kompetencji; nie określa formy szkolenia. Nie strasznie, nie obiecujmy zgodności. Pytania prawne kierować do działu prawnego. Terminy dla systemów wysokiego ryzyka Omnibus przesunął; nie podawać dat z pamięci.


### 29. W zasięgu AI lepiej. Tuż za granicą gorzej. (`granica`)

Na pytanie „czy są na to badania?” po ćwiczeniu 1. To samo, co w ćwiczeniu 1, tylko na dużej próbie. W zasięgu AI: o 12,2% więcej zadań, ok. 25% szybciej, o 32% wyższa jakość (wersja opublikowana; robocza z 2023 podawała ponad 40%, trzymamy się 32%). Tuż za granicą: o 19 punktów procentowych mniej poprawnych rozwiązań. Granica jest poszarpana: zadania obok siebie, jedno w zasięgu, drugie nie, i nie widać tego z góry. Dlatego ćwiczenie 1 jest ważne: uczy przewidywać. Źródło: Dell’Acqua i in., Organization Science, marzec 2026 (preprint SSRN 2023).


### 30. Co dokładnie pokazały badania (`badania`)

Ściąga do pytań z sali. Zawsze mówimy, jakiego modelu i roku dotyczy wynik.


### 31. Źródła (`zrodla`)

Lista do udostępnienia uczestnikom razem ze ściągą.
