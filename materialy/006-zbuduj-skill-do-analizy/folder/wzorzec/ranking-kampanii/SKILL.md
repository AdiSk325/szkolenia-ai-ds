---
name: ranking-kampanii
description: Układa kolejność telefonów w kampanii bankowej na podstawie danych z poprzednich telefonów. Użyj, gdy przychodzi nowy plik z kampanią albo ktoś pyta, do kogo dzwonić najpierw.
---

# Ranking klientów do kampanii telefonicznej

Zespół zdąży zadzwonić tylko do części klientów. Szukamy tych, którzy najczęściej się zgodzą, korzystając wyłącznie z tego, co wiemy **przed** telefonem.

## Kroki

1. Uruchom `python scripts/sprawdz_dane.py DANE.csv`. Jeśli wypisze „DO DECYZJI”, przerwij i zapytaj człowieka. Odpowiedź dopisz do `assets/kolumny.csv` i uruchom skrypt jeszcze raz.
2. Zapytaj, do ilu klientów zespół zdąży zadzwonić. Bez odpowiedzi przyjmij 500 i napisz o tym w raporcie.
3. Uruchom `python scripts/podziel.py DANE.csv praca/`.
4. Naucz model na `praca/uczenie.csv`. Zapisz `praca/wyniki.csv` z kolumnami `id` i `wynik` dla każdego wiersza z `praca/test.csv`.
5. Uruchom `python scripts/ocen.py praca/ --ile LICZBA`.
6. Napisz raport według `assets/raport.md`.

## Czego nie zmieniasz

- Podziału danych i sposobu liczenia wyniku. Nie pisz własnych wersji tych skryptów.
- `klucz.csv` otwiera tylko `ocen.py`.
- Kolumn oznaczonych „nie” w `assets/kolumny.csv` nie przywracasz.

## Co wybierasz samodzielnie

- Model i cechy zbudowane z dostępnych kolumn. Zacznij od czegoś prostego i porównuj na części danych uczących, a nie na teście.
- Segmenty, które warto pokazać, i sposób opowiedzenia wyniku.

## Kiedy przerywasz i pytasz

- Pojawia się kolumna albo wartość, której nie ma w opisie.
- `ocen.py` wypisuje „UWAGA”.
- Odsetek zgód zmienił się ponad dwukrotnie w porównaniu z poprzednią kampanią albo między częścią uczącą a testem.

Podaj, co widzisz, jakie są możliwości i co proponujesz. Nie wybieraj po cichu.

## Pułapki, które już się zdarzyły

- **`duration` to długość rozmowy.** Świetnie przewiduje wynik, ale przed telefonem jej nie znamy.
- **Plik nie ma pełnej daty, ale jest ułożony od najstarszych telefonów.** Nie sortuj go i nie mieszaj przed podziałem.
- **Brak wcześniejszego kontaktu bywa zapisany liczbą**, np. -1 w `pdays`. W innym pliku to może być inna liczba.
- **Pusty `pdays` nie zawsze znaczy, że kontaktu nie było.** W danych z 2009 roku część klientów ma tylko nieznaną liczbę dni. O wcześniejszym kontakcie mówi `previous`.

## Gotowe, gdy

- raport podaje wynik na tle średniej, a nie sam wynik;
- każda decyzja człowieka jest w raporcie;
- raport mówi, co zmieniło się względem poprzednich danych.
