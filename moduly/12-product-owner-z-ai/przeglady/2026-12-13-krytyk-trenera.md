# Krytyk trenera: 12. Product Owner z AI (2026-12-13)

Werdykt: poprowadzę po poprawkach
Bilans czasu: plan 120 min, próba około 121 min (deficyt około 1 min; deficyty w ćwiczeniach 7 min, pokrywane buforami bloków kadrowych)

Podstawa: pakiet `audyt.py --modul 12 --pakiet trener` oraz pliki, do których linkuje (teksty do czatu, scenariusz nagrania, historyjka ćwiczeniowa, notatki klientów, ściąga, eksporty talii v1). Perspektywa: trener zastępczy, szkolenie jutro o 9:00 w Teams, autor niedostępny.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Talia do prowadzenia z odsłonami na klik | Konspekt, „Przygotowanie trenera”: artefakt Slides albo pptx pobrany z artefaktu; plan B: PDF | Artefakt jest prywatny (link w `slajdy/README.md` opisany jako „prywatny”), więc trener zastępczy go nie otworzy. W repo nie ma pptx. `prezentacja-v1.html` nie ma skryptu nawigacji (brak `<script>`), odsłony się nie klikają. Zostaje PDF, w którym puenty (slajdy 3, 5, 6, 10, 13, 16, 19) widać od razu |
| Konto Copilot Chat do pokazu i ćwiczeń | Konspekt, „Narzędzia i dostępy”; blok 1 tekstów do czatu (adres) | Nic poza tym, co trener ma sam; dostęp uczestników zakłada zaproszenie |
| Nagranie pokazu (60–90 s) | `materialy/nagranie-12.md` | Nagrania nie ma (pytanie otwarte, właściciel: autor). Nie wiadomo, gdzie miałoby leżeć |
| Test ćwiczeń 1 i 2 w Copilot Chat, klucz z datą | Klucze w ćwiczeniach i `historyjka-cwiczeniowa.md` | Testu nie było („do zrobienia przed pilotażem”); próbne przejście autora bez narzędzia. „Typowe dopiski AI” i odpowiedź na slajdzie 3 nie pochodzą z żadnej sesji z modelem |
| Ankieta „przed” z zaproszeniem | Konspekt, „Pomiar” i „Przygotowanie trenera” | Brak linku i formularza; blok 1 ma miejsce `[link do ankiety „przed”]`. Na jutro jej już nie wyślę, więc nie będzie pomiaru „przed” |
| Ankiety w spotkaniu: „Wynik ćwiczenia 1”, „Czy AI dobrze policzyło?”, „po” | Konspekt, „Przygotowanie trenera” (nazwy i pola) | Treść ankiety „po” wskazana tylko przez szablon rdzenia i dwa pytania modułowe; blok 5 ma miejsce `[link do ankiety „po”]`; brak linku do ankiety po 30 dniach |
| Pokoje dla par w Teams | Konspekt i ćwiczenie 1 („pokój na dwie pary”) | Brak opisu, jak czat i ankiety działają w pokojach (czy uczestnicy widzą blok 2 wklejony do czatu głównego, czy ankieta z głównego spotkania jest widoczna w pokoju) |
| Teksty do czatu | `materialy/teksty-do-czatu.md` | Blok 3 nie zawiera 12 notatek, tylko `[link do notatek-klientow albo wklej tekst z pliku]`, choć notatki slajdu 12 i ćwiczenie 2 mówią, że blok ma „pełny tekst 12 notatek”. Link do pliku w repo nic uczestnikom nie da. Blok 6 nie ma linku do „How I use LLMs” ani polskiego panelu ze slajdu 18 i konspektu |
| Zgoda na własny backlog w ćwiczeniu 3 | Konspekt: zapytać organizatora tydzień przed | Na jutro bez odpowiedzi; jest historyjka zapasowa, więc ćwiczenie się odbędzie |
| Ściąga do wysłania po szkoleniu | `materialy/sciaga-12.md` | Kompletna |

## Próba generalna

Czas mówienia z notatek: około 80–120 słów na slajd, czyli poniżej minuty czystego mówienia na slajd; resztę czasu zajmują pytania do sali, czat, pokoje i ankiety. Do każdego bloku doliczam 1–2 min na przełączanie okien.

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:06 | Pokaz: jedno zdanie, wersja z AI | 3 + nagranie 1,5 + czat 1 | 0 | Bez nagrania: pokaz na żywo i udostępnianie okna; nie wiem, co zrobić, gdy Copilot nic nie dopisze (patrz B1) |
| 0:06–0:12 | Teza, testowalne kryterium | 3,5 + pytanie do sali 1 | +1,5 | Odwołanie do „programu, który sprawdził dowód” z kick-offu bez nazwy i wyjaśnienia (drobne) |
| 0:12–0:18 | Prośba w czterech częściach | 2 + przejście 1 | +3 | Zapas, dobrze, bo ćwiczenie 1 go potrzebuje |
| 0:18–0:48 | Ćwiczenie 1 z omówieniem | 23 min zegara ćwiczenia + 7 omówienia | −4 | Otwieranie i zamykanie pokojów, przekazanie X i Y online, odkrycie, która wersja była z AI, liczenie średnich na żywo: niczego z tego nie ma w zegarze |
| 0:48–0:58 | Kontrargument, badanie | 3 + czat 2 | +5 | Agenda nazywa ten blok „kadr z wynikiem”, a slajd z wynikiem jest w notatkach w 0:41–0:48 |
| 0:58–1:23 | Ćwiczenie 2 z omówieniem | 18 + 7 | −1 | Uczestnicy muszą dostać 12 notatek w czacie; trener sam składa blok 3 |
| 1:23–1:40 | Ćwiczenie 3 | 2 + 12 + 3 | −2 | Otwarcie własnego backlogu i usuwanie nazw klientów zajmie więcej niż w przejściu autora na historyjce zapasowej |
| 1:40–1:50 | Granica, kąt lidera | 2 + czat 3 | +3 | |
| 1:50–2:00 | Zadanie kotwica, ankieta „po”, wędka, klamra | 3 + ankieta 2 | +2 | Ankieta „po” bez linku |

