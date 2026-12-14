# Notatki prowadzącego: Dlaczego (nie) AI? Kick-off v7

Wyciągnięte z notatek prelegenta (`<aside>`) każdego slajdu. Źródło: artefakt Slides w Claude.


## Sekcja: Wstęp: „Poproszę tort.” Oceniamy AI po pierwszym zdaniu.


### 1. tort (`tort`)

Minuta 0:00–1:00. Zacznij od sceny, nie od powitania. Powiedz to zdanie spokojnie, jakbyś stał przy ladzie w cukierni: „Poproszę tort.” Pauza. „Co dostanę?” Klik: zwykły tort, biszkopt, krem, „Sto lat”. „Cukiernik nie jest zły. Zrobił dokładnie to, o co poprosiłem: tort.” Dopiero teraz obietnica i plan, w dwóch zdaniach (na slajdzie ich nie ma): „Przez pół godziny sprawdzimy, dlaczego z AI robimy to samo co przy tej ladzie. Wyjdziecie z jednym swoim zadaniem zrobionym lepiej i kartą, której użyjecie jutro rano.” Przejście: „Zanim pójdziemy dalej, Wasza kolej.”


### 2. czat-tort (`czat-tort`)

Minuta 1:00–2:00. Pytanie aktywizujące, 40 sekund ciszy na czacie. Przeczytaj na głos 3–4 odpowiedzi bez nazwisk („przeciętny”, „czekoladowy”, „jakiś”). Złap słowo, które oznacza przeciętny wynik, i powtórz je: „Właśnie. Przeciętny. Poprawny, tylko nie mój.” Most: „Z AI robimy dokładnie to samo. Jedno zdanie, przeciętna odpowiedź, i wyrok: to nie dla mnie. Zobaczcie ten sam mail trzy razy.” Jeśli czat milczy: podaj swoją odpowiedź i idź dalej, nie czekaj dłużej niż minutę.


### 3. Ten sam mail, trzy razy (`trzy-proby`)

Minuta 2:00–4:00. Pokaż, nie mów. Nagranie 90 s według scenariusza materialy/nagranie-v5.md (wklejony mail ćwiczeniowy, syntetyczny: kierownik prosi o raport do piątku zamiast do środy). Kliknięcia idą za nagraniem: dymek 2, gdy pada druga prośba, dymek 3 przy trzeciej, zdanie „Ten sam model. Inna prośba.” dopiero po ostatniej odpowiedzi. Próba 1 zwykle daje długą, uprzejmą odpowiedź z obietnicą terminu, którego nikt nie ustalił. Próba 2 poprawia długość. Próba 3, w nowej rozmowie, z kontekstem, formą, zasadami i oczekiwaniem, daje krótką odpowiedź z tym, co realnie będzie do piątku. Opisuj to, co widać na nagraniu: jeśli wynik był inny, powiedz to. Plan B: zrób to samo na żywo w Copilot Chat (jedyny pokaz na żywo), z prośbami z materialy/mail-cwiczeniowy.md; jeśli i to zawiedzie, zostań na slajdzie i opowiedz różnicę w dwóch zdaniach. Nie nazywaj jeszcze czterech elementów prośby; padną przy zamówieniu tortu. Przejście: „Skąd ta różnica? Zacznijmy od tego, jak piszemy.”


## Sekcja: Budowanie: nawyk wyszukiwarki, przestrzeń odpowiedzi, Riemann, Tao, zamówienie tortu.


### 4. Ile słów miała Twoja ostatnia prośba do AI? (`ile-slow`)

Minuta 4:00–5:00. Ankieta w Teams, 30 sekund, anonimowa: „1–5 słów, 6–20 słów, ponad 20”. Pokaż wynik bez komentarza oceniającego. Zwykle wygrywa 1–5. Stare podejście w trzech zdaniach: „Przez lata nauczyliśmy się pisać do wyszukiwarki kilka słów kluczowych. Wyszukiwarka i tak zwraca dziesięć linków, a my wybieramy. Czat zwraca jedną odpowiedź, więc tych kilka słów musi wystarczyć za cały kontekst.” Klik: puenta. Nie podawaj liczb o długości zapytań: nie mamy sprawdzonego źródła. Przejście: „Pokażę Wam, co się dzieje z odpowiedzią, kiedy dopisujemy kolejne zdania.”


### 5. przestrzen (`przestrzen`)

