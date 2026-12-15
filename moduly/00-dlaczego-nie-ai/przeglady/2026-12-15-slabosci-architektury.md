# Słabości skilli i architektury wykryte przy przebiegu kick-offu v9 → v10

Data: 2026-12-15. Kontekst: pełny potok A orkiestratora na module 00 (bramki na v9, przebudowa do v10, bramka obrazu, bramka 2, artefakt). To lista dla właściciela repo, nie dla uczestników. Każdy punkt: co się stało, dlaczego to wina procesu, propozycja.

## Proces i orkiestrator

1. **Ręczne zmiany trenera w artefakcie nie wracają do repo.** `riemann` i `wedka` w artefakcie v9 różniły się od `slajdy/v9/zrodlo`. Skladacz mówi „porównaj sumy”, ale nic tego nie wymusza. Propozycja: skrypt `synchronizuj.py` (lista plików artefaktu vs sha w repo) jako krok 0 każdej nowej wersji i bramka w audycie.
2. **Szkielet fabuły pomijany po cichu między wersjami.** v8 i v9 nie miały własnego szkieletu (ostatni był v7), choć zmieniły się slajdy 3–5 i ćwiczenie. Orkiestrator wymaga szkieletu tylko dla nowego modułu. Propozycja: nowa wersja talii = nowy szkielet albo wpis „szkielet bez zmian” z uzasadnieniem.
3. **Bramka obrazu (potok C) nie była uruchomiona na v9.** Talia trafiła do trenera bez oceny krytyka wizualnego. Propozycja: audyt.py sprawdza, czy dla bieżącej wersji jest raport `krytyk-wizualny`.
4. **Pozostałe „ważne” uwagi giną.** Po bramkach v8 zostało ok. 30 ważnych, których nikt nie przeniósł do `docs/pytania-otwarte.md` ani do konspektu. Propozycja: orkiestrator kończy krok bramki listą „ważne, nie poprawione” w PR i w pytaniach otwartych.
5. **Spójność materiałów poza talią.** Ściąga, mail ćwiczeniowy, one-pager i materiał po szkoleniu miały stary porządek prób z v7. Żaden skill nie porównuje ich z bieżącą wersją. Propozycja: audyt `--spojnosc` (kluczowe frazy: liczba prób, nazwy kubełków, numer slajdu ćwiczenia).

## Animacje (rezyser-animacji)

6. **Brak ścieżki dla zmiany zleconej przez trenera.** Reguła statusów wymaga ponownej akceptacji każdej zmiany scenariusza, także tej, którą trener sam zamówił (obrazy tortu). Propozycja: status „zaakceptowany ze zmianą trenera” z wpisem w dzienniku decyzji; podgląd wolno renderować, 1080p dopiero po akceptacji kadrów.
7. **Kod kolorów kubełków istniał tylko w Manimie.** Talia używała innych kolorów dla tych samych słów. Teraz opisany w `docs/styl-wizualny.md`; identyfikacja-wizualna powinna mieć listę „znaczeń kolorów” wspólną dla talii i animacji i sprawdzać obie.
8. **Klipy przestrzen i zostac mają znane usterki** (numeracja prób, kolizje etykiet, marginesy), których nie widać na kontaktówce talii, bo tam jest tylko plakat. Propozycja: krytyk wizualny dostaje też planszę kadrów (`kadry.png`) każdego klipu.

## Obrazy (dobor-grafik, kryterium D7)

9. **D7 nie przewidywało obrazu z generatora jako wyniku pracy AI.** Scenariusz „Koszt próby” wymagał obrazu z generatora, a D7 i skill odrzucały go bez wyjątku. Dodano wyjątek (licencja `generator-trenera`, podpis „obraz z generatora AI”), do akceptacji.

## Kontrola talii (skladacz-talii, audytor)

10. **Wzorzec `.kroki .nr` sam łamał zasadę jednej kursywy na kadr.** Wzorce nie są sprawdzane regułami, które egzekwują. Propozycja: galeria wzorców przechodzi przez kontaktowka.py i krytyka wizualnego jak talia.
11. **A5 nie łapie identycznych plakatów animacji** na niesąsiednich slajdach (v9: trzy prawie takie same kadry). Propozycja: porównanie podobieństwa obrazów (hash percepcyjny) w kontaktowka.py.
12. **audyt.py liczy slajdy appendixu** w S7 i S8 (słowa „agenda” i liczba slajdów), stąd fałszywe uwagi. Propozycja: pomijać sekcje `data-rola="appendix"`.
13. **`audyt.py --pakiet uczestnik`** podaje zastąpioną ściągę, pomija materiał po szkoleniu i tekst z ekranu animacji. Krytyk uczestnika ocenia więc nie to, co uczestnik dostaje.
14. **Format agendy:** zapis `0:04:30` psuje P2 (fałszywa przerwa). Szablon konspektu powinien to mówić albo parser przyjmować sekundy.
15. **Zasada „kartka najwyżej raz na akt”** jest nieweryfikowalna dla krytyka wizualnego, bo kontaktówka nie pokazuje granic aktów. Propozycja: etykieta aktu pod miniaturą.

## Środowisko i czysty kontekst

16. **Krytyk uczestnika czytał wcześniejsze raporty** z `przeglady/`, choć ma być w czystym kontekście. Propozycja: w SKILL.md wprost zakaz czytania `przeglady/` i lista dozwolonych plików z `--pakiet`.
17. **`po_szkoleniu_pdf.py` potrzebuje pakietu `markdown`**, którego nie ma w wymaganiach; PDF materiału po szkoleniu łatwo zostaje nieaktualny. Propozycja: wymaganie w AGENTS.md i kontrola daty PDF vs MD w audycie.
18. **Wideo w artefakcie:** zasoby MP4 nie są w repo, więc nowa wersja artefaktu wymaga ponownego wgrania z plików projektu; `zasoby.json` mapuje tylko obrazy. Propozycja: `zasoby.json` z wpisami wideo wskazującymi ścieżkę w plikach projektu.
