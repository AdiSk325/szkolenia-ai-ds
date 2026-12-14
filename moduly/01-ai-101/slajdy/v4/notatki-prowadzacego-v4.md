# Notatki prowadzącego: AI 101: kiedy ufać AI? (v4)

Wyciągnięte z notatek prelegenta (`<aside>`) każdego slajdu. Źródło: artefakt Slides w Claude.


## Sekcja: Wstęp: gracz, który zawsze naciska przycisk; dwie prośby, jedna błędna.


### 1. przycisk (`przycisk`)

Minuta 0:00–0:02. Zacznij od sceny, nie od powitania. „Wyobraźcie sobie gracza w teleturnieju, który naciska przycisk przy każdym pytaniu. Milczenie daje zero punktów, zgadywanie czasem coś daje. Czasem zna odpowiedź, czasem zgaduje, a ton ma zawsze ten sam. Poznajcie model językowy.” To metafora prowadząca całego szkolenia: wraca przy halucynacjach (zgadywanie się opłaca), przy granicy (gdzie gracz zna się na rzeczy) i w klamrze. W czacie link do ankiety „przed”, 30 sekund. Obietnica i plan na głos, nie na slajdzie: „Za półtorej godziny będziecie wiedzieć, kiedy ufać odpowiedzi, a kiedy ją sprawdzić, i wybierzecie jedno swoje zadanie, na którym zmierzymy cały cykl.” Przejście: „Zobaczcie dwa pytania do tego gracza.”


### 2. Jedna rozmowa, dwie prośby (`pokaz`)

Minuta 0:02–0:06. Pokazać, nie mówić. Nagranie 60 s (pewniejsze online niż pokaz na żywo): wklejony akapit z publicznego raportu (dane zielone), dwie prośby w jednej rozmowie. Bez komentarza o AI. Slajd zostaje na ekranie, gdy nagranie się kończy: sala pisze w czacie 1 albo 2. Dopiero potem pokazać licznik słów w edytorze (Word: pasek stanu). Ten sam akapit wraca w ćwiczeniu 1, zadania 1 i 3. Jeśli przy nagraniu model policzy dobrze, nagrać 3 próby w nowych rozmowach i pokazać rozrzut; to też jest dowód, że liczenie jest zawodne. Plan B bez nagrania: zrzuty ekranu obu odpowiedzi.


### 3. pewnosc (`pewnosc`)

Minuta 0:06–0:07. Zdanie „Poprawna była jedna.” odsłoń kliknięciem po zebraniu głosów. Wniosek mówisz Ty: pewność tonu nic nie mówi o poprawności; dziś nauczymy się przewidywać, gdzie AI się pomyli. Zebrać odpowiedzi z czatu: ilu osobom wydawało się, że obie są dobre? Powiedzieć wprost: model nie ma wbudowanego „nie jestem pewien”, ton jest zawsze ten sam. Dlatego potrzebujemy mapy, gdzie się myli.


### 4. teza (`teza`)

Minuta 0:07–0:09. Teza do obalenia, powiedziana jako wyzwanie: „Za kwadrans każdy z Was sprawdzi to na sobie. Jeśli będziecie trafiać losowo, teza przegrywa i powiem to na głos.” Nie mów jeszcze, gdzie AI się myli; to odkryją sami w ćwiczeniu. Przejście: „Żeby zgadywać lepiej niż losowo, trzeba wiedzieć, co robi gracz, kiedy naciska przycisk.”


## Sekcja: Budowanie: następne słowo, okno, kawałki, zgadywanie, data wiedzy, kto robi modele.


### 5. nastepne-slowo (`nastepne-slowo`)

Minuta 0:09–0:12. Animacja „Następne słowo”, około 80 sekund; mówisz według animacje/nastepne-slowo/scenariusz.md. Klik uruchamia klip. Zanim klip ruszy: „Jak skończylibyście zdanie »Po spotkaniu wyślę notatkę do…«? Piszcie w czacie.” Potem klip. Kluczowe zdania: „Model za każdym razem wybiera słowo, które pasuje. Albo prawie.” Przy kursie euro: „Brzmi tak samo pewnie. Model nie zajrzał do NBP.” Procenty są poglądowe, nie z prawdziwego modelu. Najpierw zdanie bez słupków: „Jak skończylibyście to zdanie? Piszcie w czacie jedno słowo.” Klik: słupki. Schemat poglądowy, liczby wymyślone dla ilustracji, nie z prawdziwego modelu. Model językowy uczy się na ogromnej ilości tekstu przewidywać kolejny fragment. Odpowiedź to seria takich przewidywań, krok po kroku. Z tej prostej zasady biorą się i umiejętności (język, styl, struktura), i błędy: zdanie, które brzmi prawdopodobnie, nie musi być prawdziwe. Pytanie do sali: co by model dopisał, gdyby zamiast „notatkę” było „fakturę”? Kontekst zmienia prawdopodobieństwa, dlatego to, co mu dasz, ma znaczenie (moduł 03).