Minuta 5:00–7:00. Animacja „Przestrzeń odpowiedzi”, 88 sekund, bez dźwięku: mówisz na żywo według scenariusza w animacje/pilot-przestrzen-odpowiedzi/scenariusz.md (około 150 słów, tempo spokojne). Klik uruchamia klip. Najważniejsze zdania: „Każda kropka to mail, który model mógłby napisać. Wszystkie poprawne, wszystkie jakieś.” Przy pierwszej próbie: „Poprawny mail, tylko nie Twój. I tu większość z nas mówi: to nie dla mnie.” Przy trzeciej: „Nie dlatego, że model nagle zmądrzał. Dlatego, że zostawiłeś mu mniej miejsca na zgadywanie.” Ostatnie zdanie mówi klip: „Trzecia próba to nie upór. To zawężanie.” Zostaw je 3 sekundy w ciszy. Liczby kropek są poglądowe, nie z pomiaru; jeśli ktoś zapyta, powiedz to wprost. Plan B, gdy klip się nie odtwarza: narysuj to słowami na kadrze startowym w 30 sekund. Przejście: „Czy to działa tylko przy mailach? Najlepsza historia, jaką znam, jest z matematyki.”


### 6. riemann (`riemann`)

Minuta 7:00–8:00. Historia, nie wykład. Zawieś głos po liczbie: „Nikt ich nie przeczytał. Jak to możliwe, że wiemy, że są poprawne?” Klik: „Program sprawdził je w dobę.” Historia w trzech zdaniach: 20.11.2026 matematyk Levent Alpöge (pracuje w Anthropic) opublikował dowód uogólnionej hipotezy Riemanna jako bibliotekę w Lean, zrobioną razem z Claude; liczba linii ze strony Andrew Sutherlanda z MIT, udział AI opisały m.in. TechCrunch i notatka autora. Dzień później Lean FRO i Mathlib uznały, że sformułowanie i dowód są poprawne: twierdzenie było wcześniej zapisane w Mathlib i sprawdzone przez ekspertów, biblioteka się kompiluje, a dowód sprawdziło jądro Lean i niezależne programy. Sens dla sali: AI zadziałało, bo pracowało w ścisłych ramach. Wiadomo było dokładnie, co ma wyjść, na czym budować, w jakiej formie i według jakich zasad, a każdy krok sprawdzał program. Uczciwie: komunikat nie opisuje, jak powstał dowód; zrozumienie i recenzja matematyków są otwarte. NIE mów o „250 000 stron” (autor przyznał, że to żart). Miejsce na Twoją historię: jedno zdanie o Twojej pierwszej i trzeciej próbie przy zwykłym zadaniu. Przejście: „Co o tym mówią sami matematycy?” Jeśli pomijasz następny slajd (cytat Tao), przejście jak dawniej: „Wy nie macie Lean. Macie coś prostszego: zamówienie.”


### 7. tao (`tao`)

Minuta 8:00–8:30. Trzydzieści sekund, jedno zdanie cytatu i jedno komentarza; to most od Riemanna do zamówienia, nie nowy wątek. Cytat jest też zaczepką: kto chce zajrzeć głębiej, ma ten wywiad w wędce (Numberphile, 20 min). Powiedz: „Terence Tao, jeden z najwybitniejszych żyjących matematyków, w październiku, gdy jedna z firm AI opublikowała naraz ogromną paczkę dowodów wygenerowanych przez AI, powiedział: widzimy koniec romantycznej ery matematyki, ery bohaterów. Wchodzimy w erę przemysłową: duże zespoły, programy, sprawdzanie.” Klik: „I dodał uczciwie: dzieją się rzeczy ekscytujące, ale coś tracimy.” Sens dla sali, powiedz to wprost: „Wielu z nas myśli o swojej pracy podobnie: że to, co robimy, jest wyjątkowe, niezastępowalne, trochę romantyczne. A często to kwestia dobrze ułożonego procesu od początku do końca: wiadomo, co wchodzi, co ma wyjść, kto i jak sprawdza.” Nawet w matematyce, najbardziej samotnej dziedzinie, wynik daje już nie geniusz z pustą kartką, tylko proces z ramami i sprawdzaniem. Druga połowa przyda się przy slajdzie „Gdzie zostaję, gdzie odpuszczam” (nauka od zera). Brzmienie: cytat podajemy za relacją Business Insidera i stroną Tao o AI (tao-web, ai-views), obie zgodne co do sensu; na slajdzie jest skrót i tłumaczenie, nie dosłowny zapis nagrania, więc mów „powiedział mniej więcej tak” i nie dodawaj, że „matematyka się skończyła” (to zdanie prof. Mądrego, inny wywiad). Jeśli start się opóźnił, pomiń ten slajd. Przejście: „Wy nie macie Lean. Macie coś prostszego: zamówienie.”


