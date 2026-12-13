# Krytyk trenera: 12. Product Owner z AI (2026-12-13, runda 2)

Werdykt: poprowadzę po poprawkach (bez pozycji blokujących; jutro poprowadzę z PDF i pokazem na żywo, ale pomiar tezy w ćwiczeniu 1 jest zagrożony)
Bilans czasu: plan 120 min, próba około 119 min (bufor około 1 min; deficyty w ćwiczeniach około 6 min, pokrywane buforami bloków kadrowych)

Podstawa: pakiet `audyt.py --modul 12 --pakiet trener` oraz pliki, do których linkuje (teksty do czatu, klucze trenera, scenariusz nagrania, historyjka ćwiczeniowa, ściąga, eksporty talii v1, źródło talii). Perspektywa: trener zastępczy, szkolenie jutro o 9:00 w Teams, autor niedostępny. Raport oceniający, materiałów nie zmieniałem.

## Co się zmieniło od rundy 1

| Uwaga z rundy 1 | Stan teraz |
| --- | --- |
| C6 blokujące: slajd 3 jako wynik modelu, brak zdania, gdy model nic nie dopisze | Częściowo usunięte: slajd 3 ma podpis „przykład odpowiedzi; na żywo pokaż swoją”, notatki mówią, co powiedzieć, gdy model nic nie dopisał; przykład w kluczu oznaczony jako napisany przez autora. Testu w Copilot Chat i nagrania dalej nie ma (niżej jako ważne) |
| P4: brak kroku odkrycia, zaznaczenia zdradzają wersję | Usunięte: krok 5 „Odsłona”, „nic nie zaznaczajcie”, ankietę wypełnia osoba B |
| P3: mechanika Teams w ćwiczeniu 1 | W większości usunięte: blok 2 do skopiowania przed pokojem, wymiana w czacie pokoju, ogłoszenia do pokojów, Forms działa w pokoju, plan B bez pokojów |
| P3: talia prywatna, brak pptx, HTML bez odsłon | Bez zmian w plikach; konspekt opisuje prośbę o dostęp i obejście w PDF |
| P6: blok 3 bez 12 notatek | Usunięte |
| P7, P6: linki do ankiet | Bez zmian (miejsca `[link…]`), sprawa dopisana do pytań otwartych cyklu |
| P2: „kadr z wynikiem” w bloku 0:48–0:58 | Bez zmian |
| P5: część osób bez dostępu, cisza na czacie | Usunięte (wiersze w „Ryzyka i plan B”, plan B ćwiczenia 1) |
| P1: odwołanie do programu z kick-offu | Usunięte (notatki slajdu 5) |
| P4: trójka bez ślepej próby | Usunięte (trzecia osoba nie widzi pracy pary) |
| P6: blok 6 bez linków | Usunięte |

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Talia z odsłonami na klik | Konspekt, „Przygotowanie trenera”, „Z czego prezentujesz” | Artefakt prywatny, prośba o dostęp „najpóźniej dwa dni przed”, więc na jutro go nie mam. W `slajdy/v1/` nie ma pptx; `prezentacja-v1.html` nie ma skryptu (0 znaczników `<script>`, 13 elementów `fragment` widocznych od razu); PDF ma 24 strony, każda odsłona widoczna od razu |
| Konto Copilot Chat | Konspekt, „Narzędzia i dostępy”; blok 1 (adres) | Nic |
| Nagranie pokazu | `materialy/nagranie-12.md` | Nagrania nie ma; zostaje pokaz na żywo, a gdy zawiedzie, slajd oznaczony jako przykład |
| Test ćwiczeń 1 i 2 w Copilot Chat | Klucze w ćwiczeniach, `klucze-trenera.md` | Testu nie było; klucz ćwiczenia 2 sprawdzony ręcznie (zgadza się z notatkami), klucz ćwiczenia 1 bez testu w narzędziu |
| Ankieta „przed” | Konspekt, „Pomiar”; blok 1 | Nie wyślę z zaproszeniem dzień wcześniej; blok 1 ma `[link do ankiety „przed”]`; mogę ją założyć z `szablony/ankieta-przed-po.md` i dać w minucie 0, ale notatki slajdu 1 zakładają, że „poszła z zaproszeniem” |
| Ankieta „Wynik ćwiczenia 1” (Forms, trzy pola liczbowe) | Ćwiczenie 1, „Przygotowanie” | Muszę założyć sam; blok 2 ma `[link…]`. Nagłówek tekstów do czatu mówi, że bez linków „ankiety robimy w spotkaniu Teams”, a ta ankieta jest wypełniana w pokojach, gdzie ankieta ze spotkania nie zadziała |
| Ankiety „Czy AI dobrze policzyło?” i „po”, po 30 dniach | Konspekt, „Przygotowanie trenera” i „Pomiar” | Bloki 3 i 5 mają `[link…]`; wiem, co w nich ma być; gdzie zapisać wynik: „Historia edycji” i `docs/pomiar-skutecznosci.md` |
| Pokoje dla par w Teams, przypisane wcześniej | Ćwiczenie 1, „Przygotowanie” | Potrzebuję listy uczestników od organizatora; poza tym opisane |
| Teksty do czatu | `materialy/teksty-do-czatu.md` | Kompletne poza linkami do ankiet |
| Zgoda na własny backlog (ćwiczenie 3) | Konspekt, pytania otwarte; ćwiczenie 3 | Brak potwierdzenia; materiały nie są zgodne co do tego, co wtedy mówię (uwaga niżej) |
| Ściąga, klucze | `sciaga-12.md`, `klucze-trenera.md` | Kompletne |