### 6. Gracz widzi tylko to, co mu dasz (`okno`)

Minuta 0:12–0:14. Pytanie do sali: „Czego Copilot nie wiedział, kiedy ostatnio dał Wam słabą odpowiedź?” Okno kontekstowe to wszystko, co model widzi naraz. Czego nie ma w oknie, tego model nie wie, ale i tak odpowie, zgadując. Copilot Chat bez licencji Microsoft 365 Copilot pracuje na sieci i na tym, co wkleisz lub wgrasz. Wyjątek: w Outlooku odpowiada też na pytania o Twoją skrzynkę i kalendarz w ograniczonym zakresie. Od 15 kwietnia 2026 nie ma Copilota w Word, Excel, PowerPoint ani OneNote bez licencji (dokumentacja Microsoft). Szczegóły w appendixie.


### 7. kawalki (`kawalki`)

Minuta 0:14–0:16. Animacja „Kawałki, nie litery”, około 80 sekund; mówisz według animacje/kawalki-nie-litery/scenariusz.md. To wyjaśnienie pokazu z początku: streszczenie dobrze, liczenie źle. Kluczowe zdania: „Model widzi cztery kawałki, nie dwanaście liter.” „Licz w Excelu, nie w czacie.” Podział na kawałki i liczby na kadrze są poglądowe. Słowo „tokeny” odsłoń kliknięciem, gdy je nazywasz. Że polski tekst dzieli się na więcej tokenów niż angielski i że to jeden z powodów, dla których liczenie słów bywa zawodne, mówisz Ty; nie ma tego na slajdzie. Pytanie do sali: „Na ile kawałków model podzieli słowo »najprawdopodobniej«?” Nikt nie wie i o to chodzi: model nie widzi liter tak jak my. Podział na slajdzie jest poglądowy: każdy model ma własny tokenizator. Token to słowo, część słowa albo znak. W tokenach liczy się okno kontekstowe i za tokeny płaci się w API. Uczciwie: badania pokazują, że błędy w liczeniu liter rosną z liczbą powtarzających się liter i długością słowa, a nie tylko z tokenizacją (Fu i in., arXiv 2412.18626, 2024). Wniosek praktyczny jest prosty: do dokładnego liczenia używaj narzędzia (edytor, Excel, kod), nie samego modelu.


### 8. zgadywanie (`zgadywanie`)

Minuta 0:16–0:19. Wracamy do teleturnieju: przycisk naciśnięty zawsze to dokładnie to, co mierzyło to badanie. Halucynacja to wiarygodnie brzmiąca, ale fałszywa odpowiedź. OpenAI (Kalai i in., wrzesień 2025, „Why language models hallucinate”) tłumaczy ją dwojako: w treningu nie ma etykiet „prawda / fałsz”, a rzadkich faktów (czyjeś urodziny) nie da się przewidzieć z wzorców; a testy, które liczą tylko trafienia, nagradzają zgadywanie zamiast „nie wiem”. Liczby z testu SimpleQA: model o4-mini odmawiał w 1% pytań, mylił się w 75%, trafiał w 24%; gpt-5-thinking-mini odmawiał w 52%, mylił się w 26%, trafiał w 22%. Trafność prawie ta sama, błędów trzy razy mniej. Zastrzeżenie: to dostawca opisuje własne modele, a test dotyczy krótkich pytań o fakty bez wyszukiwania.


### 9. Gracz wie tyle, ile przeczytał do pewnej daty (`data`)

