# Kryteria jakości materiałów

Jedno źródło prawdy dla wszystkich skilli w `.agents/skills/` i dla ludzi. Redaktor pisze według tych kryteriów, twórcy slajdów i ćwiczeń je spełniają, audytor i krytycy oceniają według nich i w raportach podają identyfikator kryterium (np. `S2`), zamiast przepisywać zasady. Kryteria wynikają z [zasad projektowania](zasady-projektowania.md) i [zasad oznaczania źródeł](zrodla-i-oznaczenia.md); gdy zmieniasz regułę, zmień ją tam i tutaj, nigdy w skillu.

Kolumna „Skrypt” mówi, czy kryterium sprawdza automat: `audyt` (`audytor-materialow/scripts/audyt.py`), `pptx` (`tworca-pptx/scripts/sprawdz_pptx.py`), `ćw` (`tworca-cwiczen/scripts/sprawdz_cwiczenie.py`), `słownik` (`straznik-slownika/scripts/sprawdz_slownik.py`). Pozostałe ocenia człowiek albo skill krytyka.

## A. Atrakcyjność i narracja

Kryteria trenera z 2026-12-13 („szkolenie jest atrakcyjne i skuteczne, gdy…”). Ocenia je krytyk uczestnika i krytyk trenera; A5 mierzy też kontaktówka składacza talii, a ocenia krytyk wizualny.

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| A1 | Jeden wątek w czterech aktach: wstęp (hak, nazwany problem, historia z przykładem), budowanie (stare podejście, możliwości, badania, doświadczenie), kulminacja (rozwiązanie problemu, teza postawiona i obroniona, framework, zastosowanie w praktyce), zakończenie (wnioski, ograniczenia, dalsze kroki). Plan slajdów przypisuje każdy slajd główny do aktu; slajd, który nie należy do wątku, idzie do appendixu | |
| A2 | Mówienie prowadzącego to najwyżej 15–20 minut ciągiem, potem praktyka albo dyskusja; w kick-offie 30 min mówienia jest najwyżej połowa. W bloku mówienia co około 5 minut pytanie aktywizujące (czat, ankieta, reakcja) | |
| A3 | W pierwszych 3 minutach uczestnik rozpoznaje swój problem i słyszy obietnicę, że wyjdzie z jego rozwiązaniem (obietnica powiedziana, nie wypisana: S6) | |
| A4 | Na wynos od jutra: uczestnik wychodzi z artefaktem, którego użyje następnego dnia (prośba do skopiowania, pytania do rozmowy w zespole lub chapterze, szablon skilla, zadania albo historyjki), dopasowanym do możliwości i ograniczeń firmy, i zaczyna go wypełniać na szkoleniu. Konspekt podaje zadanie po szkoleniu, którego wykonanie da się policzyć (miara sukcesu) | |
| A5 | Różnorodność kadrów: plan slajdów podaje typ kadru z [katalogu](styl-wizualny.md#katalog-kadrów); dwa kolejne slajdy główne nie mają tego samego typu, w każdych czterech kolejnych są co najmniej trzy typy. Po pierwszych czterech slajdach nie da się przewidzieć następnych. Mierzone na obrazie: układ to odcisk siatki 8×6 wyrenderowanego slajdu, dwa slajdy o podobieństwie co najmniej 0,80 mają ten sam układ | audyt, kontaktówka |
| A6 | Metafora prowadząca: jedna codzienna, uniwersalna metafora niesie wątek, wraca w kulminacji i w klamrze; w szkoleniach dla szerokiego grona motywy znane każdemu, w lekkim tonie i z umiarem | |
| A7 | Dowody służą ciągłości opowieści: badanie opowiedziane jak historia (kto, co sprawdził, co wyszło, czego nie mówi), nie lista liczb; żadnej liczby „dla powagi” | |
| A8 | Wygląd według [stylu wizualnego cyklu](styl-wizualny.md): paleta projektu, krój Inter, kadr rośnie razem z myślą; nie domyślny motyw narzędzia. Kluczowy model albo kulminacja ma kadr ruchomy (animacja lub odsłony) | |

## N. Narracja i łuk opowieści

Dodane 2026-12-15, gdy talia przeszła wszystkie bramki, a trener ocenił, że całość „się kupy nie trzyma”. Grupa A pyta, czy szkolenie ma elementy dobrej opowieści; grupa N pyta, czy one składają się w jedną. Wiedza i narzędzia: [warsztat opowieści](../.agents/skills/architekt-opowiesci/references/warsztat-opowiesci.md), źródła: [narracja.md](narracja.md). Ocenia `krytyk-narracji` w czystym kontekście, dwa razy: na szkielecie (przed slajdami) i na gotowej talii z notatkami. Przy kryteriach podana jest **waga najniższa**: krytyk nie może jej obniżyć, może podnieść. W razie wątpliwości krytyk wybiera wyższą wagę; uzasadnienie „ale slajd jest ładny” nie istnieje.

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| N1 | Zdanie główne: szkielet zawiera jedno pełne zdanie z punktem widzenia i stawką; krytyk, który nie widział szkieletu, odtwarza je z talii i notatek, a oba zdania znaczą to samo. Brak zdania albo inne zdanie odtworzone z talii: **blokujące** | audyt (obecność) |
| N2 | Każdy slajd główny podpina się do zdania głównego jednym „bo”; slajd bez podpięcia idzie do appendixu. Jeden taki slajd: ważne; dwa lub więcej: **blokujące** | |
| N3 | Łuk, nie krąg: między kolejnymi slajdami głównymi da się wstawić „i dlatego”; ta sama myśl na trzech slajdach głównych bez nowego kroku: **blokujące**, na dwóch: ważne | |
| N4 | Spójność przesłania: żadne dwa miejsca (slajd, notatka, ćwiczenie, czat, materiał po szkoleniu) nie dają sprzecznych poleceń ani różnych wartości tej samej stałej (liczba prób, nazwy i kolejność części prośby). Stałe zapisuje tabela „Stałe opowieści” w szkielecie. Sprzeczność: **blokujące** | audyt |
| N5 | Bohaterem jest uczestnik: jego „co jest” (konkretna chwila z jego tygodnia) pada w pierwszych 3 minutach, a odcinek bez uczestnika w kadrze trwa najwyżej 5 minut. Uczestnik pojawia się dopiero po pierwszej ćwiartce czasu: **blokujące** | |
| N6 | Tytuł i opis szkolenia obiecują to, czego talia dowodzi; obietnica z tytułu, na którą talia nie odpowiada w głównym wątku: **blokujące** | |
| N7 | Konkret zamiast klątwy wiedzy: każdy przykład i dowód pochodzi ze świata uczestnika albo zostaje jednym zdaniem przetłumaczony na jego dzień; dowód, który służy fascynacji autora, a nie decyzji uczestnika, idzie do appendixu. Ważne, a gdy zajmuje więcej niż jedną szóstą czasu mówienia: **blokujące** | |
| N8 | Chwila do zapamiętania: jedna rzecz pokazana, nie opowiedziana; w szkoleniu o narzędziu to narzędzie przy pracy (ta sama prośba przed i po, na żywo albo nagranie). Brak: ważne | |
| N9 | Opór słuchacza: najsilniejszy zarzut sceptyka pada głośno i dostaje odpowiedź w głównym wątku, przed ćwiczeniem. Brak: ważne | |
| N10 | Jedno zakończenie: jedno wezwanie do działania, jedna liczba, jeden artefakt, potem obraz nowej rzeczywistości. Więcej niż dwa slajdy główne po ćwiczeniu, które coś „podsumowują”: ważne | |
| N11 | Opowieść w trzy minuty: szkielet zawiera prozę do przeczytania na głos bez slajdów, Story Spine i listę cięć. Brak którejkolwiek części: **blokujące** dla bramki szkieletu | audyt (obecność) |
| N12 | Narastanie: scenorys ma krzywą napięcia (1–5 na beat), która rośnie do kulminacji; kulminacja jest najmocniejszym momentem treścią i formą (pokaz, animacja, wynik sali), a ostatnia ćwiartka jest najczytelniejsza. Druga połowa słabsza albo mniej czytelna niż pierwsza: **blokujące** | |
| N13 | Zaskoczenie i otwarte pętle: pętla otwarta w pierwszych minutach i zamknięta w kulminacji z tą samą siłą; co najmniej jedno zaskoczenie na akt, które łamie przewidywanie uczestnika i służy zdaniu głównemu. Brak pętli albo zaskoczenia: ważne | |
| N14 | Język zdania głównego i nazw: zdanie główne rozumie osoba spoza projektu za pierwszym razem (bez metafory i żargonu, najwyżej około 20 słów); nazwy pojęć w zwykłym polskim znaczeniu, bez kalk i słów użytych w nowym znaczeniu. Zdanie, którego nie rozumie trener albo test kolegi: **blokujące**; nazwa-kalka: ważne | |

## W. Wygląd na obrazie

Ocenia krytyk wizualny wyłącznie na wyrenderowanych slajdach i kontaktówce ([skladacz-talii](../.agents/skills/skladacz-talii/SKILL.md)). Talia, której nikt nie obejrzał jako obrazu, nie przechodzi bramki. Wzorce dobre i złe: [docs/wzorce/](wzorce/README.md).

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| W1 | W 2 sekundy wiadomo, gdzie patrzeć: jeden punkt skupienia i wyraźna hierarchia (wielki, średni, tekst) | |
| W2 | Nic się nie nakłada, nie wychodzi poza kadr i nie leży na ruchliwej części zdjęcia | kontaktówka |
| W3 | Kadr wykorzystuje przestrzeń: treść nie wisi w górnych 40% z pustym dołem, marginesy równe, elementy wyrównane | |
| W4 | Jeden język obrazu: prawdziwe zdjęcia z gradientem albo proste kształty; bez renderów 3D, clipartów i kart „jak z generatora” (karty z etykietą albo dymki na więcej niż trzech slajdach głównych) | kontaktówka |
| W5 | Akcent cyklu użyty zgodnie ze [stylem](styl-wizualny.md#akcent-cyklu-kreda-na-granacie): najwyżej jedna rama i jedna kursywa na kadr, siatka tylko pod model, liczbę albo mapę, kartka najwyżej raz na akt | |
| W6 | Czytelne na pół ekranu laptopa (zrzut 960×540): kontrast, wielkość, ilość tekstu | |

## T. Treść i przekaz

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| T1 | Zdanie „Po tym szkoleniu uczestnik…” jest zapisane, a każdy blok agendy i każdy slajd główny je wspiera; reszta idzie do appendixu | audyt (obecność) |
| T2 | Teza da się obalić i ma ćwiczenie, które ją sprawdza na sali | audyt (obecność) |
| T3 | Pierwsze 3–10 minut to demo na realnym zadaniu uczestnika, bez wstępu | |
| T4 | Jest blok „gdzie AI nie pomaga albo szkodzi” | audyt (obecność) |
| T5 | Najsilniejszy kontrargument i odpowiedź są w notatkach, powiedziane zanim zrobi to sala | audyt (obecność) |
| T6 | Kąt lidera: jak prowadzę ludzi, którzy używają AI | audyt (obecność) |
| T7 | Bohaterem jest osoba z sali (Chapter Leader, analityk, specjalista) i jej zwykłe zadanie, nie ekspert z nagłówków | |
| T8 | Spina cyklu jest widoczna: zadanie kotwica, reguła „Spróbuj z AI. Zostań, jeśli wygrywa”, powiązanie z modułem poprzednim i następnym | |
| T9 | Wędka: konspekt i one-pager mają sekcję „Dalej na własną rękę” z pozycjami z [biblioteki materiałów otwartych](materialy-otwarte.md) w pięciu kategoriach (oficjalne materiały dostawców, kursy i szkolenia, podcasty, wywiady i rozmowy, debaty), po polsku i po angielsku, każda z jednym zdaniem „po co”; brak polskiej pozycji jest nazwany wprost; szkolenie nie powiela tego, co te materiały robią dobrze | audyt |

## D. Dowody i źródła

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| D1 | Każde twierdzenie z liczbą albo nazwiskiem ma na slajdzie oznaczenie: badanie, badanie dostawcy, raport, doniesienie, dokumentacja albo własny pomiar | audyt, pptx |
| D2 | Każde źródło jest w `materialy/zrodla.md` z pełnym opisem, zastrzeżeniem „czego NIE mówi” i datą sprawdzenia | audyt |
| D3 | Fakty o narzędziach (funkcje, licencje, nazwy) sprawdzone najwyżej 30 dni przed edycją; data w konspekcie | audyt |
| D4 | Liczba z jednego źródła ma dopisek „jedno źródło”; badanie innego narzędzia, czasu lub grupy jest tak opisane | |
| D5 | Schemat zrobiony przez nas jest podpisany „schemat poglądowy”; wykres z publikacji tylko z prawem do użycia | |
| D7 | Każdy obraz spoza naszych schematów (zdjęcie, ilustracja, dzieło, podstawa mema, klip) ma wpis w `materialy/grafiki.yaml` modułu: autor, strona źródła, licencja z listy dozwolonych (bez NC, bez obrazów z generatorów), data sprawdzenia; CC BY i CC BY-SA mają podpis na slajdzie, a wszystkie obrazy w slajdzie „Autorzy grafik” w appendixie. Jedyny wyjątek: obraz z generatora pokazany jako wynik pracy z AI, który jest treścią opowieści (np. przymiarka tortu w animacji), wygenerowany przez trenera, z podpisem „obraz z generatora AI” na kadrze, wpisem w `grafiki.yaml` (licencja `generator-trenera`, narzędzie, prompt) i w „Autorach grafik”; nigdy jako ilustracja zastępująca zdjęcie (decyzja trenera z 15.12.2026) | grafiki |
| D6 | Pozycja w bibliotece materiałów otwartych jest bezpłatna albo wymaga tylko darmowej rejestracji, otwarta przez nas, z zastrzeżeniem i datą sprawdzenia nie starszą niż 90 dni przed edycją | audyt |

## S. Slajdy

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| S1 | Jedna myśl na slajd, wyrażona tytułem w jednym zdaniu (do 14 słów) albo jednym kadrem (liczba, obraz, pytanie); slajd do 45 słów, lista do 4 punktów | pptx |
| S2 | Tekst główny co najmniej 40 px w talii 1920×1080 (20 pt w PowerPoint 16:9); stopka i oznaczenia co najmniej 24 px (12 pt); nic nie wychodzi poza slajd | pptx |
| S3 | Budżet: około 1 slajd główny na 4 minuty (online 60 min = 12–15 slajdów) | audyt, pptx |
| S4 | Każdy slajd główny ma notatki prowadzącego: co mówię, ile to trwa, przejście | audyt, pptx |
| S5 | Szkolenie z narzędzia pokazuje to narzędzie (zrzuty, nagrania 30–90 s); demo na żywo najwyżej jedno, z nagraniem jako planem B | |
| S6 | Obietnicę i plan prowadzący mówi w pierwszej minucie (są w notatkach do okładki), okładka ich nie wypisuje; dwa zakończenia: jedno wezwanie do działania i klamra | |
| S7 | Slajd mówi o treści, nie o formie szkolenia: bez czasu trwania i bloków, numerów modułów i ćwiczeń, agendy, etykiet w rodzaju „Teza”, „Granica tezy”, „Jak to działa · 1 z 4”, „Co właśnie zobaczyliśmy”, zapowiedzi „Za 20 minut…”, „Dziś nauczysz się…”. Forma, czasy i przejścia są w notatkach prowadzącego. Slajd ćwiczenia pokazuje to, co uczestnik robi (kroki, pytanie, materiał), a czas pracy podaje prowadzący | audyt, pptx |
| S8 | Slajd wspiera narrację, nie zastępuje jej: pokazuje kadr, hasło, pytanie albo przykład, a wyjaśnienie, wniosek i definicję mówi prowadzący. Puenta pojawia się wtedy, gdy pada (odsłona na klik albo następny slajd), nie razem z pytaniem. Slajd główny bez tabeli ma do 30 słów (slajd ćwiczenia, oznaczony `data-rola="cwiczenie"`, do 45); zdania tłumaczące („To jest…”, „To jeden z powodów…”) idą do notatek | audyt |

## C. Ćwiczenia

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| C1 | Plik według [szablonu](../szablony/cwiczenie.md), bez miejsc „do uzupełnienia” | audyt |
| C2 | „Sprawdza cel” wskazuje istniejący cel z konspektu | ćw |
| C3 | Kryteria sukcesu, które uczestnik sprawdzi sam (lista do odhaczenia) | ćw |
| C4 | Czas realny (zakładaj dwa razy tyle, ile myślisz) i zgodny z blokiem agendy | ćw |
| C5 | Dane zielone: syntetyczne albo publiczne, nigdy dane klientów | ćw (sygnał) |
| C6 | Ćwiczenie przetestowane w narzędziu docelowym; klucz i data testu zapisane | ćw |
| C7 | Plan B: narzędzie nie działa, grupa nie zdąży, grupa jest mała | ćw |
| C8 | Pomiar: co zapisujemy (czas, wynik według kryteriów, z AI i bez AI) | ćw |

## U. Doświadczenie uczestnika

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| U1 | W pierwszej minucie wiem, co dostanę i ile to potrwa | |
| U2 | Wychodzę z jedną konkretną rzeczą do zrobienia w tym tygodniu | |
| U3 | Instrukcje są krokami, które da się wkleić do czatu spotkania (do 7 kroków, krok do 30 słów) | ćw |
| U4 | Język polski; angielskie słowo tylko, gdy jest w [słowniku](slownik.md), i wyjaśnione przy pierwszym użyciu | |
| U5 | Zmiana formy co najwyżej co 15 minut; żadnej ściany tekstu | |
| U6 | Czytelne online na pół ekranu laptopa; kolor nie jest jedynym nośnikiem informacji | |
| U7 | Bezpieczeństwo: nikt nie zostaje ośmieszony, wyniki grupy są zbiorcze albo anonimowe | |

## P. Doświadczenie prowadzącego

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| P1 | Inny trener poprowadzi szkolenie z samych materiałów (konspekt, notatki, ćwiczenia), bez pytania autora | |
| P2 | Agenda z czasami H:MM–H:MM jest ciągła i sumuje się do czasu modułu | audyt |
| P3 | Przygotowanie spisane: konta, dostępy, pliki, nagrania, test dzień wcześniej | |
| P4 | Każde ćwiczenie ma „na start”, „w trakcie”, „omówienie” | audyt |
| P5 | Ryzyka i plan B: narzędzie padło, pytanie spoza zakresu, sceptyk na sali | audyt (obecność) |
| P6 | Brak miejsc do uzupełnienia: [data], [X], [link], „do uzupełnienia”, ramki „do wstawienia” | audyt, pptx |
| P7 | Pomiar: ankieta przed i po, miara po 30 dniach, wiadomo, gdzie zapisać wynik | audyt (obecność) |

## J. Język i słownik

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| J1 | Konspekt ma sekcję „Pojęcia ze słownika”, linki do słownika działają, kolumna „Moduł” w słowniku zgadza się z materiałami | audyt, słownik |
| J2 | W słowniku nie ma numerów wersji modeli; uczymy kategorii, produkty podajemy jako przykłady z datą | słownik |
| J3 | Pełne zdania, zwięźle, bez żargonu konsultingowego i bez strzałek zamiast zdań | |

## R. Repozytorium

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| R1 | Struktura modułu zgodna z [README](../README.md#struktura-modułu) | audyt |
| R2 | Linki względne działają | audyt |
| R3 | Eksporty (HTML, PDF, notatki, pptx) są z tej samej wersji co źródło; „Historia edycji” w konspekcie opisuje zmianę | audyt (częściowo) |

## M. Materiał na pytanie

Dodane 2026-12-23 dla materiałów z [materialy/](../materialy/README.md), gdy sześć pierwszych stron wyglądało prawie tak samo, a większość kart źródeł powstała ze streszczeń. Obowiązują obok grup D, U (bez U5) i J3. Grupy A, N, S i P dotyczą prowadzonych szkoleń.

| ID | Kryterium | Skrypt |
| --- | --- | --- |
| M1 | Forma wynika z pytania i przeszkody czytelnika; karta mówi, dlaczego ta, i podaje odrzucone alternatywy | |
| M2 | Materiał różni się od ostatnich według [osi z rejestru](../.agents/skills/dobor-formy/references/osie.md); celowe powtórzenie ma powód w karcie | `porownaj.py` |
| M3 | Głębokość: przynajmniej jedno źródło kluczowe dla tezy przeczytano w całości, a pole `dostep` w każdej karcie mówi prawdę | |
| M4 | Główny przykład albo otwarcie pochodzi z karty, banku przykładów albo własnej próby; anegdota nie udaje dowodu | |
| M5 | Twierdzenia nie są mocniejsze niż źródło: liczba, grupa, narzędzie i rok się zgadzają. Fałszywa liczba: **blokujące** | |
| M6 | Ćwiczenie wykonano dosłownie według tekstu i działa. Nie działa: **blokujące** | |
| M7 | Najmocniejszy zarzut i sytuacja, w której rada nie działa, są w tekście | |
| M8 | Strona powstała z zaakceptowanego scenariusza, nie ma uwag dla trenera i działa na telefonie, w ciemnym wyglądzie i po rozpakowaniu ZIP | `sprawdz.js` (częściowo) |

## Jak raportować

Każdy raport skilla oceniającego (audytor, krytycy, weryfikator ćwiczeń) ma tę samą tabelę, żeby orkiestrator mógł je łączyć:

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| S1 | ważne | `slajdy/v2`, slajd 7 | Dwie myśli: tokeny i koszt | Koszt do notatek albo osobny slajd |

Wagi:

- **blokujące**: nie prowadzimy szkolenia, dopóki to nie jest poprawione (fałszywy fakt, brak planu B do dema na żywo, dane klientów w ćwiczeniu, agenda nie mieści się w czasie);
  Dla materiału z `materialy/`: nie oddajemy strony, dopóki tego nie poprawiono;
- **ważne**: szkolenie się odbędzie, ale straci na tym cel z „Po tym szkoleniu uczestnik…”;
- **drobne**: poprawka redakcyjna.

Grupy A i N oceniają całość, więc w kolumnie „Gdzie” wolno podać akt albo zakres slajdów.

Raporty zapisujemy w `moduly/NN-*/przeglady/RRRR-MM-DD-<skill>.md`, a dla materiałów w `materialy/NNN-*/przeglady/`. Nie poprawiamy materiałów w tym samym kroku, w którym je oceniamy: ocena i poprawka to osobne kroki (najczęściej osobni wykonawcy), żeby oceniający nie bronił własnej pracy.
