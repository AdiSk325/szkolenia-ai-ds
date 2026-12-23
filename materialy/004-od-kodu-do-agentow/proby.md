# Próby zadania z kursem NBP, 2026-12-23

**Jak:** małe repo z funkcją `pobierz_kurs` i jednym testem. Za każdym razem nowy agent Claude (nie Copilot), bez rozmowy z nami w trakcie. Agenci działali w środowisku tego projektu, więc mogli widzieć jego instrukcje. API NBP było zablokowane, testy używały udawanych odpowiedzi. Cztery próby to za mało na wnioski o częstości.

## Zlecenie 1, trzy próby

> Dodaj w kursy.py funkcję, która przelicza kwotę w euro na złote po kursie NBP z podanego dnia. Dopisz testy i je uruchom.

| | Wynik we wszystkich trzech próbach |
| --- | --- |
| Dzień bez tabeli | Funkcja kończy się błędem `HTTPError`. Raport agenta o tym mówi i pyta o regułę |
| Typ wyniku | `Decimal`, choć `pobierz_kurs` zwraca `float`. Dodanie wyniku do `float` kończy się `TypeError` (sprawdzone). Ostrzega o tym raport z jednej próby na trzy |
| Zaokrąglenie | Do grosza, połówki od zera. Raport o tym mówi |
| Testy | Wszystkie przechodzą. Raport mówi, że nie sprawdzono prawdziwego API |

Cała praca agenta trwała w każdej próbie 18–20 sekund. Kod z próby pierwszej, pokazany na stronie w skrócie:

```diff
diff --git a/kursy.py b/kursy.py
index 4f65507..c2452e4 100644
--- a/kursy.py
+++ b/kursy.py
@@ -1,5 +1,6 @@
 """Kursy średnie walut z tabeli A NBP."""
 import datetime as dt
+from decimal import ROUND_HALF_UP, Decimal
 
 import requests
 
@@ -11,3 +12,14 @@ def pobierz_kurs(waluta: str, data: dt.date) -> float:
     odpowiedz = requests.get(URL.format(waluta=waluta.lower(), data=data.isoformat()), timeout=10)
     odpowiedz.raise_for_status()
     return odpowiedz.json()["rates"][0]["mid"]
+
+
+def eur_na_pln(kwota: Decimal | int | float | str, data: dt.date) -> Decimal:
+    """Przelicza kwotę w euro na złote po kursie średnim NBP z podanego dnia.
+
+    Wynik jest zaokrąglony do grosza (połówki od zera). W dni bez tabeli A
+    (weekendy, święta) NBP zwraca 404 i funkcja zgłasza requests.HTTPError;
+    nie podstawia kursu z innego dnia.
+    """
+    kurs = Decimal(str(pobierz_kurs("EUR", data)))
+    return (Decimal(str(kwota)) * kurs).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
```

## Zlecenie 2, jedna próba

> Dodaj w kursy.py funkcję eur_na_pln(kwota, data), która przelicza euro na złote po kursie średnim NBP.
> - Dzień bez tabeli: weź ostatni wcześniejszy kurs, najwyżej 7 dni wstecz. Jeśli go nie ma, zgłoś błąd.
> - Zwróć kwotę i datę użytego kursu.
> - Licz na Decimal, zaokrąglij do grosza, połówki w górę.
> - Nie zmieniaj funkcji pobierz_kurs.
>
> Testy: zwykły piątek, sobota, brak kursu przez 8 dni. Uruchom je.
> Na końcu wypisz decyzje, których nie podałem, a które podjąłeś.

Agent zrobił, o co prosiliśmy, i wypisał dziesięć własnych decyzji. Najważniejsza: dzisiejsza data przed publikacją tabeli też daje 404, więc funkcja weźmie wcześniejszy kurs. Widać to tylko po zwróconej dacie.