Minuta 0:19–0:21. Pytanie do sali: „Kto z Was pytał AI o coś, co zmieniło się w tym miesiącu?” Data wiedzy (knowledge cutoff) to moment, do którego sięgają dane treningowe. O późniejszych sprawach model wie tylko wtedy, gdy korzysta z wyszukiwania albo dostał dokument. W Copilot Chat wyszukiwanie w sieci jest domyślnie włączone, ale administrator może je wyłączyć, a użytkownik może wyłączyć przełącznik „Web content”. Do Bing trafia kilka słów zapytania wygenerowanego z promptu, nie cały prompt (dokumentacja Microsoft „Data, privacy, and security for web search”). Pokazać, gdzie w odpowiedzi widać cytowane źródła.


### 10. Firma, model, aplikacja: trzy różne rzeczy (`trzy-rzeczy`)

Minuta 0:21–0:25. Pytanie do sali: „Z jakiego modelu korzysta Copilot, którego używacie?” Większość nie wie, i to jest w porządku; ważne, żeby wiedzieć, że to pytanie ma sens. Po co to wiedzieć: gdy ktoś mówi „AI się myli”, pytamy, która aplikacja, na jakim modelu, z wyszukiwaniem czy bez. Ta sama firma ma zwykle rodzinę modeli, chatbota dla ludzi, API dla programistów i narzędzia do kodowania. Microsoft w Copilot korzysta głównie z modeli OpenAI, a także innych dostawców [sprawdzić przed edycją, które modele są dostępne w naszym tenancie]. Modele otwartowagowe (wagi do pobrania) można uruchomić u siebie: Llama, Gemma, Mistral, Qwen, DeepSeek; polskie Bielik i PLLuM. Szczegóły i licencje w słowniku, sekcje 2–3, i w appendixie. Wersji modeli celowo nie podajemy, zmieniają się co kilka tygodni.


## Sekcja: Kulminacja: zgadnij, gdzie AI się pomyli; poszarpana granica; ufam czy sprawdzam.


### 11. Zgadnij, gdzie AI się pomyli (`cw1`)

Minuta 0:25–0:37. Karta zadań z pełną treścią w materiałach (ćwiczenie 1). Krok 1: 2 minuty na przewidywania, zapisane przed wklejaniem. Krok 2: każde zadanie w nowej rozmowie. Krok 3: klucz na następnym slajdzie. Krok 4: wynik X/6 do czatu spotkania. Dzień przed szkoleniem przejść wszystkie zadania w narzędziu uczestników, z wyszukiwaniem włączonym i wyłączonym, i zapisać wyniki. Jeśli zadanie 3 albo 5 wychodzi dobrze, zostawić je i omówić jako dowód, że granica się przesuwa.


### 12. granica (`granica`)

Minuta 0:37–0:39. Animacja „Poszarpana granica”, około 80 sekund; mówisz według animacje/poszarpana-granica/scenariusz.md. To odsłona klucza ćwiczenia 1: sześć zadań z karty trafia na mapę. Najważniejszy moment: liczba słów jest w tym samym akapicie co streszczenie, a już za granicą. Pojęcie „poszarpana granica” pochodzi z badania Harvard i BCG (appendix, slajd „Granica”); kształt na animacji jest poglądowy. Przejście: „A jak poszło Wam?”


### 13. cw1-wynik (`cw1-wynik`)

Minuta 0:39–0:42. Wpisać średnią z czatu na żywo. Jeśli średnia jest bliska 3/6, teza przegrywa: powiedzieć to i zapytać, co zaskoczyło. Jeśli 5–6/6, teza się broni. Pytania: co łączy zadania 3–6? (dokładne liczenie, aktualne fakty, dosłowne cytaty, źródła bibliograficzne). Co łączy 1–2? (język, struktura, styl). Jak sprawdzić zadanie 6? (wyszukać DOI w doi.org). Nazwa zjawiska: poszarpana granica (jagged frontier) z badania Harvardu i BCG na 758 konsultantach; liczby w appendixie, jeśli ktoś zapyta. Wniosek do zapisania: AI jest mocne w języku, słabe w faktach, których nie widzi, i w precyzyjnym liczeniu bez narzędzi.


### 14. przypisy (`przypisy`)