Suma deficytów: 7 min na 120 (3,5 min na 60), poniżej progu z instrukcji. Bilans całości: około +1 min po wykorzystaniu buforów z bloków kadrowych.

## Trudne momenty

| Sytuacja | Co mówią materiały | Ocena |
| --- | --- | --- |
| Narzędzie nie działa w trakcie pokazu | Nagranie, potem pokaz na żywo, potem sam slajd | Łańcuch opisany, ale pierwszego ogniwa (nagrania) nie ma, a ostatnie (slajd) pokazuje odpowiedź, której nikt nie wygenerował |
| Najsilniejszy kontrargument („wygląda kompletnie, więc nikt nie pyta”) | Slajd 10, powiedziany pierwszy, z odpowiedzią i regułą cyklu | Dobrze przygotowane |
| „Badanie było na innych modelach” | Slajd 11: zastrzeżenia do powiedzenia na głos, „dlatego mierzymy na sali” | Dobrze przygotowane |
| „Czy wolno mi wkleić dane klienta?” | Zasada danych na dziś, historyjka zapasowa, przypomnienie bez wskazywania osoby | Wystarczy na jutro; decyzja firmy w pytaniach otwartych |
| Wynik inny niż w kluczu (Copilot nic nie dopisuje) | Ryzyko w konspekcie: „to też wynik, granica się przesuwa” | Opisane dla ćwiczenia 1; brak wersji dla pokazu otwierającego i klamry (slajd 19 mówi o „limicie trzech wymian z pokazu”) |
| Część uczestników bez dostępu do Copilot Chat | Plan B tylko dla awarii całego narzędzia | Brak wariantu „część grupy bez dostępu” w ćwiczeniach 2 i 3 (w ćwiczeniu 1 wystarczy, że osoba z dostępem jest B, ale tego nie napisano) |
| Cisza na czacie | Brak | Moduł ma sześć pytań do czatu; brak zamiennika (pytanie zamknięte, reakcja, ankieta) |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| C6 | blokujące | `materialy/nagranie-12.md`, slajd 3 `wersja-ai`, klucze ćwiczeń 1 i 2, slajd 19 | Nikt nie uruchomił ani pokazu, ani ćwiczeń 1 i 2 w Copilot Chat. Slajd 3 pokazuje „skrót typowej odpowiedzi” z wymyślonym limitem wymian, który nie pochodzi z żadnej sesji z modelem, a notatki mówią „model dopisał regułę”. Jeśli pokaz na żywo nic nie dopisze, haczyk pierwszych 6 minut i klamra na slajdzie 19 nie mają podstawy, a trener nie ma na to zdania. Konspekt sam podaje status „gotowa do pilotażu po nagraniu pokazu i teście ćwiczeń” | Nagrać pokaz według scenariusza, zapisać faktyczny dopisek i datę, zaktualizować slajd 3, slajd 19 i klucze; do czasu testu podpisać slajd 3 jako przykład, nie wynik modelu, i dopisać w notatkach, co mówię, gdy model nic nie dopisał |
| P4 | ważne | `cwiczenia/cw-01-historyjka-z-ai.md`, slajd 7 | Ślepa próba nie ma kroku odkrycia: druga para po zapisaniu pytań do X i Y nie wie, która wersja była z AI, a ankieta pyta o „pytania do wersji z AI”. Nie wiadomo, która para wpisuje które liczby. Do tego para zaznacza dopiski AI checklistą (krok 3) przed przekazaniem wersji (krok 4), więc zaznaczenia zdradzają, która wersja jest z AI | Dopisać: przekazujemy czyste wersje bez zaznaczeń; po 5 minutach para autorów mówi, która była z AI; ankietę wypełnia para autorów (pytania otrzymane do A i do B oraz własne dopiski) |
| P3 | ważne | Konspekt, „Przygotowanie trenera”; ćwiczenie 1 | Mechanika Teams w ćwiczeniu 1 nie jest opisana: czy blok 2 z czatu głównego jest widoczny w pokoju, jak dwie pary przekazują sobie X i Y (czat pokoju, wspólny plik), czy ankieta „Wynik ćwiczenia 1” działa w pokojach, jak w 1–2 minuty policzyć średnie i „w ilu parach teza przetrwała” do slajdu 9. Zegar ćwiczenia (23 min) nie ma czasu na otwieranie i zamykanie pokojów | Dodać do przebiegu: blok 2 jako ogłoszenie do wszystkich pokojów albo link do pliku; sposób wymiany; ankieta po powrocie z pokojów; prosty arkusz do liczenia; próba techniczna dzień wcześniej z tymi krokami |
| P3 | ważne | `slajdy/README.md`, konspekt „Z czego prezentujesz” | Główna droga prowadzenia (artefakt Slides) jest prywatna dla autora; pptx nie ma w repo; HTML nie ma nawigacji ani odsłon. Trener zastępczy zostaje z PDF, w którym puenty na siedmiu slajdach widać przed pytaniem do sali | Udostępnić artefakt prowadzącym albo dodać do `slajdy/v1/` pptx z odsłonami; w konspekcie napisać, co robi trener bez dostępu do artefaktu |
| P6 | ważne | `materialy/teksty-do-czatu.md`, blok 3 | Blok 3 nie ma tekstu 12 notatek, tylko miejsce do uzupełnienia, a notatki slajdu 12 i ćwiczenie 2 obiecują pełny tekst; link do pliku w repo uczestnicy nie otworzą | Wkleić do bloku 3 pełny tekst 12 notatek bez klucza |
| P7, P6 | ważne | Teksty do czatu, bloki 1 i 5; konspekt „Pomiar” i „Pytania otwarte” | Brak linków do ankiet „przed”, „po” i po 30 dniach. Ankiety „przed” nie da się wysłać z zaproszeniem, więc nie ma pomiaru „przed”; nie wiadomo, gdzie zapisać wynik po 30 dniach | Przygotować formularze (rdzeń z szablonu i pytania modułowe), wpisać linki; do tego czasu w konspekcie zdanie: ankieta „przed” w minucie 0 w spotkaniu |
| S5 | ważne | `materialy/nagranie-12.md` | Brak nagrania pokazu; bez niego pierwszy blok to demo na żywo zaraz po starcie, na koncie, którego nikt nie testował | Część poprawki B1: nagranie w repo albo na wskazanym dysku, z linkiem w konspekcie |
| P2 | drobne | Konspekt, agenda, wiersz 0:48–0:58 | Agenda podaje „kadr z wynikiem” w bloku 0:48–0:58, a notatki i ćwiczenie 1 umieszczają slajd 9 w 0:41–0:48 | Usunąć „kadr z wynikiem” z opisu bloku 0:48–0:58 |
| P5 | drobne | Konspekt, „Ryzyka i plan B” | Brak wariantu „część uczestników bez dostępu do Copilot Chat” w ćwiczeniach 2 i 3; w ćwiczeniu 1 brak zdania, że osoba z dostępem jest B | Dopisać: praca w parach przy jednym ekranie, osoba z dostępem prowadzi |
| P5 | drobne | Notatki slajdów 2, 10, 15 i ćwiczeń | Sześć pytań do czatu bez zamiennika na ciszę | Przy pierwszym pytaniu zamiennik: reakcja w Teams albo pytanie tak, nie |
| P1 | drobne | Notatki slajdu 5 `lean-po` | „Program, który sprawdził dowód” z kick-offu bez nazwy (Lean) i bez jednego zdania kontekstu; trener, który nie prowadził modułu 00, nie zrozumie odwołania | Dopisać nazwę i pół zdania wyjaśnienia albo odesłanie do modułu 00 |
| P4 | drobne | Ćwiczenie 1, wariant trójki | Trzecia osoba w trójce zna obie wersje, więc jej pytania nie są ślepe, a wynik idzie do tej samej ankiety | Oznaczać wynik trójki „bez ślepej próby”, jak w planie B |
| P6 | drobne | Teksty do czatu, blok 6 | Brak linku do „How I use LLMs” i do polskiego panelu, które są na slajdzie 18 i w konspekcie | Dopisać dwa linki |

## Pytania do autora

- Czy Copilot Chat na koncie bez licencji Microsoft 365 Copilot w ogóle dopisuje kryteria bez podstawy przy prośbie z pokazu? Co mam powiedzieć na otwarciu i przy klamrze, jeśli nie dopisze?
- Kto w ćwiczeniu 1 wypełnia ankietę „Wynik ćwiczenia 1”: para autorów czy para zadająca pytania? Kiedy druga para dowiaduje się, która wersja była z AI?
- Czy mogę dostać dostęp do artefaktu Slides albo pptx z odsłonami?
- Czy ankiety „przed”, „po” i po 30 dniach istnieją i gdzie zapisywać ich wyniki?
- Czy organizator potwierdził, że uczestnicy mogą użyć pozycji z własnego backlogu po usunięciu nazw klientów?
- Czy próba techniczna pokojów w Teams (czat, ankieta w pokoju, wymiana wersji) była robiona?