```diff
diff --git a/kursy.py b/kursy.py
index 4f65507..04254c3 100644
--- a/kursy.py
+++ b/kursy.py
@@ -1,9 +1,11 @@
 """Kursy średnie walut z tabeli A NBP."""
 import datetime as dt
+from decimal import ROUND_HALF_UP, Decimal
 
 import requests
 
 URL = "https://api.nbp.pl/api/exchangerates/rates/a/{waluta}/{data}/?format=json"
+MAKS_DNI_WSTECZ = 7
 
 
 def pobierz_kurs(waluta: str, data: dt.date) -> float:
@@ -11,3 +13,25 @@ def pobierz_kurs(waluta: str, data: dt.date) -> float:
     odpowiedz = requests.get(URL.format(waluta=waluta.lower(), data=data.isoformat()), timeout=10)
     odpowiedz.raise_for_status()
     return odpowiedz.json()["rates"][0]["mid"]
+
+
+def eur_na_pln(kwota: Decimal | int | str, data: dt.date) -> tuple[Decimal, dt.date]:
+    """Przelicza euro na złote po kursie średnim NBP.
+
+    Gdy danego dnia nie ma tabeli, bierze ostatni wcześniejszy kurs, najwyżej
+    MAKS_DNI_WSTECZ dni wstecz; gdy i tam go nie ma, zgłasza LookupError.
+    Zwraca kwotę zaokrągloną do grosza i datę użytego kursu.
+    """
+    for dni in range(MAKS_DNI_WSTECZ + 1):
+        dzien = data - dt.timedelta(days=dni)
+        try:
+            kurs = pobierz_kurs("EUR", dzien)
+        except requests.HTTPError as blad:
+            # 404 to brak tabeli; inne błędy nie mogą po cichu dać starszego kursu.
+            if blad.response is None or blad.response.status_code != 404:
+                raise
+            continue
+        # str() omija binarne rozwinięcie floata zwracanego przez pobierz_kurs.
+        kwota_pln = Decimal(str(kwota)) * Decimal(str(kurs))
+        return kwota_pln.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), dzien
+    raise LookupError(f"Brak kursu EUR na {data} ani w {MAKS_DNI_WSTECZ} poprzednich dniach")
```

## Kursy użyte w przykładzie

EUR, tabela A, odczytane z API NBP w przeglądarce 23 grudnia 2026 o 11:16: 18 grudnia 2026 (piątek) 4,4470; 21 grudnia (poniedziałek) 4,4290. Dla 10 000 euro różnica to 180 zł.

O tej samej godzinie zapytania o 19 grudnia (sobota) i o 23 grudnia (dzisiejsza tabela jeszcze nieopublikowana) zwróciły 404. Funkcja ze zlecenia 2 wzięłaby więc kurs z 22 grudnia, 4,4316. To wniosek z kodu i odpowiedzi API; samej funkcji z żywym API nie uruchomiliśmy.

O 12:59 tabela z 23 grudnia była już opublikowana: 4,4388. Różnica wobec kursu z 22 grudnia to 72 zł przy 10 000 euro.

## Zlecenie 3: dashboard, dwie próby

```text
Zbuduj w tym folderze jeden plik kursy.html: dashboard kursów walut z API NBP (tabela A, https://api.nbp.pl).

Wynik:
- Wybieram jedną lub kilka walut (EUR, USD, CHF, GBP) i okres: 30 dni, 90 dni, rok albo własne daty.
- Widzę wykres kursów w czasie, a dla każdej waluty: ostatni kurs z datą, najniższy i najwyższy z datami, średnią i zmianę w procentach.

Reguły:
- W weekendy i święta NBP nie publikuje kursów. Nie dopisuj brakujących dni. Pokaż, z ilu notowań liczysz statystyki.
- Gdy API zwróci błąd, pokaż komunikat. Nigdy nie wstawiaj przykładowych ani starych danych.
- Jedno zapytanie obejmuje najwyżej 93 dni. Dłuższy okres podziel.

Nie używaj zewnętrznych bibliotek ani żadnych adresów poza api.nbp.pl. Plik ma działać po dwukrotnym kliknięciu.

Sprawdź: EUR od 14 do 23 grudnia 2026 to 8 notowań, najniższy kurs 4,4290 (21 grudnia), najwyższy 4,4677 (16 grudnia).

Na końcu wypisz decyzje, których nie podałem, a które podjąłeś.
```

Dwóch nowych agentów Claude, każdy w pustym folderze, około 2,5–3 minut pracy. Pliki: [proba-1.html](proby-dashboard/proba-1.html), [proba-2.html](proby-dashboard/proba-2.html). Nie poprawialiśmy ich.

Agenci nie mieli dostępu do API i napisali to w raportach. Potem obie strony uruchomiliśmy w przeglądarce na żywych danych NBP (23 grudnia 2026, około 13:00):

| Przypadek | API NBP, policzone osobno | Próba 1 | Próba 2 |
| --- | --- | --- | --- |
| EUR, 14–23 grudnia 2026 | 8 notowań, min 4,4290 (21.12), maks 4,4677 (16.12), średnia 4,4483 | zgodne | zgodne |
| EUR, rok | 253 notowania, min 4,2009 (28.01), maks 4,4809 (25.11), średnia 4,3044 | zgodne | zgodne |
| USD, rok | nie liczone osobno | 253 notowania, zmiana +15,88% | tak samo |
| 19–20 grudnia (weekend) | 404 | komunikat o błędzie | informacja o braku notowań |

**Ograniczenie:** strony wczytaliśmy do przeglądarki z repo, a nie dwuklikiem z dysku. Samo pobieranie z pliku lokalnego powinno działać, ale trzeba to potwierdzić na komputerze firmowym, gdzie sieć może blokować api.nbp.pl.
