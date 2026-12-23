---
id: "anthropic-2026-analityka-samoobslugowa"
tytul: "How Anthropic enables self-service data analytics with Claude"
autor: "Josh Cherry, Clement Peng, Johanne Jiao, Justin Leder, Chen Chang (Anthropic)"
data: "2026-06-03"
link: "https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude"
rodzaj: "badanie dostawcy"
sila: "średnia"
tematy: "skille, data-science"
jezyk: "EN"
dostep: "odczyt strony (streszczenie narzędzia, nie pełny tekst)"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-03-23"
surowka: ""
---

# How Anthropic enables self-service data analytics with Claude

## Co mówi

- Pytania analityczne do hurtowni danych: bez skilli najwyżej 21% poprawnych odpowiedzi na wewnętrznym teście, ze skillami stale ponad 95%.
- **Najważniejsze dla pytania „po co mi skill, skoro mam pliki”:** agent dostał możliwość przeszukiwania tysięcy plików SQL z dashboardów, transformacji i notebooków. Trafność zmieniła się o mniej niż punkt. W około 80% błędnych odpowiedzi właściwa odpowiedź była w tych plikach. Brakowało porządku, a nie dostępu.
- Skill prowadzi agenta: najpierw wspólne definicje miar, potem opis tabel z pułapkami, na końcu kontrola. Zawiera też gotowe wzorce analiz.
- Bez utrzymania trafność spadła z ok. 95% do ok. 65% w miesiąc. Dlatego skille leżą w tym samym repo co modele danych, a ok. 90% zmian w modelach zawiera też zmianę w skillu.
- Otwarty problem: odpowiedź błędna, ale wiarygodna, której nikt nie podważa.

## Czego nie mówi

- Dostawca mierzy własny produkt na własnym teście, którego nie opublikował.
- Wzrost z 21% do 95% nie jest zasługą samych plików SKILL.md. Zespół uporządkował też dane i definicje miar.
- Dotyczy pytań do hurtowni danych, a nie przenoszenia notebooka na nowy zbiór.
