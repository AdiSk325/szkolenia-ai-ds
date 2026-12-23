# 04. Skille i agenci bez kodu

Konspekt trenera. Prezentacja v2 (opowieść o przepisie babci, trzy animacje): [PDF](slajdy/v2/prezentacja-v2.pdf), [notatki prowadzącego](slajdy/v2/notatki-prowadzacego-v2.md), wersja żywa https://claude.ai/artifact/38BRk85xLhBkXMNvewt17y. Materiał dla uczestnika po szkoleniu: [po-szkoleniu.md](materialy/po-szkoleniu.md) ([PDF](materialy/po-szkoleniu.pdf)). Poprzednia wersja: [v1](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/04-skille-i-agenci-bez-kodu/slajdy/v1). To szkolenie jest podstawą budowania skilli w cyklu: moduł 07 (twórcy, w kodzie) zakłada, że uczestnik zna kartę skilla, plik SKILL.md i test na pięciu przypadkach z tego modułu. Żywym przykładem są skille, którymi powstał ten cykl ([.agents/skills/](../../.agents/skills/)).

| | |
| --- | --- |
| Poziom | 2 Praca z AI |
| Ścieżki | A, B, C, D, E (wspólny rdzeń) |
| Czas | 120 min |
| Forma | warsztat online w Teams z pracą indywidualną i w parach (pokoje) albo stacjonarnie przy komputerach |
| Liczba osób | 6–16 |
| Wymagania wstępne | 03 (prośba w czterech częściach, instrukcja stała), zalecane 00 |
| Narzędzia i dostępy | Copilot Chat na koncie firmowym (wystarczy bez licencji Microsoft 365 Copilot); Teams z pokojami i ankietami; opcjonalnie Agent Builder w Copilot Chat, jeśli administrator go włączył |
| Status | wersja alternatywna v2 do akceptacji trenera (13.12.2026); v1 zostaje jako wersja zapasowa; przed pilotażem test w narzędziu i pytania otwarte |
| Fakty o narzędziach sprawdzone | 2026-12-13 (źródła w [materialy/zrodla.md](materialy/zrodla.md)); narzędzia zmieniają się co kwartał: powtórzyć przed każdą edycją |

## Po tym szkoleniu uczestnik…

…ma swój pierwszy skill zapisany jako plik SKILL.md: dla wspólnego zadania sprawdzony na pięciu przypadkach testowych w porównaniu z jednozdaniowym promptem, a dla własnego zadania kotwicy sprawdzony przez drugą osobę bez pytań do autora; wie, na którym szczeblu drabiny (prompt, instrukcja, skill, agent, automatyzacja) zatrzymać się przy danym zadaniu i czego agent nie robi bez człowieka.

## Teza do obalenia

„Skill (opis, kroki, forma, zasady, przykład) przechodzi więcej przypadków testowych niż jednozdaniowy prompt do tego samego zadania.” Sprawdzamy w ćwiczeniu 2: każdy uruchamia te same pięć notatek ze spotkań (dane wymyślone) raz z promptem, który też prosi o tabelę, „Zrób z tej notatki tabelę zadań: Zadanie, Kto, Do kiedy.”, raz ze swoim skillem, i liczy, ile wyników spełnia trzy kryteria. Teza przetrwa, jeśli u większości osób skill ma więcej zaliczonych przypadków. Jeśli nie, mówimy to na głos: przy prostym zadaniu prompt wystarcza, a skill to koszt bez zysku. Druga miara (ćwiczenie 3): ile skilli druga osoba uruchomiła bez pytania autora.

## Bohater i jego poniedziałek

Osoba, która po module 03 ma działającą prośbę i trzeci raz w miesiącu wkleja ją do nowej rozmowy, za każdym razem trochę inaczej. Koleżanka prosi: „podeślij mi ten swój prompt”, a on wysyła zdanie, które bez jego komentarza nie działa. Po szkoleniu ma plik, który działa u koleżanki bez komentarza.

## Cele

Uczestnik potrafi:

1. wskazać szczebel drabiny autonomii dla zadania: prompt, instrukcja stała, skill, agent, automatyzacja
2. zapisać skill jako SKILL.md: nazwa, opis „kiedy użyć”, kroki, forma wyniku, zasady, przykład
3. sprawdzić skill na pięciu przypadkach testowych (cztery typowe, jeden brzegowy) i porównać go z promptem
4. przekazać skill drugiej osobie i poprawić go po jej pytaniach
5. wskazać, czego agent nie robi bez człowieka (wysyłka na zewnątrz, zmiana danych, decyzje o ludziach) i dlaczego treść z zewnątrz może wydawać mu polecenia

## Opowieść

Jeden wątek (kryteria A1–A8): prompt z głowy działa, bo autor dopowiada resztę; skill to ten sam przepis spisany tak, że działa bez autora. Metafora prowadząca: **przepis babci** („szczypta tego, na oko tamtego, piec, aż będzie dobre”). Babcia wie, ile to szczypta; wnuczka nie. Wraca przy anatomii (nagłówek przepisu to opis skilla), przy teście („ugotuj z przepisu pięć razy”), w ćwiczeniu 3 (wnuczka gotuje, babcia milczy) i w klamrze („Zdanie działa u Ciebie. Przepis działa bez Ciebie.”).

| Akt | Co się dzieje | Kadry |
| --- | --- | --- |
| Wstęp (0:00–0:10) | Hak „Sernik na święta”, plik, który przeczytał inne szkolenie i znalazł 7 problemów, ten sam prompt trzeci raz, teza jako wyzwanie | scena, narzędzie, liczba, przed i po, pytanie |
| Budowanie (0:10–0:44) | Animacja „Drabina”, gdzie działa skill, animacja „Półka z przepisami”, sześć części przepisu, ćwiczenie 1 | animacja, schemat, animacja, schemat odsłaniany, ćwiczenie |
| Kulminacja (0:49–1:45) | Animacja „Pięć przypadków”, ćwiczenie 2 i wynik sali (teza może przegrać), kontrargument „to tylko zapisany prompt”, ćwiczenie 3 „przepis bez autora” | animacja, ćwiczenie, wynik sali, przed i po, ćwiczenie |
| Zakończenie (1:45–2:00) | Agent i granica, polecenia w treści z zewnątrz, właściciel przepisu, 30 dni z szablonem, wędka, klamra | schemat, scena, przed i po, na wynos, mapa, klamra |

**Animacje** (Manim, schematy poglądowe, bez dźwięku; prowadzący mówi według scenariusza): [Drabina](animacje/drabina/), [Półka z przepisami](animacje/polka-z-przepisami/), [Pięć przypadków](animacje/piec-przypadkow/). Pliki MP4 są poza repo, w plikach projektu `szkolenia-ai/animacje/04-skille/`.

**Na wynos:** szablon SKILL.md (nagłówek z opisem „Użyj, gdy…”, kroki, forma, zasady, przykład, właściciel) i trzy kroki na 30 dni. **Miara sukcesu:** odsetek osób, których skill dla zadania kotwicy po 30 dniach przeszedł pięć własnych przypadków i ma co najmniej jednego użytkownika poza autorem.

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:06 | Pokaz: plik tekstowy, który przeczytał materiały innego szkolenia i znalazł w nich siedem ważnych problemów; obietnica i plan na głos | 2 kadry, odsłona na klik | Pokaż, potem powiedz |
| 0:06–0:10 | Ten sam prompt trzeci raz; teza; czat: jaki prompt wklejasz co tydzień | kadr, kadr z tezą, czat | Obietnica do sprawdzenia |
| 0:10–0:17 | Drabina autonomii: prompt, instrukcja, skill, agent, automatyzacja; gdzie skill jest w naszych narzędziach (otwarty format SKILL.md) | schemat budowany na klik, 1 kadr, pytanie do sali | Cel 1, wspólny język |
| 0:17–0:22 | Anatomia skilla: opis mówi, kiedy; reszta mówi, jak | kadr z plikiem | Cel 2 |
| 0:22–0:44 | Ćwiczenie 1: Skill do notatek ze spotkań | indywidualnie | Cel 2 |
| 0:44–0:49 | Przerwa | | |
| 0:49–1:22 | Ćwiczenie 2: Pięć przypadków: prompt czy skill (omówienie 1:17–1:22 przy kadrze z wynikiem i kontrargumencie „to tylko zapisany prompt”) | indywidualnie, ankieta, 2 kadry | Cel 3, sprawdza tezę |
| 1:22–1:45 | Ćwiczenie 3: Twój skill bez autora | pary w pokojach | Cele 2, 4 na własnym zadaniu |
| 1:45–1:53 | Agent i granica: narzędzia, uprawnienia, polecenia ukryte w treści z zewnątrz, człowiek w pętli; kąt lidera: właściciel wspólnego skilla | 4 kadry, pytanie do sali | Cel 5, granica |
| 1:53–2:00 | Zadanie kotwica na 30 dni z ankietą „po”, dalej na własną rękę, klamra | wezwanie do działania, ankieta | Miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Skill do notatek ze spotkań](cwiczenia/cw-01-karta-skilla.md) | 22 min | indywidualnie | 2 |
| 2 | [Pięć przypadków: prompt czy skill](cwiczenia/cw-02-zbuduj-i-przetestuj.md) | 33 min | indywidualnie | 3; sprawdza tezę |
| 3 | [Twój skill bez autora](cwiczenia/cw-03-skill-bez-autora.md) | 23 min | pary | 2, 4 |

