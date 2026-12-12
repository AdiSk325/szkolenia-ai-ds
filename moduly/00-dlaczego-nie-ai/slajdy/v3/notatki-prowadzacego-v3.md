# Notatki prowadzącego: Dlaczego nie AI? Szkolenie dla Chapter Leaderów (v3)

Wyciągnięte z notatek prelegenta (`<aside>`) każdego slajdu. Źródło: artefakt Slides w Claude.


## Sekcja: Pokaż, potem powiedz: demo, pytanie i teza w pierwszych 5 minutach.


### 1. Dlaczego nie AI? (`cover`)

Minuta 0. Zanim zaczniesz: link do krótkiej ankiety „przed” w czacie [link], 30 sekund. Bez wstępu o sobie. Przeczytać jedno zdanie celu, pokazać pasek agendy jednym gestem i powiedzieć: „Zaczniemy od zwykłego poniedziałku.” Cel w pełnej wersji: Po tej godzinie Chapter Leader zaczyna każde zadanie od próby z AI, zostaje przy AI, gdy wygrywa, i wie, jak poprowadzić w tym swój zespół.


### 2. Poniedziałek, 9:40. Notatka po spotkaniu. (`poniedzialek`)

Minuta 0–3. Pokazać, nie mówić. Nagranie 90 s (pewniejsze online niż pokaz na żywo): wklejona, zanonimizowana notatka i prośba w Copilot Chat: „Zamień to na tabelę: zadanie, kto, kiedy, a pod spodem pytania otwarte.” Bez komentarza o AI. Copilot Chat bez licencji nie widzi spotkań, więc notatkę wklejamy. [Podmienić prawą stronę na zrzut ekranu z nagrania.]


### 3. Kiedy ostatnio zrobiłeś to ręcznie? (`pytanie`)

Minuta 3–4. Pauza po pierwszym zdaniu. Poprosić o odpowiedź w czacie jednym słowem: „wczoraj”, „dziś rano”. To odwrócony ciężar dowodu: AI jest pierwszym krokiem, a rezygnacja wymaga powodu. Następny slajd mówi, kiedy ten powód jest dobry.


### 4. Spróbuj z AI. Zostań, jeśli wygrywa. (`regula`)

Minuta 4–5: teza pada najpóźniej tutaj. Ta wersja da się obalić i wytrzymuje własne dowody: granica BCG i pomiar METR mieszczą się w niej, bo reguła każe porównywać. Jedno zdanie spinające całą godzinę: zadawaj sobie jedno pytanie, a odpowiedzi, które działają, zamieniaj we własny system. Dalej: dowód, że metoda skaluje się aż do granic wiedzy, potem gdzie działa, a gdzie nie, potem Copilot Chat, na końcu Ty jako lider.


## Sekcja: Dowód i granice: matematyka na jednej osi czasu, gdzie AI pomaga, a gdzie nie.


### 5. Od kartki do fabryki dowodów (`os`)

Minuta 5–10, jeden slajd. Matematyka jest dowodem, nie głównym wątkiem. Status Riemanna powiedzieć wprost: sprawdzony formalnie przez Lean FRO i Mathlib 21.11.2026, ludzkie zrozumienie i recenzja wciąż otwarte, jeden zarzut w dyskusji bez konsensusu; autor pracuje w Anthropic. Przed szkoleniem sprawdzić, co się zmieniło. NIE mówić o „250 000 stron” (autor przyznał, że to żart). Lean nie jest jak code review: sprawdza mechanicznie i kompletnie. Dlatego pytanie, nie obietnica: gdzie mamy mechaniczne sprawdzanie (testy automatyczne), a gdzie tylko dobre chęci (review, akceptacja biznesu)? Erdős: największą wartością było odnalezienie wiedzy, która już gdzieś była; u nas to Confluence, SharePoint i lata wątków w Teams. Źródła: Tao i in., arXiv 2512.07087; źródło dla Erdősa: [link do uzupełnienia; artykułu Scientific American nie odnaleziono]; Lean FRO i Mathlib 21.11.2026. Szczegóły Riemanna: appendix.


### 6. W zasięgu AI lepiej. Tuż za granicą gorzej. (`granica`)

Minuta 10–13. W zasięgu AI: +12,2% zadań, 25,1% szybciej, +32% jakości (wersja opublikowana w 2026; robocza podawała ponad 40%, trzymamy się 32%). Tuż za granicą: o 19 punktów procentowych mniej poprawnych rozwiązań. Granica jest poszarpana: nie widać jej z góry, trzeba ją sprawdzać. Powiedzieć pierwszemu, zanim powie sala: to badanie dotyczy GPT-4 z 2023, nie Copilot Chat. Źródło: Dell’Acqua i in., Organization Science 2026.


### 7. Odczucie to nie pomiar (`pomiar`)

