# Plan slajdów: 04. Skille i agenci bez kodu (v2)

> W repo jest tylko najnowsza wersja, v2. Starsze pliki, o których mowa niżej, są w [historii gita](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/04-skille-i-agenci-bez-kodu/slajdy).

Wersja alternatywna: jedna opowieść z metaforą przepisu babci. Styl: [docs/styl-wizualny.md](../../../docs/styl-wizualny.md). Kolumny „Akt” i „Typ kadru” są dla prowadzącego (kryteria A1, A5). Prezentacja: [v2/](v2/) ([PDF](v2/prezentacja-v2.pdf), [notatki](v2/notatki-prowadzacego-v2.md)) i wersja żywa: https://claude.ai/artifact/38BRk85xLhBkXMNvewt17y. Appendix: standard SKILL.md, licencje, przykładowy skill, źródła.

| # | Akt | Myśl slajdu | Typ kadru | Źródło | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Wstęp | Babcia wie, ile to szczypta. Ty nie. | scena |  | v2 |
| 2 | Wstęp | Plik, który przeczytał szkolenie: co to jest? | narzędzie |  | v2 |
| 3 | Wstęp | 7 ważnych uwag do szkolenia dla PO | liczba | [własny pomiar] | v2 |
| 4 | Wstęp | Ten sam prompt trzeci raz, za każdym razem inny | przed i po |  | v2 |
| 5 | Wstęp | Spisany przepis przechodzi więcej przypadków niż zdanie z głowy | pytanie (teza) |  | v2 |
| 6 | Budowanie | Wejdź tak wysoko, jak zadanie potrzebuje | animacja „Drabina” | schemat poglądowy | v2 |
| 7 | Budowanie | Jeden przepis, wiele kuchni | schemat | Microsoft Learn, Anthropic | v2 |
| 8 | Budowanie | Opis mówi, kiedy. Reszta mówi, jak. | animacja „Półka z przepisami” | schemat poglądowy | v2 |
| 9 | Budowanie | Przepis ma sześć części | schemat odsłaniany |  | v2 |
| 10 | Budowanie | Spisz przepis na notatki ze spotkań | ćwiczenie |  | v2 |
| 11 | Kulminacja | Policz na pięciu przypadkach | animacja „Pięć przypadków” | schemat poglądowy | v2 |
| 12 | Kulminacja | Pięć notatek, dwie rundy | ćwiczenie |  | v2 |
| 13 | Kulminacja | Zaliczony, gdy… | ćwiczenie |  | v2 |
| 14 | Kulminacja | Wasz wynik: ? / 5 i ? / 5 | wynik sali | [własny pomiar] | v2 |
| 15 | Kulminacja | To tylko zapisany prompt? Tak, plus… | przed i po |  | v2 |
| 16 | Kulminacja | Twój przepis bez autora | ćwiczenie |  | v2 |
| 17 | Zakończenie | Agent: przepis plus narzędzia | schemat |  | v2 |
| 18 | Zakończenie | Mail, który czyta agent, może wydawać mu polecenia | scena | OWASP [raport] | v2 |
| 19 | Zakończenie | Bez człowieka agent nie… | schemat |  | v2 |
| 20 | Zakończenie | Przepis zespołu ma właściciela | pytanie |  | v2 |
| 21 | Zakończenie | Na najbliższe 30 dni + szablon | na wynos |  | v2 |
| 22 | Zakończenie | Dalej na własną rękę | mapa | biblioteka | v2 |
| 23 | Zakończenie | Zdanie działa u Ciebie. Przepis działa bez Ciebie. | klamra |  | v2 |

---

# Plan slajdów: 04. Skille i agenci bez kodu

Talia v1 (13.12.2026): 21 slajdów głównych i appendix. Slajd wspiera narrację trenera: forma szkolenia (czasy, agenda, numery ćwiczeń) jest w notatkach, nie na slajdach (zasada 12, kryteria S7 i S8). Puenty odsłaniane na klik (`fragment`).

- Podgląd talii (prywatny, do prowadzenia z przeglądarki): https://claude.ai/artifact/JKLhUgrXdT3WzveRTLabLu
- Źródło: [v1/zrodlo/](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/04-skille-i-agenci-bez-kodu/slajdy/v1/zrodlo) (deck.json, deck.css, slides/*.html z notatkami w `<aside>`)
- Eksporty: [prezentacja-v1.html](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/04-skille-i-agenci-bez-kodu/slajdy/v1/prezentacja-v1.html), [prezentacja-v1.pdf](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/04-skille-i-agenci-bez-kodu/slajdy/v1/prezentacja-v1.pdf) (plan B), [notatki-prowadzacego-v1.md](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/04-skille-i-agenci-bez-kodu/slajdy/v1/notatki-prowadzacego-v1.md)

| # | Id | Myśl slajdu | Źródło i oznaczenie |
| --- | --- | --- | --- |
| 1 | cover | Przepis, który działa bez Ciebie | |
| 2 | plik | Nagłówek prawdziwego SKILL.md z repozytorium cyklu: co to jest? | .agents/skills/krytyk-uczestnika |
| 3 | siedem | Ten plik znalazł 7 ważnych uwag w szkoleniu dla PO | własny pomiar |
| 4 | trzeci-raz | Ten sam prompt trzeci raz, za każdym razem inny | |
| 5 | teza | Skill przechodzi więcej przypadków testowych niż prompt | teza do sprawdzenia |
| 6 | drabina | Prompt, instrukcja stała, skill, agent, automatyzacja | MO-D9 [dokumentacja] w notatkach |
| 7 | gdzie | Jeden plik, wiele narzędzi; zawsze działa wklejenie do rozmowy | Microsoft Learn [dokumentacja], Anthropic [doniesienie] |
| 8 | anatomia | Opis mówi, kiedy. Reszta mówi, jak | |
| 9 | cw1 | Skill do notatek ze spotkań | ćwiczenie 1 |
| 10 | cw2 | Pięć notatek, dwie rundy | ćwiczenie 2 |
| 11 | kryteria | Zaliczony, gdy: trzy kryteria | ćwiczenie 2 |
| 12 | wynik | Ile z pięciu: prompt, skill | własny pomiar grupy |
| 13 | tylko-prompt | „To tylko zapisany prompt.” Tak, plus opis, kryteria, testy, druga osoba | kontrargument |
| 14 | cw3 | Twój skill bez autora | ćwiczenie 3 |
| 15 | agent | Agent: skill plus narzędzia; narzędzia to uprawnienia | |
| 16 | polecenia | Mail, który czyta agent, może wydawać mu polecenia | OWASP 2025 [raport] |
| 17 | granica | Bez człowieka agent nie wysyła, nie zmienia danych, nie decyduje o ludziach | |
| 18 | wlasciciel | Skill zespołu ma właściciela | kąt lidera |
| 19 | trzydziesci-dni | Najbliższe 30 dni | zadanie kotwica |
| 20 | wedka | Gdzie szukać dalej | biblioteka materiałów otwartych |
| 21 | finale | Zdanie działa u Ciebie. Plik działa bez Ciebie | klamra |

## Appendix

| Id | Po co |
| --- | --- |
| sep-app | separator |
| standard | skąd format SKILL.md (Anthropic, GitHub, fundacja przy Linux Foundation) |
| licencje | co działa w Copilot Chat bez licencji Microsoft 365 Copilot |
| przyklad | skrót przykładowego skilla (pokazywać dopiero po ćwiczeniu 2) |
| zrodla | źródła |