## Kąt lidera

Lider decyduje, gdzie zespół trzyma wspólne skille (jeden folder albo jedna strona, nie skrzynki mailowe), kto utrzymuje każdy z nich (właściciel w nagłówku pliku) i kto zatwierdza agenta z dostępem do danych albo z możliwością wysyłania wiadomości. Pierwszy skill zespołu najlepiej zrobić dla zadania, które robi więcej niż jedna osoba.

## Gdzie AI nie pomaga

Zadanie robione raz nie potrzebuje skilla. Skill nie naprawi źle opisanego procesu: jeśli dwie osoby w zespole robią to zadanie inaczej, najpierw ustalcie jedną wersję. Agent nie powinien sam wysyłać wiadomości na zewnątrz, zmieniać danych w systemach ani podejmować decyzji o ludziach.

## Najsilniejszy kontrargument

> To przecież tylko zapisany prompt.

Odpowiedź: tak, i to jest zaleta: nie trzeba programować. Różnica jest w czterech rzeczach, których jednorazowy prompt nie ma: opis „kiedy użyć” (narzędzie samo dobiera skill), kryteria (wiesz, kiedy wynik jest dobry), przypadki testowe (wiesz, że działa) i to, że druga osoba używa go bez autora. Ćwiczenie 2 pokazuje, ile z tego jest warte na pięciu przypadkach; jeśli w tej grupie prompt wypadł tak samo, przyznajemy, że przy tym zadaniu skill nie był potrzebny.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [zadanie kotwica](../../docs/slownik.md#1-podstawy)
- [prompt, instrukcja stała, skill, ewaluacja](../../docs/slownik.md#5-praca-z-modelem-prompty-instrukcje-skille)
- [agent, narzędzie, człowiek w pętli, prompt injection; platformy bez kodu](../../docs/slownik.md#6-agenci-i-narzędzia-do-budowy-agentów)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu klikania w konkretnym kreatorze agentów, które dostawcy dobrze pokazują w swoich materiałach; szkolenie robi to, czego materiały nie zrobią: test Twojego skilla na pięciu przypadkach i na drugiej osobie. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Add skills to your declarative agent in Agent Builder](https://learn.microsoft.com/pl-pl/plugins/agent-builder-add-skills) (MO-D14)<br>[Copilot skilling center](https://adoption.microsoft.com/copilot/skilling-center) (MO-D2)<br>[Building effective AI agents](https://www.anthropic.com/engineering/building-effective-agents) (MO-D9) | EN, PL (interfejs) | jak dodać plik SKILL.md do agenta w Copilot Chat; katalog materiałów Microsoft o agentach; kiedy agent, a kiedy prosty przepis |
| Kursy i szkolenia | [Anthropic Academy: AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/) (MO-D4)<br>PL: brak sprawdzonego kursu o skillach bez kodu (stan 2026-12-13) | EN, PL | nawyki dobrej pracy z AI, w tym opisywanie zadania i sprawdzanie wyniku |
| Podcasty | [Hard Fork](https://podcasts.apple.com/us/podcast/id1528594034) (MO-P3)<br>[AI CODZIENNIE, czyli co słychać w sztucznej inteligencji](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig) (MO-P1) | EN, PL | komentarz do zmian w agentach; po polsku: krótkie wiadomości |
| Wywiady i rozmowy | [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog) (MO-W5)<br>PL: brak sprawdzonej rozmowy o skillach (stan 2026-12-13) | EN, PL | 16 minut od autorów formatu: dlaczego agentowi brakuje wiedzy o procedurze, nie inteligencji |
| Debaty | [Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308) (MO-B3)<br>[Czy sztuczna inteligencja pomoże Polsce?](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2) | EN, PL | debata o zaufaniu do agentów; po polsku: panel o AI w gospodarce |

## Powiązania w cyklu

- Korzysta z: 03 (prośba w czterech częściach: oczekiwanie, kontekst, forma, zasady; instrukcja stała; zasada „nie zgaduj, napisz »do ustalenia«”), 00 (próbuj kilka razy)
- Przygotowuje do: 05 (lider: wspólna biblioteka skilli w kontrakcie zespołu), 12 (szablon historyjki jako skill zespołu), 06 i 07 (twórcy: skill w repozytorium, ze skryptem i ewaluacją; ten sam format SKILL.md)
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Czy masz zapisaną instrukcję, której używa ktoś poza Tobą? (tak, nie)
    - Ile razy w miesiącu wklejasz ten sam prompt do nowej rozmowy? (liczba)
- Ćwiczenie sprawdzające tezę: ćwiczenie 2, na osobę dwie liczby: ile z pięciu przypadków zaliczył prompt, ile skill; zbiorczo w „Historii edycji” (np. „10 osób: prompt śr. 2,1 z 5, skill 4,3 z 5; teza przetrwała u 9 z 10”). Ćwiczenie 3: ile skilli druga osoba uruchomiła bez pytania autora
- Ankieta „przed”: z zaproszeniem dzień wcześniej; ankieta „po”: minuty 1:53–1:56 i po 30 dniach
- Miara po 30 dniach: odsetek uczestników, których skill dla zadania kotwicy przeszedł pięć własnych przypadków i z którego korzysta co najmniej jedna inna osoba

## Przygotowanie trenera

- Tydzień przed: sprawdzić źródła starsze niż 30 dni i linki z „Dalej na własną rękę”. Zapytać organizatora: czy uczestnicy mają Copilot Chat na koncie firmowym, czy administrator włączył Agent Builder (agenci w Copilot Chat) i czy wolno w nim dodawać skille. Od odpowiedzi zależy wariant ćwiczeń: wariant A (agent ze skillem w Agent Builder) albo wariant B (domyślny: treść SKILL.md wklejana jako pierwsza wiadomość nowej rozmowy). Oba warianty mierzą to samo.
- Test w Copilot Chat na koncie bez licencji Microsoft 365 Copilot: ćwiczenie 2 w wariancie B na pięciu notatkach, prompt i [przykładowy skill](materialy/klucze-trenera.md#przykładowy-skill-notatki-ze-spotkań), z czasem jednej rundy; wynik do kluczy z datą. Przy teście zrób zrzuty ekranu rund P i S dla notatek 3 i 5: to plan B ćwiczenia 2, gdy Copilot nie działa, i ilustracja do slajdu „gdzie” (jeśli administrator dopuścił Agent Buildera, także zrzut agenta ze skillem).
- Pokaz na początku: plik [krytyk-uczestnika/SKILL.md](../../.agents/skills/krytyk-uczestnika/SKILL.md) z repo cyklu i raport, który ten skill napisał o module 12 ([raport](../12-product-owner-z-ai/przeglady/2026-12-13-krytyk-uczestnika.md)). Liczby na slajdzie pochodzą z tego raportu (własny pomiar, 13.12.2026). Nie trzeba nic uruchamiać na żywo; jeśli chcesz pokazać plik w całości, otwórz go w przeglądarce w drugiej karcie.
- Z czego prezentujesz: z artefaktu Slides w trybie prezentacji (odsłony na klik działają tylko tam) albo z pptx pobranego z artefaktu (Udostępnij, Eksport). Artefakt jest prywatny dla autora: trener zastępczy prosi właściciela (Adrian) o udostępnienie albo o pptx najpóźniej dwa dni przed szkoleniem. Plan B: PDF z repo, w którym odsłony są widoczne od razu; przy slajdach z odsłoną (plik, siedem, trzeci raz, drabina, gdzie, anatomia, tylko prompt, agent, właściciel, finał) zadaj pytanie albo powiedz puentę, zanim przełączysz na ten slajd.
- Role w Teams: organizator spotkania (zwykle organizator szkolenia) daje trenerowi rolę współorganizatora i menedżera pokojów; bez tego trener zastępczy nie otworzy pokojów ani ankiet. Ankiety zakłada organizator (Forms), trener sprawdza linki dzień wcześniej.
- Dzień wcześniej: ankieta „przed” z zaproszeniem; w spotkaniu trzy ankiety: „Wynik ćwiczenia 2” (dwie liczby od 0 do 5: prompt, skill; anonimowa), „Wynik ćwiczenia 3” (liczba pytań partnera), „po” (rdzeń, pytania modułowe, pole „zadanie kotwica”); ankietę po 30 dniach wysyła organizator; pokoje w Teams na pary do ćwiczenia 3; [teksty do czatu](materialy/teksty-do-czatu.md) w kolejności; [pięć notatek](materialy/notatki-ze-spotkan.md) w bloku 3.
- W zaproszeniu: „Przynieś jedno zadanie, które robisz co tydzień z AI albo bez (Twoje zadanie kotwica), opisane w dwóch zdaniach. Bez danych klientów.”
- Zasada danych na dziś, dopóki firma nie zatwierdzi zasad zielone, żółte, czerwone: w ćwiczeniach 1 i 2 tylko notatki wymyślone; w ćwiczeniu 3 piszemy skill, ale nie wklejamy do niego danych klientów, danych osobowych ani umów.
- Po szkoleniu: wiadomość ze [ściągą](materialy/sciaga-skill.md), wynikiem grupy z ćwiczenia 2 i [przykładowym skillem](materialy/klucze-trenera.md#przykładowy-skill-notatki-ze-spotkań).

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Prezentacja: [slajdy/v2/](slajdy/v2/) (HTML, PDF, notatki prowadzącego, źródło w `zrodlo/`)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Pięć notatek ze spotkań (dane wymyślone) i kryteria: [materialy/notatki-ze-spotkan.md](materialy/notatki-ze-spotkan.md)
- Szablon SKILL.md (pusty, dla uczestnika): [materialy/szablon-skill.md](materialy/szablon-skill.md)
- Klucze i przykładowy skill (tylko dla trenera, nie wysyłać przed ćwiczeniami): [materialy/klucze-trenera.md](materialy/klucze-trenera.md)
- Teksty do czatu: [materialy/teksty-do-czatu.md](materialy/teksty-do-czatu.md)
- Ściąga dla uczestników: [materialy/sciaga-skill.md](materialy/sciaga-skill.md)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md); benchmark: [materialy/benchmark.md](materialy/benchmark.md)
- One-pager: [one-pagery/szkolenia/04-skille-i-agenci-bez-kodu.md](../../one-pagery/szkolenia/04-skille-i-agenci-bez-kodu.md)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| W firmie nie ma Agent Buildera albo administrator go wyłączył | Wariant B (domyślny): treść SKILL.md jako pierwsza wiadomość nowej rozmowy w Copilot Chat. Mierzy to samo; różnica tylko w wygodzie |
| Copilot Chat niedostępny dla części osób | W ćwiczeniu 2 pracują w parze z osobą, która ma dostęp (jedna klawiatura, wspólne liczby, w ankiecie jeden wpis na parę) |
| Prompt wypada tak samo dobrze jak skill | To wynik, nie porażka: mówimy, że przy prostym zadaniu prompt wystarcza; pytamy, przy którym zadaniu z ich pracy różnica byłaby większa |
| Narzędzia zmieniają się co kwartał (nazwy, limity, licencje) | Uczymy drabiny, karty i testu na pięciu przypadkach; narzędzie pokazujemy jako jedną realizację. Przed edycją sprawdzić [źródła](materialy/zrodla.md) |
| Ktoś chce zbudować agenta z dostępem do poczty albo danych | Nie na szkoleniu. Granica i pytanie o zasady zatwierdzania agentów do listy pytań otwartych |
| Start opóźniony o 10 minut | Pokaz bez drugiego kadru, anatomia skilla skrócona do kadru z plikiem, ćwiczenie 3 do 15 minut |
| Cisza na czacie przy pytaniach do sali | Trener czyta przykładową odpowiedź z notatek slajdu i pyta z imienia jedną osobę, która wcześniej coś napisała |
| Mała grupa (3–5 osób) | Ćwiczenie 3 w jednej trójce albo w parze z trenerem; omówienia krótsze, zapas czasu na pytania o własne zadania |
| Uczestnicy technicznych ścieżek chcą skryptów i repozytoriów | To moduł 07; tu ten sam format pliku, bez kodu. Zapisz pytania, odeślij do 07 |

## Pytania otwarte

- [ ] Czy administrator włączył Agent Builder w Copilot Chat i czy użytkownicy mogą dodawać skille do własnych agentów (wariant A ćwiczeń)?
- [ ] Zasady zatwierdzania agentów z dostępem do danych albo z możliwością wysyłania wiadomości
- [ ] Gdzie zespoły mają trzymać wspólne skille (SharePoint, Teams, repozytorium)?
- [ ] Test ćwiczeń 1 i 2 w Copilot Chat bez licencji Microsoft 365 Copilot (właściciel: Adrian); wynik do [kluczy](materialy/klucze-trenera.md)
- [ ] Linki do ankiet „przed”, „Wynik ćwiczenia 2”, „Wynik ćwiczenia 3”, „po” i po 30 dniach
- [ ] Zrzuty ekranu rund P i S (plan B ćwiczenia 2) i, jeśli dopuszczony, Agent Buildera ze skillem
- [ ] Pilotaż w grupie 6–10 osób z różnych działów

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
| 2026-12-13 | (v1, przed pilotażem) | | | Pełny potok skilli: research i benchmark, konspekt, ćwiczenia (nowe ćwiczenie 3 „bez autora”), prezentacja v1, audyt, krytyk uczestnika, krytyk trenera; raporty w [przeglady/](przeglady/). Moduł 04 wybrany jako podstawa szkolenia z budowania skilli (07 buduje na nim) | Teza mierzona na pięciu wspólnych przypadkach (prompt czy skill), format SKILL.md jako otwarty standard, żywy przykład ze skilli cyklu, wariant A i B narzędzia |
| 2026-12-13 | (v1 po bramkach) | | | Bramki przeszły bez pozycji blokujących (audytor, krytyk uczestnika, krytyk trenera); decyzje w [przeglady/2026-12-13-odpowiedz-redakcji.md](przeglady/2026-12-13-odpowiedz-redakcji.md) | Uczciwsze porównanie (prompt też prosi o tabelę), jednoznaczne notatki, nowy zegar ćwiczeń, anonimowe wyniki; przed pilotażem test w Copilot Chat i zrzuty |
| 2026-12-13 | wersja alternatywna v2 |  |  | Uwaga właściciela: talie schematyczne, bez opowieści | v2: jedna opowieść z metaforą przepisu babci, trzy animacje Manim (drabina, półka z przepisami, pięć przypadków), styl projektu, materiał po szkoleniu z bibliografią; ćwiczenia i agenda bez zmian |
| 2026-12-23 | porządek w repo (decyzja właściciela) | | | Starsze wersje prezentacji zajmowały większość miejsca | Zostaje tylko v2; poprzednie są w [historii gita](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/04-skille-i-agenci-bez-kodu/slajdy) |
