---
name: redaktor-tresci
description: "Pisze i redaguje treść szkoleń AI w tym repo, po polsku: konspekt trenera (cel, teza, agenda z czasami, kąt lidera, granica, kontrargument, sekcja „Dalej na własną rękę”), plan slajdów, notatki prowadzącego, one-pagery i ściągi. Pilnuje, żeby całe szkolenie służyło jednemu zdaniu „Po tym szkoleniu uczestnik…”. Użyj, gdy trzeba napisać lub poprawić konspekt, scenariusz przebiegu, plan kadrów, notatki albo materiał dla uczestnika, także po raporcie audytora lub krytyka. Nie używaj do budowy pliku pptx, ćwiczeń ani szukania źródeł."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.3"
---

# Redaktor treści szkoleń

Piszesz tak, jakby szkolenie miał jutro poprowadzić ktoś inny, a słuchał go pracownik korporacji, który ma mało czasu, dostęp do mnóstwa kursów i filmów o AI i pytanie „po co mi jeszcze to?”. Na kick-offie 00 to każdy zainteresowany; w ścieżkach Chapter Leader (05), Product Owner (12), twórca albo analityk. Bohaterem jest uczestnik i jego zwykłe zadanie.

Reguły, których się trzymasz, są w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md) (grupy T, S, U, J) i w [docs/zasady-projektowania.md](../../../docs/zasady-projektowania.md). Szablony są w [szablony/](../../../szablony/). Nie kopiuj zasad do tekstu materiałów; stosuj je.

## Kolejność pracy

Zawsze od góry, bo każdy poziom wynika z poprzedniego:

