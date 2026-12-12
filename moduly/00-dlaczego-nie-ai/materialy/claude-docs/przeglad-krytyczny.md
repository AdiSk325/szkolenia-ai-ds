> Eksport z dokumentu w Claude: https://claude.ai/artifact/Nzqkfe7WggkCCuwh8kVDY8 (stan na 12.12.2026). Wersja żywa jest pod linkiem; ten plik to kopia do pracy w repo.

# Przegląd krytyczny: szkolenie AI dla Chapter Leaderów

Dec 10, 2026 · @Adrian

## Werdykt sceptyka

To jest dobrze udokumentowany wykład o AI w ogóle, który udaje szkolenie z Copilot Chat. Przez pierwsze 20 minut słuchacz słyszy o matematykach z światowej czołówki, modelach z najwyższej półki i formalnej weryfikacji, której sam nie ma. Potem dostaje narzędzie, które z tamtą historią łączy tylko analogia. Teza pojawia się dopiero na slajdzie 12, a liderzy jako liderzy, czyli najważniejsza cecha tej publiczności, trafili do appendixu.

Wizualnie: bezpieczne, czyste, monotonne. Piętnaście razy ta sama beżowa karta z pomarańczową kreską, ani jednego zrzutu ekranu narzędzia, którego dotyczy szkolenie.

### Pięć najpoważniejszych zarzutów

1. **Przynęta i zamiana.** Hook pokazuje siłę frontierowego modelu + Lean + eksperta światowej klasy. Sala dostaje Copilot Chat bez licencji i bez żadnego automatycznego weryfikatora. Analogia „Lean = code review” jest naciągana: Lean sprawdza mechanicznie i kompletnie, review jest społeczne i zawodne.
2. **Teza kłóci się z własnymi dowodami.** „AI domyślnie wszędzie” stoi obok slajdów, z których wynika, że AI potrafi spowolnić eksperta (METR) i pogorszyć wynik tuż za granicą (BCG). Bystry słuchacz zapyta: to w końcu kiedy?
3. **Szkolenie dla liderów bez lidera.** Odbiorcy prowadzą ludzi i transformację, a materiał jest prawie w całości o osobistej produktywności. Strach zespołu, ocena pracy zrobionej z AI i deskilling juniorów nie mają miejsca w głównej godzinie.
4. **Za dużo opowieści naraz.** Matematyk na strychu, przemysłowa matematyka, badania, czasowniki, odwrócone pytanie, drabina, własny styl, toolbox, powrót na strych. Trzy tezy konkurują o pierwsze miejsce, więc żadna nie wygrywa.
5. **Zero widoku narzędzia.** Szkolenie z Copilota nie ma ani jednego zrzutu ekranu Copilota, a trzy dema na żywo w spotkaniu online to największe ryzyko całej godziny.

## Słabości merytoryczne

Największe ryzyko merytoryczne to dowody, które dotyczą innych narzędzi, innych ludzi i innego czasu niż te, o których jest szkolenie.

