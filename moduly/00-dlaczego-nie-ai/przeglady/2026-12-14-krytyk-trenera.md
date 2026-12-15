# Krytyk trenera: 00. Dlaczego (nie) AI? (2026-12-14)

Werdykt: **poprowadzę po poprawkach**
Bilans czasu: plan 30 min, próba ok. 35 min (deficyt ok. 5 min, czyli ok. 10 min na 60)
Mówienie: łącznie ok. 19 min (z klipami, przy których sala tylko patrzy; bez klipów ok. 15 min), najdłuższy odcinek ok. 13 min (0:02–0:15, przerwany tylko jednym pytaniem na czacie przy slajdzie 6); bez pytania do sali najdłużej ok. 8 min (slajdy 7–11)

Zakres: pakiet `audyt.py --modul 00 --pakiet trener` (konspekt, talia v8 z notatkami, plan slajdów v8, ćwiczenie 1, źródła) i pliki, do których linkuje: `materialy/teksty-do-czatu.md`, `prompt-notatka-ze-spotkania.md`, `mail-cwiczeniowy.md`, `notatka-cwiczeniowa.md`, `nagranie-v5.md`, `sciaga-00.md`, `po-szkoleniu.md`, scenariusze trzech animacji, klipy MP4 w plikach projektu `szkolenia-ai/animacje/00-kick-off/`. Tempo mówienia 130 słów na minutę, 1–2 minuty na blok na przełączanie okien i czat.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Talia do prowadzenia | Konspekt: `slajdy/v8/` i wersja żywa w Claude (link) | Nie wiem, z czego prowadzić. W `prezentacja-v8.html` trzy klipy mają adres `/_blob/...`, więc lokalnie się nie odtworzą; wersja żywa to prywatny artefakt autora (czy trener zastępczy ma do niego dostęp?). Sekcja „Materiały” wskazuje jeszcze `slajdy/v6/`. Status v8: „do akceptacji trenera” |
| Trzy klipy MP4 | Konspekt: pliki projektu `szkolenia-ai/animacje/00-kick-off/` | Pliki są (93 s, 90 s, 85 s), ale to wersja 1. Notatki slajdów 5, 7, 13 każą mówić „według scenariusz.md”, a scenariusze są już wersją 2 na 45 s, której nikt nie wyrenderował. Brak instrukcji, jak puścić klip z dźwiękiem w udostępnianiu Teams, jeśli talia jest lokalna |
| Muzyka do ćwiczenia | Notatka slajdu 12: „kliknij znak w prawym dolnym rogu” | W HTML v8 nie widzę takiego przycisku; w plikach projektu jest `muzyka/cwiczenie-muzyka.mp4`, ale materiały go nie wskazują |
| Nagranie pokazu (v5) | Konspekt „Przygotowanie” i „Pytania otwarte” (oznaczone jako blokujące) | Nagrania nie ma. Talia v8 nie ma już slajdu pokazu, więc nie wiem, czy nagranie jest jeszcze potrzebne. Plan B ćwiczenia („zrzuty trzech odpowiedzi na mailu ćwiczeniowym”) opiera się na nim |
| Pięć ankiet Teams | Konspekt „Przygotowanie” (przed, Próba 1, Próba 3, „po który materiał”, po) | Ankiet „Próba 1” i „Próba 3” nie ma w przebiegu v8 (slajd 12 i teksty do czatu nie mają ankiet). Nie wiem, czy je przygotować |
| Ankieta piątkowa „wygrywa, remis, przegrywa” (miara sukcesu) | Notatka slajdu 17 | Brak linku, brak w „Pytaniach otwartych”, nie wiadomo, kto ją wysyła |
| Ankieta po 30 dniach | Konspekt „Pomiar” | Nie wiadomo, kto i kiedy ją wysyła |
| Link do zapisów na 01 | Pytania otwarte | Brak; jest wariant „link w wiadomości po spotkaniu” |
| Teksty do czatu | `materialy/teksty-do-czatu.md` | Blok „ćwiczenie” odsyła do ścieżek w repo (`materialy/prompt-notatka-ze-spotkania.md`, `notatka-cwiczeniowa.md`), których uczestnik nie otworzy; prompt i notatkę muszę sam wkleić z dwóch plików. Nagłówek pliku mówi „v5” |
| Materiał „bez zadania” | Notatka slajdu 12: „syntetyczna transkrypcja z materiałów” | Transkrypcji nie ma; jest krótka notatka ze spotkania (`notatka-cwiczeniowa.md`) i mail ćwiczeniowy. Nie wiem, co wkleić |
| Wiadomość po spotkaniu | Konspekt: ściąga PDF; konspekt (nagłówek): `po-szkoleniu.md` | Dwa różne handouty. Ściąga opisuje stare ćwiczenie (trzy próby, próba 2 w tej samej rozmowie) i nie ma karty „Cztery pytania” ani promptu do notatki; `po-szkoleniu.md` ma kartę, ale prompt podaje jako link do pliku `.md` |
| Konto Copilot Chat i test ćwiczenia | Konspekt, `cw-01` „Klucz” | Klucz bez testu w Copilot Chat (C6); czas prób niesprawdzony |
| Współprowadzący przy ponad 40 osobach, forma spotkania (zwykłe czy town hall) | Pytania otwarte | Nierozstrzygnięte |