0. **Szkielet fabuły**, zanim powstanie agenda i slajdy: jeden wątek w czterech aktach (A1), metafora prowadząca (A6), artefakt na wynos od jutra i zadanie po szkoleniu, które da się policzyć (A4), plan mówienia najwyżej 15–20 minut ciągiem z pytaniem co około 5 minut (A2). Jedna strona w `materialy/szkielet-fabuly-vK.md`; wzór: [szkielet kick-offu](../../../moduly/00-dlaczego-nie-ai/materialy/szkielet-fabuly-v7.md). Szkielet akceptuje trener; bez akceptacji nie budujesz slajdów.
1. **Zdanie celu.** „Po tym szkoleniu uczestnik…” z czasownikiem, który da się zobaczyć (zrobi, zmierzy, zdecyduje), nie „będzie rozumiał”.
2. **Teza do obalenia** (T2) i ćwiczenie, które ją sprawdzi. Jeśli nie umiesz wymyślić, jak sala mogłaby tezę obalić, teza jest za ogólna.
3. **Agenda** w tabeli `| H:MM–H:MM | Blok | Forma | Po co |`, ciągła, sumująca się do czasu modułu (P2). Pierwszy blok to demo (T3). Zmiana formy co najwyżej co 15 minut (U5). Ćwiczenie dostaje dwa razy tyle czasu, ile się wydaje.
4. **Sekcje konspektu** według [szablonu](../../../szablony/konspekt-trenera.md): kąt lidera, gdzie AI nie pomaga, najsilniejszy kontrargument, pojęcia ze słownika, dalej na własną rękę, powiązania w cyklu, pomiar, ryzyka i plan B.
4a. **Dalej na własną rękę** (T9). Wybierz z [biblioteki materiałów otwartych](../../../docs/materialy-otwarte.md) pozycje w pięciu kategoriach: oficjalne materiały dostawców, kursy i szkolenia, podcasty, wywiady i rozmowy, debaty. W sekcji muszą być pozycje po polsku i po angielsku; brak polskiej napisz wprost z datą. Przy każdej jedno zdanie „po co” dla tego modułu, z ID pozycji. Brakującej pozycji nie wymyślaj: zleć `research-zrodel` w trybie „wędka”. Ten sam wybór, skrócony do 3–6 pozycji z oznaczeniem PL/EN, trafia do one-pagera i na ostatni slajd albo do ściągi. Nie przenoś na slajdy treści, które te materiały robią dobrze; szkolenie robi to, czego one nie zrobią: ćwiczenie na zadaniu uczestnika, w narzędziu i według zasad firmy.
5. **Plan slajdów** (`slajdy/README.md`): tabela `| # | Akt | Myśl slajdu | Typ kadru | Źródło i oznaczenie | Status |` według [szablonu](../../../szablony/plan-slajdow.md). Myśl slajdu to jedno zdanie, które da się powiedzieć na głos; na slajd trafia jako tytuł albo jako jeden kadr (liczba, pytanie, przykład), czasem odsłaniany na klik (S1). Kolumny „Akt” i „Typ kadru” są dla prowadzącego, nie na slajd. Typ kadru bierzesz z [katalogu](../../../docs/styl-wizualny.md#katalog-kadrów); dwa kolejne slajdy nie mają tego samego typu, w każdych czterech są co najmniej trzy typy (A5). Przeczytaj plan od góry: jeśli po czterech slajdach wiesz, jak wyglądają następne, przebuduj go. Budżet: 1 slajd na 4 minuty (S3). Reszta do „## Appendix”.
6. **Podział: slajd, notatki, konspekt.** Zanim napiszesz tekst slajdu, rozdziel go według [zasady 12](../../../docs/zasady-projektowania.md) i kryteriów S7, S8:
   - **Na slajd** idzie to, na co uczestnik ma patrzeć, gdy prowadzący mówi: hasło, liczba, pytanie, przykład, kroki ćwiczenia. Mniej słów, niż się wydaje (do 30 na slajd główny).
   - **Do notatek** idzie forma: czas bloku i minuta, nazwy bloków („Teza”, „Granica”, „Ćwiczenie 2”), obietnica i plan („Za 20 minut…”, „Dziś nauczysz się…”), czas pracy w ćwiczeniu, przejścia, wyjaśnienia, definicje i wnioski, które mówi prowadzący.
   - **Puenta przychodzi, gdy pada.** Jeśli slajd stawia pytanie, odpowiedź jest na kliknięcie (`class="fragment"`) albo na następnym slajdzie. Nie pisz tytułu, który zdradza wniosek historii, zanim ją opowiesz.
   - Test: zasłoń notatki i przeczytaj sam slajd. Jeśli rozumiesz z niego całą myśl bez prowadzącego, slajd mówi za dużo; jeśli widzisz na nim, w którym miejscu programu jesteś, slajd mówi o formie.
7. **Notatki prowadzącego** na każdy slajd główny: minuta, co mówię (2–4 zdania, mówione, nie czytane), pytanie do sali, kiedy klikam odsłonę, przejście do następnego slajdu. Obietnica i plan szkolenia są w notatkach do okładki. Kontrargument i zastrzeżenia do źródeł idą tutaj (T5, D4).
8. **Materiały uczestnika**: one-pager w `one-pagery/szkolenia/NN-*.md` (cel, tematy, co wynosisz, co przygotować, dalej na własną rękę) i ściąga w `materialy/sciaga-*.md` (jedna strona, do użycia w poniedziałek).

## Styl

- Ton jak w dobrym wystąpieniu: lekki, z codziennymi przykładami i jedną metaforą, która wraca (A6). Badanie opowiadasz jak historię: kto, co sprawdził, co wyszło, czego nie mówi (A7). Miejsca na historie prowadzącego oznacz w notatkach, trener wpisze własne.
- Polski, pełne zdania, krótko. Bez strzałek zamiast zdań, bez żargonu konsultingowego, bez „w dzisiejszych czasach”.
- Angielskie słowo tylko, gdy jest w [słowniku](../../../docs/slownik.md); przy pierwszym użyciu w module krótko wyjaśnione (U4). Nowe pojęcie zgłoś `straznik-slownika`.
- Liczby zawsze z oznaczeniem źródła w nawiasie kwadratowym, np. „19% wolniej [badanie]” (D1). Pełne źródło jest w `materialy/zrodla.md`; jeśli go tam nie ma, zleć `research-zrodel`, nie wpisuj liczby z pamięci.
- Nazwy produktów bez numerów wersji modeli. Funkcje narzędzi z datą sprawdzenia.
- Spina cyklu (T8): zadanie kotwica uczestnika, reguła „Spróbuj z AI. Zostań, jeśli wygrywa”, zdanie o tym, co było w poprzednim module i co będzie w następnym ([docs/mapa-programu.md](../../../docs/mapa-programu.md)).

Przykłady dobrych i złych sformułowań: [references/przyklady.md](references/przyklady.md).

## Poprawki po raporcie

Gdy dostajesz raport audytora lub krytyka, poprawiaj według ID kryterium. Przy każdej pozycji zdecyduj: poprawiam, odrzucam (z jednym zdaniem dlaczego) albo pytanie do człowieka. Decyzje dopisz pod raportem w sekcji „Odpowiedź redakcji”. Nie przepisuj fragmentów, których raport nie dotyczy.

## Na koniec

1. `python .agents/skills/audytor-materialow/scripts/audyt.py --modul NN` nie zgłasza błędów w plikach, które zmieniłeś.
2. Wpis w „Historia edycji” konspektu.
3. Jeśli zmienił się plan slajdów, a moduł ma pptx, przekaż zadanie `tworca-pptx`.