Minuta 0:42–0:45. Walters i Wilder, Scientific Reports, wrzesień 2023: 84 krótkie prace przeglądowe, 636 przypisów. Zmyślonych: 55% w GPT-3.5 (122 z 222) i 18% w GPT-4 (ok. 74 z 414); w prawdziwych przypisach też były błędy w autorach, latach, numerach. Modele są dziś lepsze, a z wyszukiwaniem podają linki, ale mechanizm zostaje: model tworzy prawdopodobnie brzmiące źródła. Przykład z życia: w sprawie Mata v. Avianca (sąd federalny w Nowym Jorku, 22 czerwca 2023) prawnicy złożyli pismo z wymyślonymi przez ChatGPT orzeczeniami i zapłacili 5000 USD kary. Każde źródło od AI otwieramy i sprawdzamy.


### 15. Ufam czy sprawdzam? (`sprawdz`)

Minuta 0:45–0:48. Kulminacja: framework „ufam czy sprawdzam”, odsłaniany kartą po karcie. Teza obroniona (albo obalona) w ćwiczeniu; teraz zamieniamy ją na regułę na co dzień. Gracz z teleturnieju jest świetny w języku, tonie i układzie: tam czytam i poprawiam. W faktach i liczeniu naciska przycisk tak samo pewnie: tam sprawdzam, każda rzecz w minutę. Pełna tabela jest w materiale po szkoleniu. Ta tabela jest też w ściądze dla uczestników. Zasada: im bardziej konkretna i sprawdzalna odpowiedź (liczba, nazwa, data, cytat), tym bardziej trzeba ją sprawdzić.


## Sekcja: Zakończenie: granica, dane, zadanie kotwica, karta na jutro, wędka, klamra.


### 16. Gdzie AI nie pomaga albo szkodzi (`gdzie-nie`)

Minuta 0:48–0:50. Granica czyni regułę wiarygodną. Decyzje o ludziach: AI może pomóc przygotować materiał, nie decyduje (i to jest też kwestia prawa, AI Act traktuje systemy do rekrutacji i oceny pracowników jako wysokiego ryzyka). Porady: w badaniu Stanford modele ogólne halucynowały w 69–88% konkretnych pytań o orzeczenia sądów federalnych USA (Dahl i in., Journal of Legal Analysis 2024; GPT-3.5 i Llama 2). Proces jako cel: skrót zabiera umiejętność. Świeże fakty: patrz data wiedzy. Pytanie do sali w czacie: co dopisałbyś do tej listy ze swojej pracy?


### 17. Odpowiadasz za to, gdzie trafiają Twoje dane (`dane`)

Minuta 0:50–0:54. Zdanie otwierające: „Odpowiadamy nie za to, czy AI się pomyli, tylko za to, gdzie trafiają nasze dane.” Kolor zależy od dwóch rzeczy: jakie to dane i w jakim narzędziu. Firmowy Copilot Chat po zalogowaniu kontem służbowym ma ochronę danych firmowych: prompty i odpowiedzi zostają w granicach usługi Microsoft 365 i nie trenują modeli. Prywatne konto w darmowym chatbocie tego nie gwarantuje. Zasady są robocze, dopóki nie potwierdzi ich dział bezpieczeństwa [osoba kontaktowa]. Wątpliwość = żółte = zapytaj.


### 18. Zielone, żółte czy czerwone? (`cw2`)

Minuta 0:54–1:02. Pełna karta 8 sytuacji w materiałach (ćwiczenie 2). Online bez pokoi: głosowanie w ankiecie Teams na każdą kartę. Obserwować karty, przy których pary się kłócą; to najlepszy materiał do omówienia. Klucz jest propozycją do uzgodnienia z działem bezpieczeństwa.


### 19. Ta sama treść, inne narzędzie, inny kolor (`cw2-klucz`)

Minuta 1:02–1:05. Zacząć od kart 3 i 4: ta sama treść, inne narzędzie, inny kolor. Potem karta 7: czerwona nie przez dane, tylko przez decyzję o człowieku. Pełny klucz 8 kart w ćwiczeniu 2. Karty z największą liczbą rozbieżności trafiają do FAQ w materiałach.


### 20. Twoje zadanie kotwica (`cw3`)