### 8. zamowienie (`zamowienie`)

Minuta 8:30–9:15. Wracamy do cukierni. Każda linijka na klik, gdy ją mówisz, jakbyś dyktował zamówienie: urodziny Zosi, sześć lat, kocha dinozaury (klik), dwa piętra dla dwunastu osób (klik), bez orzechów, bo jeden z gości ma alergię (klik), odbiór w sobotę o dziesiątej, napis „Zosia 6” (klik). Dopiero teraz nazwij cztery słowa po lewej stronie linijek: kontekst, forma, zasady, oczekiwanie. „To nie jest sztuka pisania promptów. To zwykłe zamówienie. Robicie je co tydzień, tylko nie przy AI.” Puenta na później, tu jej nie mów: tort z cukierni zobaczysz w sobotę; od AI za 20 sekund. Przejście: „Żeby było łatwiej, zamieńmy to na cztery pytania.”


## Sekcja: Kulminacja: cztery pytania i trzy próby na własnym zadaniu.


### 9. Zanim wyślesz (`cztery-pytania`)

Minuta 9:15–10:00. Framework, odsłaniany pytanie po pytaniu. Przy każdym jedno zdanie z tortu i jedno z maila: „Dla kogo i po co? Zosia i dinozaury. Zespół, który nie był na spotkaniu.” „Jak ma wyglądać? Dwa piętra. Trzy punkty, do 120 słów.” „Czego nie wolno? Orzechów. Zgadywania dat: jeśli nie wie, niech napisze »do ustalenia«.” „Po czym poznam, że gotowe? Napis i sobota, dziesiąta. W piątek każdy wie, co robi.” Ostatnie pytanie jest w innym kolorze, bo bez niego nie wiesz, czy wynik wygrywa. Teza, powiedziana na głos, nie na slajdzie: „W prostym codziennym zadaniu trzecia próba z tymi czterema odpowiedziami wygrywa częściej niż pierwsza. Sprawdźmy to na Was, teraz.” Kontrargument powiedz sam, zanim padnie: „Ktoś pomyśli: szybciej zrobię to sam. Może. Ocenisz po trzeciej próbie, nie po pierwszej.”


### 10. koszt (`koszt`)

Minuta 10:00–11:30. Animacja „Koszt próby”, około 85 sekund, bez dźwięku; mówisz według animacje/koszt-proby/scenariusz.md. Klik uruchamia klip. To trzecie przesłanie kick-offu: iteruj, nie oceniaj po pierwszej próbie. Kluczowe zdania: „W sobotę odbieram. A tam orzechy. Na poprawkę za późno.” Przy osi AI: „Dwadzieścia sekund, przeciętny. Czterdzieści, bliżej. Minuta i mam Zosię 6 bez orzechów.” Ostatnie zdanie mówi klip: „Więc nie oceniaj po pierwszej.” Czasy na osi są przykładowe (schemat poglądowy). Plan B: powiedz to w dwóch zdaniach przy kadrze startowym. Przejście: „Sprawdźcie to sami. Teraz.”


### 11. Twoje zadanie. Trzy próby. (`cwiczenie`)

Minuta 11:30–22:30 (ćwiczenie „Trzy próby”, razem z omówieniem na następnym slajdzie 12,5 min). Zegar mów na głos. 0–1: wklej do czatu blok „ćwiczenie” z materialy/teksty-do-czatu.md (instrukcja, lista prostych zadań, mail ćwiczeniowy, adres Copilot Chat) i zasadę danych na dziś: bez nazwisk, danych klientów, ocen pracowników i umów. 1–3: próba 1. 3–4: ankieta 1 (wygrywa, remis, przegrywa w porównaniu z tym, co zrobiłbyś sam). 4–5: próba 2 w tej samej rozmowie. 5–9: próba 3 w nowej rozmowie, z czterema pytaniami ze slajdu wcześniej. 9–10: ankieta 2. Ankiety są anonimowe. Kto skończy wcześniej: czwarta próba albo sprawdzenie zdanie po zdaniu, czy AI czegoś nie dopisało. Gdy ćwiczenie się przeciąga, skróć omówienie do wyniku ankiet i jednego głosu z czatu. Plan B w pliku ćwiczenia cwiczenia/cw-01-trzy-proby.md.