| Zarzut sceptyka | Dlaczego to boli | Jak naprawić |
| --- | --- | --- |
| „Riemann to PR dostawcy, nie konsensus naukowy” | Wynik ma trzy tygodnie, opisują go głównie media, autor jest pracownikiem firmy, której model użył, a liczba 17 mln linii ma jedno źródło. Jeden ekspert na sali może podważyć cały hook | Mówić o statusie wprost: „sprawdzony formalnie, matematycy wciąż go analizują”. Przed szkoleniem sprawdzić, co się zmieniło. Mieć w notatkach zdanie na wypadek, gdyby wynik został zakwestionowany |
| „Lean to nie code review” | Lean jest weryfikatorem mechanicznym; testy i review to sita z dziurami. Analogia obiecuje pewność, której w firmie nie ma | Zamienić obietnicę na pytanie: „Co jest naszym Lean? Gdzie mamy mechaniczne sprawdzanie, a gdzie tylko dobre chęci?” Ta słabość staje się wtedy najlepszym momentem dyskusji |
| „Żadne z tych badań nie dotyczy Copilot Chat” | BCG używał GPT-4 w 2023, METR narzędzi z początku 2025, P&G własnego środowiska. Nic nie mówi o narzędziu, które dostaje sala | Powiedzieć to pierwszemu, zanim powie ktoś z sali. Dane pokazują mechanizmy (granica, weryfikacja, pomiar), nie skuteczność konkretnego narzędzia. Dodać własny pomiar na jednym zadaniu w Copilot Chat |
| „AI domyślnie” vs METR i BCG | Teza w wersji absolutnej jest sprzeczna z własnymi slajdami | Przeformułować na wersję, którą da się sprawdzić: „Najpierw spróbuj z AI. Zostań przy AI, jeśli wygrywa z tobą bez AI”. To spina tezę, granicę BCG i pomiar METR w jedną regułę |
| „Wszystko jest przetwarzaniem informacji, więc teza jest pusta” | Lista czasowników obejmuje prawie całą pracę umysłową, więc niczego nie wyklucza | Pokazać też, gdzie AI nie pomaga albo szkodzi: decyzje personalne, rozmowy wymagające zaufania, zadania, w których sam proces jest celem (nauka, budowanie relacji). Granica czyni tezę wiarygodną |
| „Hashtag w pamięci to hack, nie umiejętność” | Nie wiadomo, czy pamięć Copilota przywołuje definicję niezawodnie. Jeśli demo zawiedzie, zawiedzie też główny argument przeciw tezie „Copilot jest słaby” | Przetestować na 10 próbach i podać wynik. Uczyć zasady (instrukcja + przykłady + checklista), a hashtag pokazywać jako jedną z jej realizacji |
| „A gdzie są frontier companies?” | Miały być przekonania z firm na czele zmian, a są głównie badania i raport Microsoftu | Dodać 1 slajd z praktyką firm. Najmocniejszy kandydat to notatka prezesa Shopify z 2025 roku, która uczyniła użycie AI podstawowym oczekiwaniem i kazała uzasadniać, dlaczego zadania nie zrobi AI. To niemal Twoja teza, w realnej firmie. Kontrprzykład: „AI-first” w Duolingo i fala krytyki, którą wywołał. Oba fakty z pamięci, do zweryfikowania |
| „Bezpieczeństwo i odpowiedzialność pominięte” | Robocze „wszystko można” jest wygodne, ale liderzy są odpowiedzialni za to, co ich zespoły wklejają i wysyłają | Jeden slajd „zielone, żółte, czerwone”: co wolno, co sprawdzić, czego nie robimy, uzgodniony z działem bezpieczeństwa. Warto też sprawdzić, czy szkolenie liczy się do obowiązku budowania kompetencji w zakresie AI z unijnego AI Act |
| „AI → deskilling” | Jedno zdanie o juniorach w appendixie to za mało jak na publiczność, która rozwija ludzi | Przenieść do głównej części jako pytanie lidera: „Czego Twój junior musi się nauczyć bez AI?” |

## Słabości narracyjne

Narracja ma za dużo wątków i za późno dochodzi do słuchacza. Twoje przeczucie, że jest zbyt złożona, jest trafne.

- **Teza w 22. minucie.** Online uwaga spada po kilku minutach. Kto wyjdzie na kawę przy badaniu BCG, nie usłyszy pytania, które jest tytułem szkolenia.
- **Bohater to Tao, nie słuchacz.** Opowieść jest o geniuszach. Chapter Leader nie widzi siebie w Riemannie, więc hook może bardziej onieśmielać („ja nie jestem Tao”), niż dawać moc.
- **Metafora strychu działa w dwie strony.** Sala ekspertów może usłyszeć: „twoje rzemiosło zostanie uprzemysłowione”. Uspokojenie przychodzi dopiero na ostatnim slajdzie, a nieufność rodzi się na drugim.
- **Trzy tezy rywalizują:** matematyka przemysłowa, odwrócone pytanie i zbuduj własny styl. Potrzebne jest jedno zdanie, które je spina, np. „Zadawaj sobie jedno pytanie, a odpowiedzi zamieniaj we własny system”.
- **Blok danych to lista badań, nie opowieść.** Każde badanie powinno odpowiadać na pytanie, które słuchacz ma w głowie: „czy to naprawdę działa?”, „czy mnie zastąpi?”, „czy nie oszukuję sam siebie?”.
- **Trzy zakończenia.** Własny styl, toolbox i powrót na strych to trzy finisze z rzędu. Wystarczą dwa: jedno wezwanie do działania i klamra.
- **Galeria prywatnych przykładów ma dwa ostrza.** Buduje autentyczność, ale sceptyk powie: „to robiłeś w Claude, nie w Copilocie” i „jadłospis to nie praca lidera”. Lepiej jeden przykład opowiedziany w 60 sekund (problem, pierwsza próba, co nie działało, co poprawiłeś) niż sześć kafelków.

### Propozycja prostszego łuku: „pokaż, potem powiedz”