## Próba generalna

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:02 | Ankieta „przed”, slajd 1 (tort), slajd 2 (pytanie na czacie) | 1,5 | −0,5 | Teksty do czatu każą zacząć od „Dzień dobry” i ankiety „przed” (30 s), notatka slajdu 1 każe zacząć od sceny „nie od powitania”; nie wiem, co pierwsze. Notatka slajdu 1 ma „Klik: zwykły tort, biszkopt, krem, »Sto lat«”, a slajd nie ma odsłony i pokazuje elegancki tort z napisem „Wymarzone urodziny!”. Slajd 2 pyta „jaki tort chcecie zjeść”, a notatka czeka na słowo „przeciętny”; z takiego pytania przyjdą „sernik” i „czekoladowy”. Obietnica i plan są w notatkach (S6 spełnione) |
| 0:02–0:06 | Blok 1: zamówienie (3), kubełki (4), animacja „Koszt próby” (5) | 3,6 (w tym klip 1,6) | +0,4 | Notatki mają minuty z v7 (8:30, 9:15, 10:00), niezgodne z agendą. Notatka slajdu 4 mówi „obrazy to rendery poglądowe” i zaraz „w v8 zamiast renderów kartka”: sprzeczność. Brak pytania do sali przez 4 min |
| 0:06–0:10 | Blok 2: mail w Teams (6), animacja „Przestrzeń odpowiedzi” (7), prompt do notatki (8) | 4,8 (w tym klip 1,5) | −0,8 | Slajd 6 ma pytanie na czacie (dobrze). Notatka slajdu 7: „Minuta 5:00–7:00”. Przy slajdzie 8 mam wkleić prompt na czat, ale nie ma go w tekstach do czatu |
| 0:10–0:14 | Blok 3: Riemann i Tao (9), cztery etapy (10), „Jedna rama. Trzy skale.” (11) | 4,9 | −0,9 | Notatka slajdu 9 to ok. 250 słów z czterema klikami i datami; dobra, ale nie mieści się w 2 min. Od slajdu 7 do 11 ok. 8 min bez pytania do sali (A2). Kontrargument mówię sam przy slajdzie 11 (dobrze) |
| 0:14–0:24 | Ćwiczenie (12) | 2,5 (instrukcja i omówienie) | −1,5 | Trzy różne wersje ćwiczenia (niżej, pozycja blokująca). Na slajdzie i w czacie są dwie próby bez ankiet w 10 min; w `cw-01` trzy próby i dwie ankiety w 13 min; one-pager obiecuje 14 min i dwie ankiety. Wpisanie czterech kubełków dla własnego zadania w 4 min, bez testu w narzędziu, jest optymistyczne (C4: zakładaj dwa razy tyle) |
| 0:24–0:27 | Animacja „Zostać czy odpuścić” (13), granica (14), karta na jutro (15) | 3,0 (w tym klip 1,4) | −0,6 | Pytanie do czatu przy klipie (dobrze). Notatki 13 i 14 mają to samo przejście „Na jutro dostajecie jedną kartę”, choć po 13 jest slajd 14. Karta: uczestnik wypełnia lukę na szkoleniu (A4 spełnione) |
| 0:27–0:30 | Wędka z ankietą (16), klamra, ankieta „po”, zapisy (17) | 3,0 | −1,0 | Osiem pozycji wędki w 90 s plus ankieta 30 s nie mieszczą się; ankieta „po” ma 3 pytania (ok. 1 min). Na pytania z sali nie ma czasu; notatki mówią, co z nimi zrobić (dobrze) |
| **Razem** | | **ok. 19** | **ok. −5** | Konspekt deklaruje 16 min mówienia i najdłuższy odcinek 11 min |

