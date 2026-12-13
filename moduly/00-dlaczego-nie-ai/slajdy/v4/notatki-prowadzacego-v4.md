# Notatki prowadzącego: Dlaczego (nie) AI? Otwarcie cyklu dla Chapter Leaderów (v4)

Wyciągnięte z notatek prelegenta (`<aside>`) każdego slajdu. Źródło: pliki w `zrodlo/` (deck.json i slides/*.html).


## Sekcja: Pokaż, potem powiedz: pokaz, pytanie i reguła cyklu w pierwszych 6 minutach.


### 1. Dlaczego (nie) AI? (`cover`)

Minuta 0. Zanim zaczniesz, wklej do czatu link do ankiety „przed” [link] i daj 30 sekund. Bez wstępu o sobie. Przeczytaj zdanie celu, pokaż pasek agendy jednym gestem i powiedz: „Za 25 minut każdy z Was zrobi pierwszą próbę na swoim zadaniu. Zaczniemy od zwykłego poniedziałku.” Nawias w tytule jest celowy: dziś mówimy, kiedy tak i kiedy nie. Przejście: włącz nagranie.


### 2. Poniedziałek, 9:40. Notatka po spotkaniu. (`poniedzialek`)

Minuta 0–3. Pokaż, nie mów. Nagranie 90 s (pewniejsze online niż pokaz na żywo): wklejona notatka ćwiczeniowa (ta sama, którą uczestnicy dostaną w ćwiczeniu) i prośba w Copilot Chat: „Zamień tę notatkę na tabelę: zadanie, kto, kiedy. Jeśli nie wiadomo kto albo kiedy, napisz »brak«. Pod tabelą wypisz pytania otwarte.” Bez komentarza o AI. Zwróć uwagę na „brak” przy decyzji i przy mailu do klienta: dobra prośba każe AI przyznać, czego nie wie, zamiast zgadywać. Notatkę wklejamy, bo Copilot Chat bez licencji nie widzi spotkań w Teams. Jeśli nie ma nagrania albo nie odtwarza się: zrób ten sam pokaz na żywo (jedyny pokaz na żywo w tej godzinie): Copilot Chat w przeglądarce, wklej notatkę z pliku materialy/notatka-cwiczeniowa.md, wklej prośbę z tej notatki, pokaż wynik, 90 sekund. Jeśli model dopisze osobę albo termin, których nie ma w notatce, nie ukrywaj tego: „Właśnie dlatego sprawdzamy” i wróć do tego przy slajdzie z granicą. Jeśli i pokaz zawiedzie, pokaż tabelę na slajdzie i opowiedz wynik w dwóch zdaniach. Przejście: „Zróbcie to w głowie: kiedy ostatnio zrobiliście to ręcznie?”


### 3. Kiedy ostatnio zrobiliście to ręcznie? (`pytanie`)

Minuta 3–4. Pauza po pierwszym zdaniu. Poproś o odpowiedź w czacie jednym słowem: „wczoraj”, „dziś rano”. To odwrócony ciężar dowodu: AI jest pierwszym krokiem, a rezygnacja wymaga powodu. Uwaga: dobry powód istnieje, i o nim jest nawias w tytule. Przejście: „Stąd reguła, która przejdzie z nami przez cały cykl.”


### 4. Spróbuj z AI. Zostań, jeśli wygrywa. (`regula`)

Minuta 4–6. Reguła pada najpóźniej tutaj. To reguła całego cyklu: wraca w każdym module, od AI 101 po projekt końcowy. Da się ją stosować, bo każe porównywać, a nie wierzyć: wynik może wyjść na korzyść AI albo nie. Zapowiedz: „Za 20 minut sprawdzimy ją na Waszych zadaniach.” Przejście: „Najpierw dowód, że to podejście działa aż na granicy wiedzy.”


## Sekcja: Dowód i nawias: matematyka na jednej osi czasu, granica, pomiar, gdzie odpuszczam świadomie.


### 5. Od kartki do fabryki dowodów (`os`)

Minuta 6–10, jeden slajd. Matematyka jest dowodem, nie głównym wątkiem. ETP: 22 mln implikacji, ludzie, programy i Lean, każdy wynik sprawdzony (badanie, Tao i in.). Erdős: od października 2025 około 100 problemów przeszło do rozwiązanych z pomocą AI, ale głównie dlatego, że AI odnalazło rozwiązania, które już gdzieś były (Scientific American; jedno źródło). U nas to samo: wiedza leży w Confluence, SharePoint i latach wątków w Teams. Riemann: sprawdzony formalnie przez Lean FRO i Mathlib 21.11.2026, zrozumienie i recenzja wciąż otwarte, autor pracuje w Anthropic; tydzień przed szkoleniem sprawdź, co się zmieniło. NIE mów o „250 000 stron” (autor przyznał, że to żart). Lean (weryfikacja formalna) sprawdza mechanicznie i kompletnie, w przeciwieństwie do przeglądu kodu. Pytanie do sali (czat, 30 sekund, jedno słowo): gdzie mamy mechaniczne sprawdzanie (testy automatyczne), a gdzie tylko dobre chęci (przegląd, akceptacja biznesu)? To pytanie wraca w całym cyklu. Szczegóły Riemanna: appendix. Przejście: „Skoro działa na granicy wiedzy, to dlaczego nawias w tytule?” Jeśli start opóźnił się o 10 minut: ten slajd skróć do jednego zdania („AI pomaga nawet na granicy wiedzy, ale tylko tam, gdzie wynik da się sprawdzić”) i przejdź dalej.


### 6. W zasięgu AI lepiej. Tuż za granicą gorzej. (`granica`)

Minuta 10–13. Pierwszy powód nawiasu. W zasięgu AI: +12,2% zadań, 25,1% szybciej, +32% jakości (wersja opublikowana w 2026; robocza podawała ponad 40%, trzymamy się 32%). Tuż za granicą: o 19 punktów procentowych mniej poprawnych rozwiązań, choć odpowiedzi brzmiały przekonująco. Granica jest poszarpana: nie widać jej z góry, trzeba ją sprawdzać. Powiedz pierwszy, zanim powie sala: to badanie dotyczy GPT-4 z 2023, nie Copilot Chat. Źródło: Dell’Acqua i in., Organization Science 2026. Przejście: „Drugi powód: nie wierzcie własnemu odczuciu.”


### 7. Odczucie to nie pomiar (`pomiar`)

Minuta 13–15. Drugi powód nawiasu. Doświadczeni programiści we własnych repozytoriach (246 zadań): spodziewali się przyspieszenia o 24%, po fakcie czuli 20%, a zmierzono spowolnienie o 19%. Narzędzia z początku 2025, nie Copilot Chat. Uczciwie: METR sam nazywa ten wynik migawką; aktualizacja z 24.02.2026 (narzędzia z końca 2025) wskazuje raczej na przyspieszenie, ale jest niejednoznaczna. Dlatego nie mówimy „AI spowalnia programistów”; przesłaniem jest luka między odczuciem a pomiarem. To najsilniejszy kontrargument: „żadne z tych badań nie dotyczy Copilot Chat”. Mówimy go sami i odpowiadamy: dlatego mierzymy własne zadanie. Jeśli masz własny pomiar, podaj go tu w jednym zdaniu. Źródła: Becker i in., METR, 10.07.2025; aktualizacja METR 24.02.2026. Przejście: „Trzeci powód: są miejsca, gdzie odpuszczam świadomie.” Jeśli nie masz własnego pomiaru, pomiń to zdanie; nie wymyślaj liczby.


### 8. Gdzie odpuszczam AI świadomie (`gdzie-nie`)

Minuta 15–18. Trzeci powód nawiasu i granica reguły. „Praca z informacją” obejmuje prawie całą pracę umysłową, więc trzeba powiedzieć, gdzie AI nie pomaga albo szkodzi. Dane czerwone: zasada danych na dziś jest na slajdzie; pełne zasady zielone, żółte, czerwone ustala dział bezpieczeństwa i omawia moduł 01 (slajd w appendixie pokazuj dopiero po zatwierdzeniu zasad). Pytanie do sali (sprawdza cel 2): „Wpiszcie w czacie jedną sytuację, w której świadomie nie użyjecie AI, i dlaczego.” Przeczytaj 2–3 odpowiedzi. Przejście: „Teraz narzędzie, które macie: co ono naprawdę potrafi.”


## Sekcja: Twój Copilot Chat i pierwsza próba na zadaniu kotwicy.


### 9. Co ma Twój Copilot Chat, a czego nie (`copilot`)

Minuta 18–20. Od 15.04.2026 Copilot Chat bez licencji Microsoft 365 Copilot nie działa w Word, Excel, PowerPoint i OneNote. Działa w przeglądarce (copilot.cloud.microsoft), w aplikacji Microsoft 365 Copilot, w Edge oraz w Outlooku i Teams, gdzie pracuje na treści, którą masz otwartą; w Outlooku Microsoft zostawił też funkcje skrzynki i kalendarza. Nie korzysta sam z danych firmy (plików w SharePoint, spotkań): trzeba je wkleić albo wgrać, i tu wracają zasady zielone, żółte, czerwone. Pytanie kontrolne do sali (cel 3): „Gdzie zrobicie notatkę z Worda: w Wordzie czy w Copilot Chat?” Odpowiedź: w Copilot Chat, wklejając tekst. Dzień przed szkoleniem sprawdź w swoim koncie, czy to aktualne; ustawienia administratora mogą się różnić. Źródła: Microsoft Learn, Copilot Chat overview (10.12.2026); komunikat MC1253858. Przejście: „Jedna rzecz robi największą różnicę: jak prosisz.”


### 10. Ta sama prośba, dwa wyniki (`prompt`)

Minuta 20–24. Nagranie 60 s: oba prompty w Copilot Chat obok siebie i różnica wyników: krótka prośba daje ogólną agendę, która pasuje do każdego zespołu; prośba z czterema elementami daje agendę z opóźnionym projektem i konkretnymi pytaniami. Cztery elementy: cel, kontekst, materiał, wynik. Tych samych czterech użyjecie za chwilę w ćwiczeniu. Przykład celowo nie dotyczy ludzi: przygotowanie rozmowy 1:1 z notatkami o pracowniku to dane czerwone. Nie rozwijaj technik: prośby i stałe instrukcje to moduły 02 i 03. Jeśli nie ma nagrania: pokaż slajd, przeczytaj obie prośby i opowiedz różnicę wyników w dwóch zdaniach (bez drugiego pokazu na żywo). Przejście: „Teraz Wasza kolej.”


### 11. Pierwsza próba na Twoim zadaniu (`proba`)

Minuta 24–40 (16 min): 1 min wprowadzenie, 9 min wybór zadania i próba (zadanie zapowiedziane w zaproszeniu), 2 min głos w anonimowej ankiecie Teams (przygotowanej przed szkoleniem: pytanie zamknięte wygrywa, remis, przegrywa i pole „jeden powód”), 4 min omówienie. W 5. minucie powiedz: „Kto nie ma jeszcze wyniku, niech weźmie notatkę ćwiczeniową.” Wklej do czatu instrukcję z pliku ćwiczenia i link do notatki ćwiczeniowej. Powiedz: „Teza: przy większości powtarzalnych zadań lidera AI daje co najmniej remis już przy pierwszej próbie. Może przegrać; jeśli przegra, powiem to na głos.” To zadanie będzie Waszym zadaniem kotwicą przez cały cykl. Zasada danych na dziś: bez nazwisk, danych klientów, ocen pracowników i umów; w razie wątpliwości notatka ćwiczeniowa (pełne zasady: moduł 01). Ocena to pierwsze wrażenie: czy wynik jest lepszy, równy czy gorszy niż to, co zwykle przygotowujesz; nie „idealny”. Pomiar czasem przychodzi potem, w krokach przed modułem 01. Głosowanie jest anonimowe, żeby nikt nie oceniał pod okiem przełożonego. W trakcie zawężaj ogólne zadania („jaki mail, do kogo, jak często?”), o anonimizacji przypominaj bez wskazywania osób. Omówienie: pokaż wynik ankiety, powiedz, czy teza przetrwała, przeczytaj 3 powody „przegrywa” i przypisz je: prośba (moduły 02–03), dane (moduł 01), zadanie z listy „odpuszczam świadomie”. Plan B w pliku ćwiczenia. Przejście: „Zobaczcie, gdzie to zadanie zaprowadzi Was i Wasz zespół w cyklu.”


## Sekcja: Twój zespół w cyklu: drabina modułów, ścieżki i trzy rozmowy na start.


### 12. Drabina, po której pójdzie Twój zespół (`cykl`)

Minuta 40–46 (6 min). Kadr pokazuje cykl jako drabinę: każdy moduł dokłada szczebel do tego samego zadania kotwicy. 01 AI 101: jak działa i gdzie się myli, zielone, żółte, czerwone. 02 i 03: chatboty, prośby i stałe instrukcje. 04: pierwszy własny skill bez kodu (skill to zapisana procedura, którą AI wykonuje na żądanie). Moduł 05 stoi na szczycie, bo lider przechodzi go po rdzeniu 01–04; moduły 06–10 dotyczą ścieżek C i D, nie lidera. Dalej ścieżki: C Twórca (06 kodowanie z AI, 07 agenci i skille, 10 projekt końcowy), D Dane (06, 08 VS Code, 09 Databricks, 10). Lider idzie ścieżką B: to szkolenie, rdzeń 01–04 i 05 o prowadzeniu zespołu; lider z zespołu technicznego może dołożyć C. Kadencja: co 2 tygodnie, przerwa to czas na pracę z zadaniem kotwicą. Ankieta Teams (2 min, cel 4): „Ile osób z Twojego zespołu pójdzie dalej ścieżką C albo D? 0, 1–2, 3+, nie wiem”. Omówienie (1 min): pokaż wynik; „nie wiem” to normalne, opisy ścieżek są w pakiecie startowym. Przejście: „Wasz zespół pójdzie po tej drabinie szybciej, jeśli zacznie od rozmowy z Wami.”


### 13. Jedno pytanie do zespołu na każdą obawę (`lider`)

Minuta 46–54 (8 min). Słuchacze prowadzą ludzi, więc druga połowa tematu brzmi: jak prowadzę ludzi, którzy używają AI. Tu tylko otwieramy; kontrakt zespołu, ocena pracy z AI, miary adopcji oraz przykłady Shopify i Duolingo są w module 05 (Shopify i Duolingo także w appendixie). Przebieg: 3 min mówisz (po minucie na kafel), 3 min dyskusja w czacie, 2 min omówienie. Strach: pytaj o zadania, nie o etaty; pokaż własne użycie, np. swoją próbę z ćwiczenia. Jawność: „zrobiłem to z AI” ma brzmieć normalnie, a za wynik odpowiada autor, tak jak bez AI. Juniorzy: czego muszą nauczyć się sami, zanim zaczną przyspieszać z AI (raport Microsoft WTI w appendixie). Dyskusja w czacie: „Która rozmowa jest u Was najpilniejsza: strach, jawność czy juniorzy? Dopisz jedno zdanie dlaczego.” Omówienie: policz, które słowo pada najczęściej, przeczytaj 2 uzasadnienia bez nazwisk i powiedz, że to pytanie jest krokiem 2 na następnym slajdzie. Jeśli czat milczy: ankieta Teams z trzema opcjami. Na koniec poproś: „Napiszcie w czacie, które pytanie zadacie w tym tygodniu.” Przejście: „Zamknijmy to trzema krokami na ten tydzień.”


## Sekcja: Zamknięcie: trzy kroki przed modułem 01 i klamra.


### 14. Trzy kroki przed modułem 01 (`piatek`)

Minuta 54–57. Jedno wezwanie do działania, trzy kroki. Krok 1 to pomiar: zadanie kotwica raz bez AI (czas bazowy) i dwa razy z AI, łącznie ze sprawdzeniem wyniku, w ciągu 2 tygodni (zadanie co tydzień daje 2–3 okazje); wpis w arkuszu cyklu. W module 01 dopiszecie do niego 3 kryteria jakości. Krok 2 to pierwsza rozmowa z zespołem: jedno pytanie z poprzedniego slajdu. Krok 3 to zapisy na 01 i decyzja o ścieżkach. Wklej link do pakietu startowego; jeśli linków jeszcze nie ma, powiedz, że pakiet przyjdzie mailem w ciągu 24 godzin, i wyślij go (ściąga, opisy ścieżek A–D, arkusz cyklu, zapisy na 01). Minuta 57–58: wklej link do ankiety „po” i daj na nią czas teraz, nie po zakończeniu. Miara sukcesu po 30 dniach: ilu liderów zmierzyło zadanie, porozmawiało z zespołem i zapisało zespół na 01. Jeśli prowadzisz z zapasem czasu, opowiedz własny przykład w 60 sekund według schematu: problem, pierwsza próba, co nie działało, co poprawiłem, efekt; jeśli nie masz własnego przykładu, pomiń. Przejście: klamra.


### 15. finale (`finale`)

Minuta 58–60. Klamra do Riemanna z początku: weryfikacja przyszła przed zrozumieniem, ale wybór problemu, zrozumienie i odpowiedzialność zostają przy człowieku. To samo dotyczy Waszych zespołów. Powiedz ostatnie zdanie i zostaw je na ekranie. Kończysz punktualnie. Pytania z czatu, na które nie starczyło czasu, zbierz i odpowiedz na nie w wiadomości do uczestników w ciągu 2 dni; pytania o licencje i zasady firmy dopisz do listy pytań otwartych, nie obiecuj odpowiedzi.


## Sekcja: Appendix: pogłębienia, dane i źródła.


### 16. Pogłębienia, dane i źródła (`sep-app`)

Appendix nie jest prezentowany w głównej godzinie.


### 17. riemann (`riemann`)

Mówić o statusie wprost. Fakty: 20.11.2026 Levent Alpöge (pracuje w Anthropic) opublikował bibliotekę Lean z dowodem, zrobionym z Claude. 21.11 Lean FRO i Mathlib potwierdziły poprawność według czterech kryteriów; niezależnie skompilował go m.in. Andrew Sutherland z MIT. Otwarte: czytelne wyjaśnienie, recenzja, nagroda Clay; jeden zarzut (J. L. Nielsen) nie stał się konsensusem. NIE mówić o „250 000 stron” — autor przyznał, że to był żart. Puenta: weryfikacja przyszła przed zrozumieniem. Pytanie do sali: co jest naszym Lean? Testy automatyczne są blisko; review i akceptacja biznesu to sita z dziurami. Po 25–26.11.2026 powstały krótsze wersje dowodu (ok. 300 tys. i 76 tys. linii), sprawdzone przez Sutherlanda; liczba 17 374 215 dotyczy pierwotnego archiwum.


### 18. #hashtag = Twój własny skill (`hashtag`)

Appendix, gdy padnie pytanie „jak to zapisać na stałe?”. Zasada: instrukcja, przykłady, checklista; hashtag w pamięci Copilot Chat to jedna z realizacji. Przykładowa definicja: „Gdy napiszę #review-testów, sprawdź dołączoną story i przypadki: pokrycie kryteriów akceptacji, brakujące ścieżki negatywne, czytelność kroków. Wynik: tabela uwag i 3 zdania podsumowania. Na końcu checklista.” Pamięć bywa zawodna: wynik testu na 10 próbach [__/10]; jeśli zawodzi, ta sama definicja w instrukcjach własnych albo w pliku wgrywanym do rozmowy. Pełne omówienie w modułach 03 (instrukcje) i 04 (skille).


### 19. Od notatki do decyzji w pięciu krokach (`lancuch`)

Łańcuch na wklejonej, zanonimizowanej notatce lub transkrypcji. Na każdym kroku człowiek sprawdza. Najlepiej nagrać to wcześniej (60–90 s) i pokazać nagranie, a na żywo zrobić tylko jeden krok. Wpisać zmierzony czas.


### 20. Różnica leży w tym, jak lider ją komunikuje (`firmy`)

Appendix; główny wątek w module 05. Shopify: Tobi Lütke w notatce z 2025 roku uznał odruchowe używanie AI za podstawowe oczekiwanie, także wobec siebie; zanim zespół poprosi o etat, pokazuje, dlaczego nie osiągnie celu z AI; pytania o AI weszły do ocen. Duolingo: Luis von Ahn ogłosił „AI-first” (mniej kontraktorów, etaty tylko tam, gdzie nie da się zautomatyzować), wywołał falę krytyki i przyznał, że nie dał kontekstu; zapewnił, że nie zwalnia pracowników etatowych. Przekaz: nasza reguła dotyczy własnej pracy, nie etatów. Źródła: memo Lütke na X 7.04.2025, Fortune 8.04.2025, wpis von Ahna na LinkedIn 05.2025, Fortune 18.08.2025. Oznaczenie obu: doniesienie.


### 21. Jak powstał mój pierwszy system (`historia`)

Jedna historia zamiast galerii. Opowiedzieć w 60 sekund: problem, pierwsza nieudana próba, co nie działało, co poprawiłem, efekt dziś. Najlepiej z liczbą (czas przed i po). Jeśli historia z jadłospisem wydaje się zbyt prywatna, zamienić na przykład z pracy, np. system procedur w Data Science. Uzupełnić pola w nawiasach. Slajd osobisty autora. Prowadzący zastępczy: pomiń albo opowiedz własny przykład według tego samego schematu.


### 22. Pytania, które zostawia Riemann (`pytania-otwarte`)

Pytania na spotkanie chaptera po szkoleniu; te same są w toolboxie.


### 23. Co dokładnie pokazały badania (`badania`)

Ściąga do pytań z sali. Wersja robocza BCG podawała ponad 40% jakości; opublikowana podaje 32% i tej się trzymamy.


### 24. frontier (`frontier`)

Najlepsi użytkownicy są najbardziej krytyczni: 43% celowo robi część zadań bez AI, żeby utrzymać umiejętności (ogół użytkowników: 30%); 53% przed zadaniem decyduje, czy zrobi je AI, czy człowiek (ogół: 33%). Ankieta ok. 20 tys. pracowników wiedzy. Uwaga: raport producenta Copilota, ankieta, nie eksperyment; liczby za Fast Company, 5.05.2026.


### 25. mit (`mit`)

Ten slajd zastępuje dawny „95% pilotaży”. Dobra lekcja higieny dowodów dla zespołów BI i DS.


### 26. Co wolno, co sprawdzić, czego nie robimy (`bezpieczenstwo`)

Szablon. Przykłady w nawiasach są tylko propozycją; ostateczne zasady ustala organizacja.


### 27. To samo podejście, różne dziedziny (`galeria`)

Galeria tylko w appendixie; w głównej części jedna historia. Slajd osobisty autora. Prowadzący zastępczy: pomiń.


### 28. Ja, para, chapter (`plan30`)

Propozycja do dopasowania z liderami.


### 29. Źródła i ich wiarygodność (`zrodla`)

Hierarchia dowodów na widoku: sceptyk z BI lub DS zobaczy, że wiemy, co jest czym.
