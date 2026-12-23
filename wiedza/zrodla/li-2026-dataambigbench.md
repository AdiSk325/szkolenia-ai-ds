---
id: "li-2026-dataambigbench"
tytul: "DataAmbigBench: Benchmarking Ambiguity-Aware Reasoning in Data Analytics"
autor: "Li, Huang, Wang"
data: "2026-12-15"
link: "https://arxiv.org/abs/2612.24662"
rodzaj: "badanie"
sila: "średnia"
tematy: "decyzje-w-analizie, data-science"
jezyk: "EN"
dostep: "streszczenie z narzędzia; kluczowe liczby sprawdzone w tekście PDF"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-06-23"
surowka: ""
---

# DataAmbigBench: Benchmarking Ambiguity-Aware Reasoning in Data Analytics

## Co mówi

- 1600 niejednoznacznych pytań do danych, na przykład „jaki był zysk?”, gdy w tabeli jest zysk brutto i netto. Pięć mniejszych modeli.
- Bez podpowiedzi, że pytanie jest niejednoznaczne, modele pokazały więcej niż jedno odczytanie w 18–63% przypadków, zależnie od modelu.
- Z podpowiedzią znalazły średnio 75% właściwych odpowiedzi, bez niej 46%.
- Gdy brakujący warunek podano wprost, trafność wynosiła 83–95%. Kłopotem jest więc brak informacji, a nie samo liczenie.

## Czego nie mówi

- Modele nie mogły zadać pytania. Badanie mierzy, czy pokazały różne odczytania.
- Niejednoznaczność powstała przez usunięcie słów z jasnych pytań.
- Mniejsze modele, a oba warianty różniły się też formatem odpowiedzi.