Wątek (A1, A6): z planu slajdów i notatek wiem, w którym akcie jestem; tort wraca w kulminacji (slajd 11) i w klamrze (slajd 17), przejścia są w każdej notatce. Brak miejsc na własną historię trenera: notatki są pisane pod autora (np. Riemann, Tao), a zastępca nie ma wskazówki, co może wstawić od siebie.

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| P1, C4, P7 | **blokujące** | slajd 12 i notatka; `teksty-do-czatu.md` blok 2; `cw-01-trzy-proby.md`; konspekt „Teza”, „Pomiar”, „Przygotowanie”, „Ćwiczenia”; one-pager „Jak to wygląda” | Ćwiczenie istnieje w trzech wersjach: (a) slajd i czat: dwie próby (jedno zdanie, nowa rozmowa z czterema kubełkami), bez ankiet, 10 min; (b) `cw-01`: trzy próby, dwie ankiety Teams, 13 min, omówienie „przy kadrze »Która wygrała częściej«”, którego nie ma w v8; (c) konspekt: 10 min w tabeli, ankiety „Próba 1” i „Próba 3” w minutach 13 i 19, a teza sprawdzana „na czacie”; one-pager: 14 min i dwie ankiety. Cel 1 i zdanie „Po tym szkoleniu…” mówią o trzech próbach. Nie wiem, ile prób prowadzić, czy przygotować ankiety i jak zmierzyć tezę, czyli sedno modułu | Wybrać jedną wersję i przepisać na nią `cw-01`, konspekt (cel 1, teza, pomiar, ankiety), one-pager, ściągę i blok czatu; w notatce slajdu 12 wskazać, jak zebrać wynik tezy (ankieta albo litery na czacie) |
| P2, A2 | ważne | agenda, notatki slajdów 1–17 | Próba z zegarem daje ok. 35 min na 30 (deficyt ok. 5 min, czyli ok. 10 na 60). Największe deficyty: ćwiczenie (−1,5), matematyka (−0,9), mail (−0,8), wędka z ankietą „po” (−1,0). Mówienie ok. 19 min przy limicie połowy (15 min) | Skrócić notatki slajdów 9 i 16 o połowę albo dać ćwiczeniu 12 min kosztem bloku 3; przeliczyć „Forma” w konspekcie |
| A2 | ważne | slajdy 7–11 | Ok. 8 min bez żadnego pytania do sali (od pytania przy slajdzie 6 do ćwiczenia) | Jedno pytanie zamknięte na czacie albo reakcja przy slajdzie 9 lub 11 (np. „Która rama jest u Was najsłabsza?”) |
| S4, P2 | ważne | notatki slajdów 1, 3, 4, 5, 7, 13, 14, 15, 16, 17 | Minuty w notatkach pochodzą z v7 i nie zgadzają się z agendą (slajd 3: 8:30, slajd 5: 10:00–11:30, slajd 7: 5:00–7:00, slajd 13: 24:00, karta w czacie „minuta 26”, ankieta „po” w konspekcie 0:28, w czacie 29). Prowadzę z zegarem, którego nie da się trzymać | Przepisać minuty w notatkach według agendy v8 |
| S4, S6 | ważne | slajd 1 (notatka), slajd 2 (notatka) | Slajd 1 nie ma odsłony, a notatka każe kliknąć do „zwykłego tortu ze »Sto lat«”; zdjęcie to elegancki tort, nie przeciętny. Slajd 2 pyta „jaki tort chcecie zjeść”, a notatka zakłada odpowiedzi „przeciętny”; most „Właśnie. Przeciętny.” nie zadziała. Do tego sprzeczność z tekstami do czatu: najpierw ankieta „przed” i „Dzień dobry” czy od razu scena | Zgrać notatkę z kadrem (albo dodać odsłonę) i ustalić jedno pytanie na slajdzie 2; w notatce slajdu 1 napisać, kiedy uruchomić ankietę „przed” |
| S5, P3 | ważne | slajdy 5, 7, 13; konspekt „Animacje” | Klipy w repo i w plikach projektu to wersja 1 (93, 90, 85 s); scenariusze, do których odsyłają notatki, to wersja 2 na 45 s, nierenderowana. W lokalnym `prezentacja-v8.html` klipy mają adres `/_blob` i się nie odtworzą; wersja żywa jest prywatnym artefaktem autora. Nie ma instrukcji, jak puścić klip z dźwiękiem w Teams | W notatkach nie odsyłać do scenariusza, tylko podać zdania do klipu, który leci; w konspekcie wskazać, z czego prowadzić (artefakt z dostępem dla zastępcy albo lokalne MP4 z plików projektu) i jak udostępnić dźwięk |
| P5 | ważne | konspekt „Ryzyka i plan B” | Plany na opóźnienie 5 i 10 min oraz na „pokaz na żywo” odnoszą się do slajdów v5–v6 (slajd z cytatem Tao, slajd z trzema prośbami, pokaz, próba 2), których w v8 nie ma. Przy spóźnieniu nie wiem, co wyciąć | Plan skrótów dla v8 z numerami slajdów (np. przy −5 min: slajd 10 jednym zdaniem, wędka jako link na czacie) |
| P5, C7, S5 | ważne | konspekt „Ryzyka” (Copilot Chat nie działa), `cw-01` „Plan B”, „Pytania otwarte” | Plan B dla osób bez Copilot Chat to „zrzuty trzech odpowiedzi na mailu ćwiczeniowym” z nagrania, którego nie ma; konspekt sam oznacza to jako blokujące. W v8 nie ma też żadnego pokazu narzędzia | Przygotować trzy zrzuty (albo krótki klip) dla wybranej wersji ćwiczenia i wpisać ścieżkę w notatkę slajdu 12; zdecydować, czy nagranie v5 jest jeszcze potrzebne |
| C6 | ważne | `cw-01` „Klucz” | Klucz napisany bez testu w Copilot Chat; nie wiadomo, czy na mailu ćwiczeniowym i notatce różnica między próbami jest widoczna i czy 4 min wystarczą | Próbne przejście w Copilot Chat bez licencji M365 Copilot, z datą i czasem |
| P3, P6 | ważne | `teksty-do-czatu.md` blok 2; notatki slajdów 8 i 12 | Blok czatu podaje uczestnikom ścieżki repo zamiast treści; promptu do notatki ze spotkania nie ma w żadnym bloku do wklejenia; notatka slajdu 12 mówi o „syntetycznej transkrypcji”, której nie ma | Wpisać pełny prompt i notatkę ćwiczeniową (albo transkrypcję) do tekstów do czatu jako osobne bloki |
| P3, A4 | ważne | konspekt „Przygotowanie” i nagłówek; `sciaga-00.md`; `po-szkoleniu.md` | Dwa handouty po spotkaniu. Ściąga (wysyłana według „Przygotowania”) uczy starego przebiegu i nie ma karty „Cztery pytania” ani promptu do notatki, czyli artefaktów na jutro; `po-szkoleniu.md` ma kartę, ale prompt jako link do pliku `.md` | Jeden handout zgodny z v8, z kartą i pełnym promptem; w „Przygotowaniu” jedna nazwa pliku |
| P7 | ważne | notatka slajdu 17, konspekt „Pomiar” | Miara sukcesu to piątkowa ankieta „wygrywa, remis, przegrywa”, ale nie ma jej linku, właściciela ani miejsca w „Pytaniach otwartych”; ankieta po 30 dniach też bez właściciela | Dopisać do „Pytań otwartych” i do wiadomości po spotkaniu |
| P1 | drobne | konspekt „Materiały”, „Status” | „Materiały” wskazują `slajdy/v6/`, nagłówek mówi o v8, a „Status” o akceptacji v8 | Ujednolicić na v8 |
| S4 | drobne | notatki slajdów 4, 5, 13 | Notatka 4: „Obrazy to rendery poglądowe” (nieaktualne w v8). Notatka 5: „trzecie przesłanie kick-offu” bez wyjaśnienia, jakie są pozostałe. Notatka 13: przejście do karty, choć następny jest slajd 14 | Usunąć zdanie o renderach, nazwać przesłania albo usunąć odwołanie, poprawić przejście |
| A6 | drobne | notatki slajdów 9–11 | Brak wskazówki, gdzie trener zastępczy może wstawić własną historię | Jedno zdanie w notatce slajdu 6 lub 11: „tu Twój przykład maila albo prośby” |
| P6 | drobne | `teksty-do-czatu.md` nagłówek | „kick-off 00, v5” | Zmienić na v8 |

