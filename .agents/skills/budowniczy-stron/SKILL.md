---
name: budowniczy-stron
description: "Buduje stronę HTML materiału z materialy/ z zaakceptowanego scenariusza: wybiera jeden z sześciu wyraźnie różnych układów (artykul, kroki, akta, dwuglos, karty, kartka), składa stronę skryptem z pliku strona.md, sprawdza ją w przeglądarce na komputerze i telefonie, w jasnym i ciemnym wyglądzie, i pakuje folder do przekazania. Każdy element ma odpowiednik w Confluence. Użyj, gdy scenariusz ma akceptację trenera i trzeba zrobić, przebudować, sprawdzić albo spakować stronę, także gdy strony wyglądają zbyt podobnie. Nie używaj przed akceptacją scenariusza, do wyboru formy (dobor-formy) ani do prezentacji (skladacz-talii, tworca-pptx)."
license: Proprietary
compatibility: "Python 3.9+ z pakietem markdown; kontrola w przeglądarce wymaga Node i Playwright"
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.0"
---

# Budowniczy stron

Strona jest formą scenariusza, a nie jego nową wersją. Treści nie zmieniasz. Gdy zdanie nie mieści się w układzie albo coś się nie zgadza, zgłaszasz to, zamiast po cichu przerabiać.

Kryteria: grupa M w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md).

## Krok 1. Sprawdź wejście

- Status w `karta.md` albo `scenariusz.md` mówi, że trener zaakceptował scenariusz. Bez tego nie buduj.
- Bramka `krytyk-merytoryczny` nie ma uwag blokujących.
- W [materialy/rejestr.csv](../../../materialy/rejestr.csv) jest układ wybrany razem z formą.

## Krok 2. Wybierz układ

Opis układów i odpowiedniki w Confluence: [references/uklady.md](references/uklady.md). Jeśli rejestr wskazuje ten sam układ co w poprzednim materiale, wróć do `dobor-formy`.

Układ to nie kolor. Każdy ma jeden element, który go niesie: numer kroku, dopisek na marginesie, dwa głosy, siatkę, jedno zdanie. Jeśli scenariusz nie ma nic na to miejsce, układ jest źle wybrany.

## Krok 3. Zapisz strona.md

Przenieś treść scenariusza do `materialy/NNN-*/strona.md`. Składnia: [references/skladnia.md](references/skladnia.md), gotowe przykłady: [assets/przyklady/](assets/przyklady/). Pomiń status, uwagi do budowy i wszystko, co jest dla trenera.

```bash
python .agents/skills/budowniczy-stron/scripts/buduj.py materialy/NNN-nazwa/strona.md -o materialy/NNN-nazwa/artefakt/index.html
```

Skrypt przerywa pracę przy przypisie bez źródła, źródle bez przypisu, nieznanym bloku i linku do pliku `.md`.

**Własny element.** Jeżeli materiał żyje jednym szczególnym obrazem, na przykład dokumentem z zaznaczonymi błędami, dopisz go do gotowej strony zamiast upychać w standardowym bloku. Zapisz w karcie, co dodano ręcznie, bo ponowne zbudowanie to usunie.

## Krok 4. Sprawdź i obejrzyj

```bash
node .agents/skills/budowniczy-stron/scripts/sprawdz.js materialy/NNN-nazwa/artefakt/index.html --zrzuty /tmp/zrzuty
```

Skrypt nie widzi, czy strona jest dobra. Otwórz wszystkie trzy zrzuty i odpowiedz:

1. Czy po dwóch sekundach wiadomo, o czym jest strona i gdzie patrzeć?
2. Czy obok zrzutu poprzedniego materiału widać, że to inna strona?
3. Czy na telefonie da się wykonać ćwiczenie?
4. Czy coś jest puste, ściśnięte albo powtórzone?

Porównaj też stronę ze scenariuszem: nagłówki, liczby, polecenia i źródła muszą być kompletne. Sprawdź przycisk kopiowania i linki zewnętrzne.

## Krok 5. Bramka i oddanie

1. `krytyk-merytoryczny` w czystym kontekście ocenia gotową stronę. Popraw uwagi i powtórz kontrolę.
2. Spakuj cały folder materiału, żeby linki względne działały:
   ```bash
   cd materialy && zip -qr /mnt/project-files/szkolenia-ai/materialy/NNN-nazwa.zip NNN-nazwa
   ```
   Rozpakuj ZIP w pustym folderze i otwórz stronę stamtąd.
3. Zaktualizuj `karta.md` i tabelę w [materialy/README.md](../../../materialy/README.md).

## Pułapki, które już się zdarzyły

- Tabela z trzema kolumnami była na telefonie nieczytelna. Skrypt zamienia wiersze w karty z podpisami.
- Sprawdzenie w skrypcie przeszło, a karty były ściśnięte do kilku liter w wierszu. Dopiero zrzut to pokazał.
- Link do innego materiału działał w repo, ale nie po spakowaniu samej strony. Dlatego pakujemy folder i sprawdzamy ZIP.
- Strona obiecywała plik, którego nie było w paczce.

## Czego nie robisz

- Nie dodajesz stylu firmowego ani logo.
- Nie generujesz obrazów. Zdjęcia dobiera `dobor-grafik`.
- Nie dodajesz skryptów, bez których strona przestaje działać. Confluence może je zablokować.