### 12. wynik (`wynik`)

Minuta 22:30–24:00. Wynik sali: udostępnij obie ankiety Teams obok siebie (po próbie 1 i po próbie 3). Powiedz, czy teza przetrwała: więcej „wygrywa” po trzeciej niż po pierwszej. Jeśli nie przetrwała, powiedz to wprost i zapytaj czat, co nie zadziałało; to też jest wynik. Pytanie do czatu: „Które z czterech pytań zrobiło największą różnicę?” Przeczytaj 2–3 odpowiedzi bez nazwisk. „Przegrywa” po trzeciej próbie to uczciwa ocena: to zadanie możesz odpuścić świadomie. Przejście: „Właśnie o tym, gdzie odpuścić, jest następny kadr.”


## Sekcja: Zakończenie: granica, karta na jutro, wędka i klamra.


### 13. zostac (`zostac`)

Minuta 24:00–25:30. Animacja „Zostać czy odpuścić”, około 90 sekund; mówisz według animacje/zostac-czy-odpuscic/scenariusz.md. Klik uruchamia klip. To granica reguły „Spróbuj z AI. Zostań, jeśli wygrywa”: dwa pytania zamiast „czy AI jest dobre”. Położenie zadań jest poglądowe: zaproś czat, żeby ktoś przesunął jedno zadanie po swojemu („u mnie liczby do raportu są w lewym górnym, bo nie mam z czym porównać”). Gwiazda to dowód z historii Riemanna: najdroższy możliwy błąd, a zostaje, bo sprawdzała go maszyna. Zasada danych na dziś, jeśli jeszcze nie padła: bez nazwisk, danych klientów, ocen pracowników i umów. Plan B: następny slajd pokazuje to samo jako dwie kolumny. Przejście: „Na jutro dostajecie jedną kartę.”


### 14. Gdzie zostaję, gdzie odpuszczam (`wygrywa-odpuszczam`)

Minuta 25:30–26:00, po animacji (albo zamiast niej, gdy klip nie działa). Granica reguły „Spróbuj z AI. Zostań, jeśli wygrywa”. Lewa kolumna: przykłady, gdzie trzecia próba zwykle wygrywa; poproś, żeby każdy dopisał w myślach swoje. Klik: prawa kolumna. Relacje i zaufanie (trudna rozmowa, feedback). Decyzje o ludziach: AI może pomóc przygotować, nie decyduje. Nauka od zera: gdy celem jest umiejętność, skrót ją zabiera. Dane: zasada na dziś, dopóki dział bezpieczeństwa nie zatwierdzi zasad zielone, żółte, czerwone: bez nazwisk, danych klientów, ocen pracowników i umów (pełne zasady w module 01). Jedno zdanie o narzędziu, jeśli ktoś pyta: Copilot Chat bez dodatkowej licencji działa w przeglądarce, aplikacji Microsoft 365 Copilot, Edge, Outlooku i Teams, ale od 15.04.2026 nie w Word, Excel i PowerPoint (szczegóły w appendixie). Przejście: „Na jutro dostajecie jedną kartę.”


### 15. Na jutro rano (`na-wynos`)

Minuta 26:00–27:00. Artefakt na wynos: karta i szablon prośby. Wklej do czatu blok „karta” z materialy/teksty-do-czatu.md (ten sam tekst do skopiowania). Poproś, żeby każdy wkleił szablon do swojej notatki albo do Copilot Chat i wypełnił pierwszą lukę swoim jutrzejszym zadaniem, teraz, 30 sekund. Jedno pytanie do zespołu dla liderów na sali: „Które zadanie sprawdzimy w tym tygodniu trzema próbami?” Przejście: „A jeśli chcecie iść dalej sami, nie musicie czekać na kolejne szkolenie.”


### 16. Dalej na własną rękę (`wedka`)