Trudne momenty (5 z listy):

1. **Klip się nie odtwarza / narzędzie pada:** każdy slajd z animacją ma plan B słowami (dobrze). Pokazu narzędzia na żywo w v8 nie ma. Problem: lokalna talia w ogóle nie odtworzy klipów (pozycja S5, P3).
2. **Połowa sali bez Copilot Chat:** plan B opiera się na zrzutach, których nie ma (pozycja P5, C7).
3. **Opóźnienie o 10 minut:** plan opisuje slajdy v6, nie v8 (pozycja P5).
4. **Najsilniejszy kontrargument („szybciej zrobię sam”):** opisany w konspekcie i powiedziany przez prowadzącego przy slajdzie 11; reguła działa w obie strony. Wystarczy.
5. **Ekspert podważa Riemanna albo „Tao powiedział, że matematyka się skończyła”:** opisane w „Ryzykach” i w notatce slajdu 9 (status, zapowiedź, czego nie mówić). Wystarczy. Podobnie „U nas AI jest zakazane” i „AI zabierze pracę”: gotowe odpowiedzi bez obietnic.

## Pytania do autora

- Która wersja ćwiczenia obowiązuje: dwie próby bez ankiet (slajd v8) czy trzy próby z dwiema ankietami (`cw-01`, one-pager)? Jak mierzymy tezę?
- Z czego prowadzę: z artefaktu w Claude (czy dostanę dostęp?) czy z lokalnego HTML z MP4 w osobnym oknie? Który klip ma lecieć: v1 (90 s) czy v2 (45 s), skoro v2 nie istnieje?
- Czy nagranie pokazu v5 jest jeszcze potrzebne w v8, skoro nie ma slajdu pokazu?
- Co wysyłamy po spotkaniu: `sciaga-00.pdf` czy `po-szkoleniu.pdf`?
- Zwykłe spotkanie Teams czy town hall? Kto jest współprowadzącym przy ponad 40 osobach?
- Kto wysyła piątkową ankietę „wygrywa, remis, przegrywa” i ankietę po 30 dniach, i gdzie zapisać wynik?
- Gdzie jest przycisk muzyki do ćwiczenia z notatki slajdu 12?