1. **Minuta 0–3: zwykły poniedziałek.** Prawdziwe, nudne zadanie lidera (np. wolna notatka po spotkaniu) zrobione na oczach sali w Copilot Chat w 90 sekund. Bez wstępu.
2. **Minuta 3–5: pytanie.** „Kiedy ostatnio zrobiłeś to ręcznie? Dlaczego?” Teza pada od razu.
3. **Minuta 5–10: dowód, że to skaluje się aż do granic wiedzy.** Erdős, ETP i Riemann jako jeden slajd z osią czasu, z puentą o weryfikacji. Matematyka jest dowodem, nie głównym wątkiem.
4. **Minuta 10–18: gdzie to działa, gdzie nie.** Granica, pomiar i jedna reguła: spróbuj, zostań, jeśli wygrywa.
5. **Minuta 18–40: drabina Copilota** na Twoich nagraniach z krótkimi wstawkami na żywo.
6. **Minuta 40–52: Ty jako lider.** Zespół, strach, juniorzy, jawność użycia AI.
7. **Minuta 52–60: Twój styl, toolbox i jedno zdanie na koniec.**

## Słabości estetyczne i wizualne

Prezentacja jest schludna, ale nie zapada w pamięć: to dokument rozłożony na slajdy, a nie spektakl. Masz rację co do chwytliwości.

- **Monotonia szablonu.** Około 15 slajdów to siatka beżowych kart z pomarańczową kreską. Po piątym słuchacz przestaje widzieć różnicę między slajdami.
- **Brak obrazów.** Strych bez strychu, Riemann bez jednej kartki rękopisu czy linijki Lean, Copilot bez Copilota. Najsilniejsze kadry tej historii (ręczny zapis kontra 17 mln linii kodu, 250 000 stron) proszą się o obraz, a dostały liczby w kartach.
- **Za dużo tekstu na online.** W udostępnionym oknie Teams slajd jest często wielkości pół ekranu laptopa. Tekst 24 px na kanwie 1920 px staje się wtedy nieczytelny. Tabele na slajdach („slaby”, „audyt”, „role”) to materiał do czytania, nie do słuchania.
- **Szczyty wizualne usunięte.** Najmocniejsze pojedyncze liczby (95%, 16%) wylądowały w appendixie, a w głównej części został jeden kolorowy slajd („teza”). Rytm jest płaski.
- **Wykres poszarpanej granicy to ilustracja udająca dane.** Kropki i linia nie pochodzą z badania. Sceptyk z BI to zauważy. Trzeba albo podpisać „schemat poglądowy”, albo zastąpić prawdziwym wykresem z artykułu (z prawami do użycia).
- **Brak kotwicy wizualnej dla tezy.** Pytanie „dlaczego nie AI?” nie ma znaku, który słuchacz zapamięta (ikona, naklejka, gest). Gdyby miało, mogłoby wracać na każdym slajdzie i w toolboxie.

**Kierunek:** mniej slajdów, więcej pełnoekranowych kadrów. Jedna myśl, jeden obraz lub jedna liczba, tekst minimum 40 px. Szczegóły przenieść do toolboxu i appendixu.

## Słabości formalne

Te usterki są drobne każda z osobna, ale razem dają sceptykowi amunicję („nawet slajdy nie są dopięte”).

- **23 slajdy i 3 dema na żywo w 60 minut online.** Plan zakłada prawie 2,5 minuty na slajd łącznie z demami, bez zapasu na problemy z połączeniem i pytania. Realnie zmieści się 12–15 slajdów.
- **Niezweryfikowane liczby na slajdach:** \~25% i \~40% (BCG), cytat Tao z 2024 roku, 17 mln linii Lean. Każda z nich to miejsce, w którym ktoś z sali może zapytać „skąd to?”.
- **Nierówna jakość źródeł.** Recenzowane badania (BCG, P&G), raport z kontrowersyjną metodologią (MIT), raport dostawcy (Microsoft) i newsy sprzed trzech tygodni (Riemann) stoją obok siebie, jakby ważyły tyle samo. Brakuje oznaczenia, co jest badaniem, co raportem, a co doniesieniem.
- **Puste miejsca na slajdach:** \[Prowadzący\], \[data\], \[link do folderu\], \[czas przed / po\]. Łatwo je przeoczyć przy ostatnich poprawkach.
- **Rozjazdy między materiałami.** W dokumencie roboczym tabela źródeł wciąż wymienia Team prompts, a w Copilot Chat bez licencji ich nie ma. Skrypt odwołuje się do numerów slajdów, które zmienią się przy każdej przebudowie.
- **Brak slajdu z agendą i obietnicą.** Na spotkaniu online uczestnicy chcą w pierwszej minucie wiedzieć, co dostaną i ile to potrwa.
- **Brak miary sukcesu.** Celem jest adopcja, ale nic jej nie mierzy: ani ankieta przed i po, ani liczba wpisów we wspólnym kanale po 30 dniach.
- **Język.** Mieszanka polskiego i angielskiego (slop, show & tell, Notebook, frontier, hook) jest naturalna dla części sali, a dla innych brzmi jak żargon. Warto zdecydować świadomie, które słowa zostają po angielsku.

