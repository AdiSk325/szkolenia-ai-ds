# Licencje grafik

Używamy obrazów w materiałach wewnętrznych firmy (talia, nagranie, handout), czyli komercyjnie, i często je zmieniamy (przycięcie, tekst na zdjęciu). Dlatego licencja musi pozwalać na jedno i drugie. Treść licencji Pexels i Unsplash sprawdzona 14.12.2026 na ich stronach; przy wątpliwości otwórz je ponownie.

## Dozwolone

| Kod w `grafiki.yaml` | Licencja | Podpis | Zmiany | Uwagi |
| --- | --- | --- | --- | --- |
| `PD` | domena publiczna (w tym „Public Domain Mark”, dzieła rządu USA, „no known restrictions”) | niewymagany, dajemy w appendixie | tak | zapisz, na jakiej podstawie (wiek dzieła, autor rządowy) |
| `CC0` | CC0 1.0 | niewymagany, dajemy w appendixie | tak | |
| `CC-BY` | CC BY 2.0–4.0 | **wymagany**: autor, tytuł, licencja z linkiem, źródło, informacja o zmianach | tak, z informacją | podpis na slajdzie i w appendixie |
| `CC-BY-SA` | CC BY-SA 2.0–4.0 | **wymagany** jak wyżej | tak, ale zmieniony obraz (mem, kolaż z obrazu) dziedziczy BY-SA | sam slajd z obrazem obok tekstu nie jest adaptacją; mem jest |
| `Pexels` | licencja Pexels | niewymagany, dajemy w appendixie | tak | nie wolno: pokazywać rozpoznawalnych osób w złym świetle, sugerować poparcia osoby lub marki, sprzedawać niezmienionej kopii, wrzucać do innych banków |
| `Unsplash` | licencja Unsplash (nie Unsplash+; w karcie `premium: false` i `unsplash_id`) | niewymagany, dajemy w appendixie | tak | nie wolno budować z nich konkurencyjnego serwisu |
| `MIT`, `ISC` | ikony z pakietów npm | plik licencji pakietu w `materialy/grafiki/LICENCJE/` | tak | |

## Tylko bez zmian

| Kod | Licencja | Kiedy można |
| --- | --- | --- |
| `CC-BY-ND` | CC BY-ND | obraz w całości, bez przycięcia, tekstu i zmiany koloru; w praktyce rzadko pasuje do kadru 16:9 |

## Odrzucamy

- Wszystko z `NC` (CC BY-NC, BY-NC-SA, BY-NC-ND): szkolenie w firmie to użycie komercyjne.
- „Free for personal use”, „editorial use only”, Unsplash+, płatne banki, licencje „na stronie autora” bez tekstu.
- Brak licencji albo licencja niejasna, także „znalezione w internecie”, kopie na Pinterest, wyniki Grafiki Google.
- Klatki z filmów i seriali, gotowe memy i GIF-y z serwisów: w Polsce nie ma amerykańskiego „fair use”, a prawo cytatu (art. 29 ustawy o prawie autorskim) wymaga celu cytatu, nie ozdoby slajdu.
- Logo i znaki towarowe jako ozdoba kadru. Zrzut ekranu narzędzia, o którym uczymy (S5), to inna sytuacja: to dokumentacja, nie grafika z tego skilla.

## Wizerunek

Zdjęcie z rozpoznawalną osobą bez nazwiska: tylko w neutralnym kontekście (pracuje, je, czyta), nigdy jako bohater żartu ani mema. Osoba z nazwiskiem (naukowiec, autor cytatu): zdjęcie z Commons z licencją, podpis z nazwiskiem fotografa. W razie wątpliwości wybierz dłonie, przedmiot albo plecy.

## Podpis (TASL)

Tytuł, Autor, Źródło, Licencja, plus zmiany:

> „Two-tier wedding cake”, fot. Jan Kowalski, Wikimedia Commons, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/), przycięte i przyciemnione.

Na slajdzie wersja krótka: „Fot. Jan Kowalski, CC BY-SA 4.0, Wikimedia Commons”. `grafiki.py podpisy` składa obie wersje z karty.