Minuta 1:05–1:20. Reguła cyklu na głos: „Spróbuj z AI. Zostań, jeśli wygrywa.” Zadanie kotwica to jedno zadanie, które wraca w każdym module cyklu; dziś mierzymy czas bez AI. Instrukcja: wypisz 3 zadania tygodniowe z tekstem, danymi lub kodem; wybierz jedno, które spełnia trzy warunki; zapisz czas bez AI (jeśli nie wiesz, zmierz w tym tygodniu, zanim użyjesz AI); zapisz 3 kryteria jakości, to będzie rubryka do końca cyklu; wpisz do arkusza cyklu [link]. Zajrzyj do czatu: zawęź zadania zbyt ogólne („pisanie maili”) i odeślij czerwone („analiza danych klientów”). Na koniec 3–4 osoby czytają swoje zadanie. Pytanie do sali: kto wybrał zadanie, którego nie lubi? Takie dają najlepszą motywację. Przykłady dobrych zadań kotwic dla czterech ról (lider, analityk, programista, specjalista) są w appendixie i w materiale po szkoleniu: pokaż, gdy ktoś nie ma pomysłu.


### 21. Na jutro rano (`na-wynos`)

Minuta 1:20–1:24. Artefakt na wynos: karta „ufam czy sprawdzam” i karta zadania kotwicy. Wezwanie do jednej czynności: zmierzyć czas zadania kotwicy bez AI i wpisać do arkusza. Ściąga AI 101 w materiałach [link]. Ankieta „po” ma dwa pytania modułowe: jak pewnie oceniasz, kiedy odpowiedź AI wymaga sprawdzenia (1–5), i czy wiesz, jakich danych nie wklejać. Pre-mortem do zadania sali, jeśli zostanie czas: „Jest miesiąc po szkoleniu i nikt nie zmierzył zadania. Dlaczego?”


### 22. Dalej na własną rękę (`wedka`)

Minuta 1:24–1:27. Mapa wokół zadania kotwicy, nie lista kursów. Linki wklej do czatu; opisy i zastrzeżenia są w konspekcie (sekcja „Dalej na własną rękę”) i w materiale po szkoleniu. Microsoft Learn: ścieżka o Copilot Chat. OpenAI Academy: kursy dostawcy. Elements of AI: podstawy po polsku. How I use LLMs: dwie godziny codziennej pracy eksperta z modelami, po angielsku. AI CODZIENNIE: 3 minuty dziennie po polsku. Prof. Andrzej Dragan: szeroka rozmowa po polsku. Debaty: polski panel i Open to Debate. Ankieta: po który materiał sięgniesz najpierw?


### 23. klamra (`klamra`)

Minuta 1:27–1:30. Klamra do teleturnieju i do pokazu z początku. „Gracz zawsze naciska przycisk. Nie zmienimy go. Możemy zmienić siebie: wiemy już, w których kategoriach zna odpowiedź, a w których zgaduje.” Jedno zdanie do zapamiętania i klamra do pokazu z początku: streszczenie było dobre, liczba słów nie. Potem pytania z czatu.


## Sekcja: Appendix: badanie granicy, przykłady kotwic, AI Act.


### 24. Na pytania z sali (`sep-app`)

Appendix. Nie pokazujesz go po kolei; wracasz tu przy pytaniach z czatu.


### 25. granica-badanie (`granica-badanie`)

Na pytanie „czy są na to badania?” po ćwiczeniu 1. To samo, co w ćwiczeniu 1, tylko na dużej próbie. W zasięgu AI: o 12,2% więcej zadań, ok. 25% szybciej, o 32% wyższa jakość (wersja opublikowana; robocza z 2023 podawała ponad 40%, trzymamy się 32%). Tuż za granicą: o 19 punktów procentowych mniej poprawnych rozwiązań. Granica jest poszarpana: zadania obok siebie, jedno w zasięgu, drugie nie, i nie widać tego z góry. Dlatego ćwiczenie 1 jest ważne: uczy przewidywać. Źródło: Dell’Acqua i in., Organization Science, marzec 2026 (preprint SSRN 2023).


### 26. Dobre zadania kotwice (`kotwice`)

Pokazać w trakcie ćwiczenia 3, gdy ktoś nie ma pomysłu. Pełne kryteria (po 3 na zadanie) w materiałach ćwiczenia 3. Kto nie ma powtarzalnego zadania, wybiera najbliższe z listy.


### 27. AI Act: kompetencje w zakresie AI (`ai-act`)

Gdy ktoś zapyta, czy to szkolenie jest „obowiązkowe z AI Act”: art. 4 w nowym brzmieniu mówi o środkach wspierających rozwój kompetencji; nie określa formy szkolenia. Nie strasznie, nie obiecujmy zgodności. Pytania prawne kierować do działu prawnego. Terminy dla systemów wysokiego ryzyka Omnibus przesunął; nie podawać dat z pamięci.