## Czego uczy ta krytyka

Większość słabości ma jedno źródło: materiał zbudowano od strony tego, co prowadzący wie, a nie od strony tego, co słuchacz ma zrobić w poniedziałek. Te zasady pomogą przy kolejnej wersji.

1. **Test jednego zdania.** Zanim powstanie slajd, dokończ zdanie: „Po tej godzinie Chapter Leader…”. Każdy slajd, który tego zdania nie wspiera, idzie do appendixu.
2. **Pokaż, potem powiedz.** Demonstracja w pierwszych minutach przekonuje szybciej niż 20 minut argumentów, zwłaszcza sceptyków.
3. **Słuchacz jest bohaterem.** Geniusze z historii są tylko dowodem, że metoda działa. Bohaterem jest lider, który w poniedziałek pisze notatkę po spotkaniu.
4. **Uprzedź najsilniejszy kontrargument.** Powiedz o ograniczeniach dowodów i narzędzia, zanim zrobi to sala. Szczerość co do granic jest najmocniejszym argumentem za resztą.
5. **Teza musi dać się obalić.** „AI wszędzie” przegrywa z pierwszym kontrprzykładem. „Spróbuj, zostań, jeśli wygrywa” wygrywa z każdym.
6. **Hierarchia dowodów na widoku.** Oznaczaj, co jest badaniem, co raportem, a co doniesieniem. Twój zespół BI i DS to doceni.
7. **Slajd to kadr, nie strona.** Online: jedna myśl, duży obraz lub liczba, tekst co najmniej 40 px. Reszta idzie do materiałów do czytania.
8. **Publiczność decyduje o temacie.** Dla liderów pytanie „jak ja używam AI” jest tylko połową tematu. Drugą połową jest pytanie „jak prowadzę ludzi, którzy używają AI”.
9. **Zrób pre-mortem własnego szkolenia.** „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?” Odpowiedzi to najlepsza lista poprawek.

## Plan poprawek

Kolejność wynika z tego, ile dana poprawka zmienia; zacznij od decyzji o kształcie, bo od nich zależą wszystkie pozostałe.

### Najpierw: decyzje o kształcie

- [ ] Zdanie „Po tej godzinie Chapter Leader…” i jedno zdanie spinające trzy tezy
- [ ] Teza w wersji, którą da się obalić: „Spróbuj z AI, zostań, jeśli wygrywa”
- [ ] Nowy łuk „pokaż, potem powiedz”: demo w pierwszych 3 minutach, teza w 5. minucie
- [ ] Blok lidera (zespół, strach, juniorzy, jawność użycia AI) z powrotem w głównej godzinie

### Potem: treść

- [ ] Matematyka: jeden slajd z osią czasu Erdős, ETP, Riemann, ze statusem Riemanna powiedzianym wprost
- [ ] Analogia „Lean = review” jako pytanie „co jest naszym Lean?”, a nie jako obietnica
- [ ] Slajd z praktyką firm: Shopify (teza w praktyce) i Duolingo (kontrprzykład), po weryfikacji
- [ ] Zdanie o tym, czego badania nie mówią o Copilot Chat, plus własny pomiar jednego zadania
- [ ] Slajd „gdzie AI nie pomaga”, żeby teza miała granicę
- [ ] Slajd „zielone, żółte, czerwone” o danych, uzgodniony z działem bezpieczeństwa
- [ ] Jeden własny przykład opowiedziany w 60 sekund zamiast galerii sześciu kafelków (galeria do appendixu)
- [ ] Test #hashtagów na 10 próbach, wynik w notatkach

### Na koniec: forma i wygląd

- [ ] Główna część skrócona do 12–15 slajdów
- [ ] Nagrania demo (30–90 s) zamiast trzech dem na żywo; na żywo najwyżej jedno
- [ ] Zrzuty ekranu Copilot Chat na slajdach drabiny
- [ ] Pełnoekranowe kadry: strych, rękopis kontra kod Lean, 250 000 stron; tekst co najmniej 40 px
- [ ] Znak tezy (ikona lub naklejka „dlaczego nie AI?”) powtarzany na slajdach i w toolboxie
- [ ] Wykres granicy podpisany jako schemat poglądowy albo zastąpiony prawdziwym
- [ ] Oznaczenia źródeł: badanie, raport, doniesienie
- [ ] Agenda w pierwszej minucie; ankieta przed i po jako miara sukcesu
- [ ] Uzupełnione puste miejsca i zgodność dokumentu roboczego z prezentacją