## Próba generalna

Notatki mają 70–150 słów na slajd, czyli około minuty mówienia na slajd przy 130 słowach na minutę; resztę zajmują czat, pokoje i ankiety. Do bloku doliczam 1–2 min przełączania okien.

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:06 | Okładka, jedno zdanie, wersja z AI | 2,5 + pokaz na żywo 2,5 + czat 1 | −0,5 | Bez nagrania pokaz na żywo zaraz po starcie; z PDF „Nikt o to nie prosił” i podświetlenie widać przed pytaniem „Wygląda dobrze?” |
| 0:06–0:12 | Teza, testowalne kryterium | 1,7 + pytanie do sali 1 + przejścia 1 | +2 | Odwołanie do kick-offu teraz wyjaśnione |
| 0:12–0:18 | Prośba w czterech częściach | 1 + omówienie szablonu 1,5 + przejście 0,5 | +3 | |
| 0:18–0:48 | Ćwiczenie 1 z omówieniem | 23 zegara + 7 omówienia + 1–2 na pokoje i Forms | −3 | 2 min na przepisanie odpowiedzi AI „zwykłym tekstem” i wymianę oraz 4 min na odsłonę i checklistę dwóch wersji są ciasne; niejasne, co zrobić z listą pytań otwartych w wersji z AI (uwaga niżej) |
| 0:48–0:58 | Kontrargument, badanie | 1,6 + czat 2 + zastrzeżenia 1 | +4 | Agenda dalej podaje „kadr z wynikiem” w tym bloku |
| 0:58–1:23 | Ćwiczenie 2 z omówieniem | 2 + 15 + 1 + 7 | −1 | Blok 3 ma teraz pełne notatki |
| 1:23–1:40 | Ćwiczenie 3 | 2 + 12 + 3 | −2 | Szukanie pozycji we własnym backlogu i usuwanie nazw; niejasne, czy domyślnie historyjka zapasowa |
| 1:40–1:50 | Granica, kąt lidera | 1,4 + dwa pytania do czatu 4 | +3 | Z PDF odpowiedź „Jaki problem chcesz rozwiązać?” widać przed pytaniem „Co robisz?” |
| 1:50–2:00 | Zadanie kotwica, ankieta „po”, wędka, klamra | 2,2 + ankieta 2 + wklejenie linków 1 | +3 | Klamra odwołuje się do „terminu czternastu dni z pokazu” |

