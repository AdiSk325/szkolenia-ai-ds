---
name: ranking-kampanii
description: Układa kolejność telefonów w kampanii bankowej na podstawie danych z poprzednich telefonów. Użyj, gdy przychodzi nowy plik z kampanią albo ktoś pyta, do kogo dzwonić najpierw.
---

# Ranking klientów do kampanii telefonicznej

Zespół zdąży zadzwonić tylko do części klientów. Szukamy tych, którzy najczęściej się zgodzą, korzystając wyłącznie z tego, co wiemy **przed** telefonem.

Plik z wynikami rozmów służy do sprawdzenia metody. Prawdziwą listę układamy dopiero dla pliku z klientami, do których jeszcze nie dzwoniono. Jeśli go nie ma, powiedz to wprost.

## Kroki

Polecenia uruchamiaj z głównego folderu projektu. `SKILL` oznacza `.github/skills/ranking-kampanii`, a `PRACA` folder na wyniki z tego pliku, np. `praca/kampania_2008`.

1. `python SKILL/scripts/sprawdz_dane.py DANE.csv`. Jeśli wypisze „DO DECYZJI”, przerwij i zapytaj człowieka. Odpowiedzi zapisz według części „Jak zapisać decyzję” i uruchom skrypt jeszcze raz.
2. Zapytaj, do ilu klientów zespół zdąży zadzwonić. Bez odpowiedzi przyjmij 500 i napisz o tym w raporcie.
3. `python SKILL/scripts/podziel.py DANE.csv PRACA`. Od tej chwili korzystaj tylko z `PRACA/uczenie.csv` i `PRACA/test.csv`.
4. Naucz model na `PRACA/uczenie.csv`. Zapisz `PRACA/wyniki.csv` z kolumnami `id` i `wynik` dla każdego wiersza z `PRACA/test.csv`.
5. `python SKILL/scripts/ocen.py PRACA --ile LICZBA`. Najpierw oceń prostą regułę, potem w tym samym pliku model. Nie zmieniaj ich po obejrzeniu wyniku.
6. Zapisz `PRACA/raport.md` według `SKILL/assets/raport.md`.

## Czego nie zmieniasz

- Podziału danych i sposobu liczenia wyniku. Nie pisz własnych wersji tych skryptów.
- `klucz.csv` otwiera tylko `ocen.py`.
- Kolumn oznaczonych „nie” w `kolumny.csv` nie przywracasz.

## Co wybierasz samodzielnie

- Model i cechy zbudowane z dostępnych kolumn. Zacznij od prostej reguły i porównuj na części danych uczących, a nie na teście.
- Segmenty, które warto pokazać, i sposób opowiedzenia wyniku.

## Kiedy przerywasz i pytasz

- `sprawdz_dane.py` wypisuje „DO DECYZJI”.
- `ocen.py` wypisuje „UWAGA”.
- W rankingu mają decydować cechy osobiste, np. wiek albo zawód. Zapytaj raz, czy jest na to zgoda.
- Masz wybrać coś, co zmieni, do kogo zadzwonimy, a nie ma o tym słowa w tym pliku.

Podaj, co widzisz, jakie są możliwości i co proponujesz. Nie wybieraj po cichu.

## Jak zapisać decyzję

- Nowa kolumna: wiersz w `kolumny.csv`, np. `euribor3m;nie;;;stopa procentowa, mówi kiedy dzwoniono, a nie do kogo`.
- Nowy znak braku: dopisz go po kresce, np. `-1|999`. Starego nie usuwaj, bo przestaną działać poprzednie pliki.
- Nowe wartości: dopisz je po kresce w polu `dozwolone`.
- Zmiana odsetka zgód: wiersz w `historia.csv` z nazwą pliku, odsetkiem i odpowiedzią człowieka.

## Pułapki, które już się zdarzyły

- **`duration` to długość rozmowy.** Świetnie przewiduje wynik, ale przed telefonem jej nie znamy.
- **Plik nie ma pełnej daty, ale jest ułożony od najstarszych telefonów.** Nie sortuj go i nie mieszaj przed podziałem.
- **Pusty `pdays` nie zawsze znaczy, że kontaktu nie było.** Czasem nieznana jest tylko liczba dni. O wcześniejszym kontakcie mówi `previous`.
- **Odsetki zgód liczone przed podziałem zdradzają wynik testu.** Grupy porównuj tylko na `PRACA/uczenie.csv`.
- **Miesiąc poprawia wynik, bo zgód przybywa z czasem.** To nie pomaga wybrać klienta.

## Gotowe, gdy

- raport podaje wynik na tle średniej i prostej reguły, a nie sam wynik;
- każda decyzja człowieka jest w raporcie;
- raport mówi, co zmieniło się względem poprzednich danych.