Minuta 27:00–28:30. Mapa, nie lista: wszystko kręci się wokół Twojego zadania, nie wokół kursu. Wklej do czatu blok „dalej” z materialy/teksty-do-czatu.md (lista z linkami). Po jednym zdaniu na pozycję: Microsoft Learn, oficjalna ścieżka o narzędziu, które macie (interfejs po polsku, treść po angielsku). Elements of AI, bezpłatny kurs po polsku. AI CODZIENNIE, 3–4 minuty dziennie po polsku (czytane sklonowanym głosem); Hard Fork, tygodniowy komentarz po angielsku. Terence Tao w Numberphile, 20 minut: ten sam matematyk, którego zdanie o „erze bohaterów” słyszeliście, mówi, co AI zmienia w jego dziedzinie i co się traci; po polsku rozmowa z prof. Andrzejem Draganem. Debata Open to Debate o tym, czy AI zabierze pracę; po polsku panel „Czy sztuczna inteligencja pomoże Polsce?” z 2023 r. Opisy i zastrzeżenia: docs/materialy-otwarte.md i ściąga. Cykl w jednym zdaniu: „Kto chce więcej, zapisuje się na 01 AI 101, potem ścieżka.” Ankieta Teams (30 s): „Po który materiał sięgniesz najpierw?” Przejście: „Na koniec wracamy do cukierni.”


### 17. klamra (`klamra`)

Minuta 28:30–30:00. Klamra i wezwanie do działania. Pierwsze zdanie powiedz powoli: „U cukiernika nie ma trzeciej próby. Tort zobaczysz w sobotę, kiedy na poprawkę jest za późno.” Klik: „AI pokaże go za 20 sekund. I przyjmie poprawkę.” Klik: wezwanie. Przez tydzień jedno zwykłe zadanie dziennie, trzy próby, z kartą czterech pytań; w piątek zgłoś jedno zadanie w ankiecie jednym kliknięciem: wygrywa, remis albo przegrywa (to nasza miara). Liderom jedno zdanie: „Dajcie zespołowi czas na trzy próby i pokażcie swoją; reszta jest na ścieżkach Chapter Leader i Product Owner.” Wklej do czatu ankietę „po” i link do zapisów na 01. Kończysz punktualnie. Pytania, na które nie starczyło czasu, zbierz i odpowiedz w wiadomości po spotkaniu; pytania o licencje i zasady firmy dopisz do listy pytań otwartych.


## Sekcja: Appendix: narzędzie, cykl i źródła.


### 18. Na pytania z sali (`sep-app`)

Appendix. Nie pokazujesz go w głównym przebiegu; przechodzisz tu tylko na pytanie z czatu.


### 19. Co ma Twój Copilot Chat, a czego nie (`copilot`)

Appendix, na pytania z sali. Od 15.04.2026 Copilot Chat bez licencji Microsoft 365 Copilot nie działa w Word, Excel, PowerPoint i OneNote. Działa w przeglądarce (copilot.cloud.microsoft), w aplikacji Microsoft 365 Copilot, w Edge oraz w Outlooku i Teams, gdzie pracuje na treści, którą masz otwartą; w Outlooku Microsoft zostawił też funkcje skrzynki i kalendarza. Nie korzysta sam z danych firmy (plików w SharePoint, spotkań): trzeba je wkleić albo wgrać, i tu wracają zasady zielone, żółte, czerwone. Dzień przed szkoleniem sprawdź w swoim koncie, czy to aktualne; ustawienia administratora mogą się różnić. Źródła: Microsoft Learn, Copilot Chat overview (10.12.2026); komunikat MC1253858.


### 20. Dokąd dalej po kick-offie (`cykl`)

Appendix, na pytanie „co dalej po kick-offie?”. Każdy moduł dokłada szczebel do tego samego zadania: 01 jak działa AI i gdzie się myli, 02 i 03 prośby i stałe instrukcje, 04 pierwszy własny skill bez kodu. Ścieżki: A Każdy (kick-off i 01–04), B Chapter Leader (A i 05: zespół, kontrakt, miary), E Product Owner (A i 12: backlog, głos klienta), C Twórca (A, 06, 07, 10), D Dane (A, 06, 08, 09, 10); 11 do wyboru. Kadencja co 2 tygodnie. Opisy ścieżek w one-pagerach.


### 21. Źródła i ich wiarygodność (`zrodla`)

Hierarchia dowodów na widoku: sceptyk zobaczy, że wiemy, co jest czym. Animacja „Przestrzeń odpowiedzi” to schemat poglądowy, nie pomiar.