Suma deficytów: około 6,5 min na 120 (3,25 min na 60), poniżej progu. Bilans całości: około +1 min po wykorzystaniu buforów z bloków kadrowych.

## Trudne momenty

| Sytuacja | Co mówią materiały | Ocena |
| --- | --- | --- |
| Narzędzie nie działa w trakcie pokazu | Nagranie, pokaz na żywo, slajd oznaczony jako przykład; zdanie, gdy model nic nie dopisze | Łańcuch spójny i uczciwy; brak pierwszego ogniwa (nagrania) |
| Wynik inny niż w kluczu (Copilot nic nie dopisuje) | Notatki slajdu 3 i wiersz w „Ryzyka i plan B” | Dobrze przygotowane; jedyna luka: klamra na slajdzie 19 zakłada termin 14 dni |
| „Badanie było na innych modelach” | Slajd 11, zastrzeżenia do powiedzenia na głos | Dobrze przygotowane |
| „Czy wolno mi wkleić dane klienta?” | Zasada danych na dziś, historyjka zapasowa, przypomnienie bez wskazywania osoby | Wystarczy, ale ćwiczenie 3 i teksty do czatu różnią się co do domyślnej historyjki |
| Część uczestników bez dostępu do Copilot Chat | Plan B ćwiczenia 1, wiersz w konspekcie dla ćwiczeń 2 i 3 | Dobrze przygotowane |
| Cisza na czacie | Wiersz w „Ryzyka i plan B” | Dobrze przygotowane |
| Start opóźniony o 10 minut | Wiersz w „Ryzyka i plan B” | Dobrze przygotowane |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| C6, S5 | ważne | `materialy/nagranie-12.md`, klucze ćwiczeń 1 i 2, konspekt „Status” | Nadal nikt nie uruchomił pokazu ani ćwiczeń 1 i 2 w Copilot Chat i nie ma nagrania. Plan B jest teraz uczciwy (slajd 3 oznaczony jako przykład, zdanie na brak dopisku), więc jutro poprowadzę, ale pierwsze 6 minut to demo na żywo bez nagrania, a sam konspekt mówi „gotowa do pilotażu po nagraniu pokazu i teście ćwiczeń” | Nagrać pokaz, zapisać faktyczny dopisek i datę; test ćwiczeń 1 i 2 w Copilot Chat z datą w kluczu |
| P4 | ważne | Ćwiczenie 1, krok 3 i „Ślepa próba”; blok 2; szablon prośby | Szablon każe AI dodać „na końcu listę pytań otwartych” i „zaznaczyć każde założenie”; osoba A tego nie robi. Instrukcja „zwykły tekst w tym samym układzie” mówi tylko o nagłówkach i pogrubieniach, nie o liście pytań i założeniach. Jeśli zostaną, druga para od razu wie, która wersja jest z AI, a pytania otwarte w wersji z AI pokrywają się z pytaniami, które druga para ma liczyć. Do tego wersja z AI jest zwykle dłuższa. Nie wiem, co odpowiedzieć parze, która o to zapyta, a od tego zależy test tezy | Dopisać w kroku 3: do X i Y idą tylko kryteria i przypadki brzegowe; pytania otwarte i oznaczenia założeń z wersji z AI zostają u pary do odsłony (albo osoba A też dopisuje pytania otwarte); powiedzieć to na start |
| P3, P7 | ważne | Teksty do czatu, bloki 1, 2, 3, 5 i nagłówek; ćwiczenie 1 „Przygotowanie”; notatki slajdu 1 | Pięć miejsc `[link…]`. Plan B z nagłówka („ankiety w spotkaniu Teams”) nie działa dla ankiety „Wynik ćwiczenia 1”, którą osoba B wypełnia w pokoju (minuty 21–23); bez linku do Forms wyniki zbiorę dopiero po zamknięciu pokojów, kosztem omówienia. Ankiety „przed” trener zastępczy nie wyśle z zaproszeniem, a notatki slajdu 1 zakładają, że poszła | Założyć formularze z `szablony/ankieta-przed-po.md` i wpisać linki; w nagłówku tekstów do czatu: ankieta ćwiczenia 1 tylko w Forms; w notatkach slajdu 1 wariant „ankieta »przed« w minucie 0” |
| P3, S8 | ważne | `slajdy/README.md`, konspekt „Z czego prezentujesz”, `slajdy/v1/` | Bez zmian od rundy 1: artefakt prywatny, brak pptx, HTML bez nawigacji. Na jutro zostaje PDF, w którym 13 odsłon widać od razu; obejście „najpierw zadaj pytanie, potem przełącz slajd” nie działa na slajdach 3, 5, 10 i 16, gdzie pytanie i puenta są na tym samym slajdzie (hak pokazu traci puentę „Nikt o to nie prosił”) | Dodać do `slajdy/v1/` pptx z odsłonami albo PDF z osobną stroną na każdą odsłonę; albo HTML z nawigacją |
| P1, C5 | ważne | Ćwiczenie 3 („Potrzebne”, „Pytania otwarte”), konspekt „Pytania otwarte” wobec bloku 4, slajdu 14 i jego notatek, zaproszenia | Ćwiczenie i konspekt: domyślnie historyjka zapasowa, dopóki organizator nie potwierdzi zasad danych. Blok 4, slajd 14 i notatki: najpierw własny backlog, zapasowa dla tych, którzy nie mogą; zaproszenie prosi o pozycję z backlogu. Bez potwierdzenia organizatora nie wiem, którą wersję powiedzieć, a to sprawa danych | Jedno zdanie w notatkach slajdu 14 i w bloku 4 na oba przypadki: bez potwierdzenia wszyscy pracują na historyjce zapasowej, własna pozycja po szkoleniu |
| P2 | drobne | Konspekt, agenda, wiersz 0:48–0:58 | Nadal „kadr z wynikiem”, choć slajd 9 jest w 0:41–0:48 | Usunąć „kadr z wynikiem” z opisu bloku |
| C4 | drobne | Ćwiczenie 1 „W trakcie” i „Zamknięcie pokojów” wobec notatek slajdu 7 | Dwa zegary: ogłoszenia liczone od otwarcia pokojów („po 19 Ankieta”), notatki slajdu 7 od początku ćwiczenia („21–23 ankieta”); „po 21 minutach ćwiczenia zamknij pokoje” można odczytać jako zamknięcie na początku ankiety. „Licznik czasu na ekranie” nie jest widoczny w pokojach | Jeden zegar w obu miejscach (np. od początku ćwiczenia) i „zamknij pokoje w minucie 23”; licznik zastąpić ogłoszeniami |
| S6 | drobne | Notatki slajdu 19 | „Termin czternastu dni z pokazu” zakłada dopisek ze slajdu przykładowego; po pokazie na żywo z innym dopiskiem albo bez dopisku zdanie nie pasuje | Wariant: „to, co AI dopisało w pokazie” albo zdanie na przypadek bez dopisku |

## Pytania do autora

- Czy w ćwiczeniu 1 pytania otwarte i zaznaczone założenia z wersji z AI idą do drugiej pary, czy zostają do odsłony?
- Czy mogę dostać artefakt Slides albo pptx z odsłonami przed jutrem?
- Czy organizator potwierdził, że uczestnicy mogą użyć pozycji z własnego backlogu? Jeśli nie, czy wszyscy pracują na historyjce zapasowej?
- Kto zakłada formularze ankiet i czy ankieta „przed” w ogóle wyszła z zaproszeniem?
- Czy test w Copilot Chat bez licencji Microsoft 365 Copilot był zrobiony po rundzie 1?