Minuta 13–15. Doświadczeni programiści we własnych repozytoriach (246 zadań): spodziewali się przyspieszenia o 24%, po fakcie czuli 20%, a zmierzono spowolnienie o 19%. Narzędzia z początku 2025, nie Copilot Chat. Przekaz: badania pokazują mechanizmy (granica, weryfikacja, pomiar), nie skuteczność naszego narzędzia. Mój pomiar w Copilot Chat: [zadanie, czas bez AI / z AI, ocena jakości]. Uczciwie: METR sam nazywa ten wynik migawką z początku 2025. Aktualizacja z 24.02.2026 (57 programistów, narzędzia z końca 2025) wskazuje raczej na przyspieszenie, ale przedziały ufności obejmują zero i METR uznaje te dane za niejednoznaczne. Dlatego nie mówimy „AI spowalnia programistów”; przesłaniem jest luka między odczuciem a pomiarem. Źródła: Becker i in., METR, 10.07.2025; aktualizacja METR 24.02.2026.


### 8. Gdzie odpuszczam AI świadomie (`gdzie-nie`)

Minuta 15–18. Granica czyni tezę wiarygodną: „przetwarzanie informacji” obejmuje prawie całą pracę umysłową, więc trzeba też powiedzieć, gdzie AI nie pomaga albo szkodzi. Dane: odesłać do slajdu „zielone, żółte, czerwone” w appendixie, uzgodnionego z działem bezpieczeństwa. Pytanie do sali w czacie: co dopisałbyś do tej listy?


## Sekcja: Copilot Chat: drabina sześciu szczebli na nagraniach.


### 9. Sześć szczebli (`drabina`)

