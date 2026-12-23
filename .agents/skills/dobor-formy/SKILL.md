---
name: dobor-formy
description: "Dobiera formę materiału z materialy/ do pytania, odbiorcy i zebranej wiedzy, i pilnuje, żeby nowy materiał nie był kolejną wersją poprzednich. Porównuje pomysł z rejestrem materiałów na ośmiu osiach (forma, otwarcie, świat przykładu, prowadzący, zadanie czytelnika, środek, układ, wynos), sięga do banku przykładów i przedstawia trzy naprawdę różne propozycje z próbką otwarcia i rekomendacją. Zapisuje kartę materiału i wpis w rejestrze. Użyj, gdy wiedza jest zebrana i trzeba zdecydować, jak ją podać, gdy materiały zaczynają wyglądać tak samo albo gdy trener prosi o inny pomysł. Nie używaj do zbierania wiedzy (bibliotekarz), pisania scenariusza ani budowy strony (budowniczy-stron)."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.0"
---

# Dobór formy

Pierwsze sześć materiałów miało sześć różnych nazw formy i ten sam wygląd: niebieski blok w środku, numerowane części, rozwijane odpowiedzi, prośba o komentarz na końcu. Różnica w nazwie nie wystarczy. Czytelnik widzi pierwszy ekran, to, co ma zrobić, i to, z czym wychodzi.

Kolejność jest ważna: **najpierw forma ma pasować do pytania, potem ma się różnić.** Dziwny pomysł, który utrudnia naukę, odpada. Kryteria M1 i M2 są w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md).

## Krok 1. Ustal, co czytelnik ma umieć

Przeczytaj stronę tematu i zapisz:

- pytanie i osobę, która je zadaje;
- jedno zdanie: „Po materiale czytelnik…”;
- przeszkodę: czego nie wie, w co nie wierzy, czego nie umie albo czego się boi.

Przeszkoda najwięcej mówi o formie. Kto nie umie, potrzebuje prób. Kto nie wierzy, potrzebuje dowodu. Kto się boi, potrzebuje kogoś, kto przez to przeszedł. Kto się gubi, potrzebuje mapy.

## Krok 2. Zobacz, co już było

```bash
python .agents/skills/dobor-formy/scripts/porownaj.py --historia
python wiedza/skrypty/bank.py --wolne
```

Pierwsze polecenie pokazuje ostatnie materiały na ośmiu osiach i to, czego jeszcze nie użyliśmy. Znaczenie osi i wartości: [references/osie.md](references/osie.md).

Otwórz też na chwilę ostatni gotowy materiał. Rejestr nie pokaże tonu ani rytmu.

## Krok 3. Wymyśl więcej, niż pokażesz

Weź z [katalogu form](references/formy.md) te, które pasują do przeszkody. Dla każdej naszkicuj jedno zdanie. Potem użyj co najmniej dwóch pchnięć, żeby wyjść poza pierwszy odruch:

- **Zacznij od wpisu z banku**, a nie od tezy: jaka forma wyrasta z tej jednej historii?
- **Zabierz ulubiony element** poprzedniego materiału. Co zostaje bez bloku w środku i bez rozwijanych odpowiedzi?
- **Oddaj głos przeciwnikowi.** Jak wyglądałby materiał napisany przez kogoś, kto uważa, że to nie działa?
- **Zmień to, co czytelnik ma w rękach:** kartka, kalendarz, cudzy dokument, własna skrzynka, rozmowa z kolegą.
- **Skróć do minuty** albo **rozciągnij na tydzień.** Czy pytanie nie potrzebuje innego czasu?
- **Pożycz formę z dziedziny tematu:** protokół, karta pacjenta, księga błędów, notatka z lotu, lista kontrolna.

## Krok 4. Wybierz trzy różne

Trzy propozycje muszą różnić się między sobą formą, zadaniem czytelnika i układem. Trzy odcienie tego samego pomysłu to jedna propozycja. Każdą sprawdź:

```bash
python .agents/skills/dobor-formy/scripts/porownaj.py forma=dwuglos otwarcie=spor swiat=redakcja prowadzi=dwie-osoby zadanie=zajmuje-stanowisko srodek=os-sporu uklad=dwuglos wynos=wlasna-zasada
```

Skrypt porównuje propozycję z trzema ostatnimi materiałami. Powtórzenie bywa celowe, na przykład te same dane w dwóch częściach serii. Wtedy zapisz w karcie powód.

## Krok 5. Pokaż trenerowi

Każda propozycja mieści się na kilku linijkach:

1. nazwa i jedno zdanie, na czym polega;
2. **próbka:** pierwsze 3–5 zdań, które zobaczy czytelnik;
3. co czytelnik robi i z czym wychodzi;
4. z czego bierze przykład (wpis z banku albo karta źródła);
5. czym różni się od ostatnich materiałów;
6. ryzyko.

Zarekomenduj jedną i powiedz dlaczego. Decyduje trener. Próbka jest obowiązkowa: opis formy brzmi dobrze prawie zawsze, a próbka szybko pokazuje, czy pomysł żyje.

## Krok 6. Zapisz decyzję

1. `materialy/NNN-nazwa/karta.md`: pytanie, odbiorca, efekt, forma, **czym się różni**, ryzyko, odrzucone alternatywy.
2. Wiersz w [materialy/rejestr.csv](../../../materialy/rejestr.csv), potem `porownaj.py --sprawdz`.
3. W banku przykładów zmień „Użyte w” przy wpisach, które wejdą do materiału.
4. Nową formę albo wartość osi dopisz do katalogu dopiero wtedy, gdy trener ją wybrał.

Odrzucone alternatywy zostają w karcie. To gotowe pomysły na następny materiał.

## Czego nie robisz

- Nie zbierasz nowych źródeł. Gdy brakuje przykładu, wróć do skilla `bibliotekarz`.
- Nie piszesz całego scenariusza.
- Nie wybierasz za trenera.