Minuta 18–24. Szczeble: 1 pytanie („podsumuj to”), 2 prompt (cel, kontekst, źródła, oczekiwania), 3 rozmowa (pytania od AI, szkic, krytyka), 4 zapisz (prompt, pamięć, #hashtag), 5 system (procedury w plikach, Notebook), 6 zespół (biblioteka w kanale chaptera). Większość ludzi stoi na pierwszym szczeblu i z tej wysokości ocenia narzędzie. Copilot Chat bez licencji pracuje na sieci i na tym, co wkleimy lub wgramy; nie ma dostępu do maili, spotkań i plików firmowych ani Copilota w Word, Excel i PowerPoint (od 15.04.2026). Ma pamięć, instrukcje własne i Notebooks. Dalej dwa nagrania: szczebel 2 i 4. Szczebel 3 (łańcuch od notatki do decyzji) jest w appendixie, jeśli zostanie czas.


### 10. Ta sama prośba, dwa wyniki (`prompt`)

Minuta 24–30. Nagranie 60 s: oba prompty w Copilot Chat obok siebie i różnica wyników. Cztery elementy: cel, kontekst, źródła, oczekiwania. Dodatkowy trik: „Zanim odpowiesz, zadaj mi 3 pytania” to już szczebel 3. [Wstawić zrzut ekranu wyniku po próbie.]


### 11. #hashtag = Twój własny skill (`hashtag`)

Minuta 30–40. Nagranie: zapisać definicję w pamięci Copilot Chat, otworzyć nową rozmowę i wywołać samym hashtagiem. Przykładowa definicja: „Gdy napiszę #review-testów, sprawdź dołączoną story i przypadki: pokrycie kryteriów akceptacji, brakujące ścieżki negatywne, czytelność kroków. Wynik: tabela uwag i 3 zdania podsumowania. Na końcu checklista.” Uczymy zasady (instrukcja + przykłady + checklista), hashtag to jedna z jej realizacji. Test pamięci na 10 próbach: [__/10 przywołań poprawnych]. Jeśli zawodzi: ta sama definicja w instrukcjach własnych albo w pliku wgrywanym do rozmowy. Kopia definicji zawsze w pliku.


## Sekcja: Ty jako lider: zespół, strach, juniorzy, jawność użycia AI.


### 12. Cztery rozmowy z zespołem (`lider`)

Minuta 40–48. Blok, który wyróżnia to szkolenie: słuchacze prowadzą ludzi. Druga połowa tematu to nie „jak ja używam AI”, tylko „jak prowadzę ludzi, którzy używają AI”. Każda rozmowa ma pytanie na najbliższe spotkanie zespołu. Strach: „Co się zmieni w mojej pracy?” Juniorzy: czego muszą umieć sami, zanim zaczną z AI przyspieszać (Microsoft WTI w appendixie: najlepsi użytkownicy AI najwyżej cenią krytyczne myślenie). Jawność: jak oceniamy pracę zrobioną z AI. Pomiar: to samo, co METR, tylko u nas. Krótka dyskusja w czacie: która rozmowa jest u was najpilniejsza?


### 13. Różnica leży w tym, jak lider ją komunikuje (`firmy`)

Minuta 48–52. Shopify: Tobi Lütke w notatce z 2025 roku uznał odruchowe używanie AI za podstawowe oczekiwanie, także wobec siebie; zanim zespół poprosi o etat, pokazuje, dlaczego nie osiągnie celu z AI; pytania o AI weszły do ocen. Duolingo: Luis von Ahn ogłosił „AI-first” (mniej kontraktorów, etaty tylko tam, gdzie nie da się zautomatyzować), wywołał falę krytyki i przyznał, że nie dał kontekstu; zapewnił, że nie zwalnia pracowników etatowych. Przekaz: nasza teza dotyczy własnej pracy, nie etatów. Pierwsze sprostowanie von Ahna przyszło już w maju 2025 (LinkedIn), przyznanie się w sierpniu (NYT, za Fortune 18.08.2025). Źródła: memo Lütke na X 7.04.2025, Fortune 8.04.2025, wpis von Ahna na LinkedIn 05.2025, Fortune 18.08.2025. Etykieta obu: doniesienie (wpis lub memo autora + media).


## Sekcja: Zamknięcie: Twój styl, toolbox i jedno zdanie.


### 14. Zauważ. Zapisz. Udoskonalaj. (`styl`)

Minuta 52–57. Tu opowiedzieć jeden własny przykład w 60 sekund: problem, pierwsza próba, co nie działało, co poprawiłem, efekt dziś (slajd „Mój przykład” jest w appendixie, gdyby był potrzebny obraz). Nie narzucam swojego stylu; wspólne są trzy ruchy. Miara sukcesu: ankieta przed (początek) i po 30 dniach oraz liczba wpisów we wspólnym kanale. Kaskada do zespołu: jeśli uznasz, że to ma sens.


### 15. finale (`finale`)

Minuta 57–60. Klamra do Riemanna: weryfikacja przyszła przed zrozumieniem, ale wybór problemu, zrozumienie i odpowiedzialność zostają przy człowieku. Jedno zdanie do zapamiętania. Potem pytania z czatu.


## Sekcja: Appendix: pogłębienia, dane i źródła.


### 16. Pogłębienia, dane i źródła (`sep-app`)

Appendix nie jest prezentowany w głównej godzinie.


### 17. riemann (`riemann`)

Mówić o statusie wprost. Fakty: 20.11.2026 Levent Alpöge (pracuje w Anthropic) opublikował bibliotekę Lean z dowodem, zrobionym z Claude. 21.11 Lean FRO i Mathlib potwierdziły poprawność według czterech kryteriów; niezależnie skompilował go m.in. Andrew Sutherland z MIT. Otwarte: czytelne wyjaśnienie, recenzja, nagroda Clay; jeden zarzut (J. L. Nielsen) nie stał się konsensusem. NIE mówić o „250 000 stron” — autor przyznał, że to był żart. Puenta: weryfikacja przyszła przed zrozumieniem. Pytanie do sali: co jest naszym Lean? Testy automatyczne są blisko; review i akceptacja biznesu to sita z dziurami.


### 18. Od notatki do decyzji w pięciu krokach (`lancuch`)

Łańcuch na wklejonej, zanonimizowanej notatce lub transkrypcji. Na każdym kroku człowiek sprawdza. Najlepiej nagrać to wcześniej (60–90 s) i pokazać nagranie, a na żywo zrobić tylko jeden krok. Wpisać zmierzony czas.


### 19. Jak powstał mój pierwszy system (`historia`)

Jedna historia zamiast galerii. Opowiedzieć w 60 sekund: problem, pierwsza nieudana próba, co nie działało, co poprawiłem, efekt dziś. Najlepiej z liczbą (czas przed i po). Jeśli historia z jadłospisem wydaje się zbyt prywatna, zamienić na przykład z pracy, np. system procedur w Data Science. Uzupełnić pola w nawiasach.


### 20. Pytania, które zostawia Riemann (`pytania-otwarte`)

Pytania na spotkanie chaptera po szkoleniu; te same są w toolboxie.


### 21. Co dokładnie pokazały badania (`badania`)

Ściąga do pytań z sali. Wersja robocza BCG podawała ponad 40% jakości; opublikowana podaje 32% i tej się trzymamy.


### 22. frontier (`frontier`)

Najlepsi użytkownicy są najbardziej krytyczni. Uwaga: raport producenta Copilota, ankieta, nie eksperyment.


### 23. mit (`mit`)

Ten slajd zastępuje dawny „95% pilotaży”. Dobra lekcja higieny dowodów dla zespołów BI i DS.


### 24. Co wolno, co sprawdzić, czego nie robimy (`bezpieczenstwo`)

Szablon. Przykłady w nawiasach są tylko propozycją; ostateczne zasady ustala organizacja.


### 25. To samo podejście, różne dziedziny (`galeria`)

Galeria tylko w appendixie; w głównej części jedna historia.


### 26. Ja, para, chapter (`plan30`)

Propozycja do dopasowania z liderami.


### 27. Źródła i ich wiarygodność (`zrodla`)

Hierarchia dowodów na widoku: sceptyk z BI lub DS zobaczy, że wiemy, co jest czym.
