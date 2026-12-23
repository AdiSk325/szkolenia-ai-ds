---
id: "chen-2026-zanikanie-zasad"
tytul: "Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents"
autor: "Chen"
data: "2026-06-27"
link: "https://arxiv.org/abs/2606.22528"
rodzaj: "badanie"
sila: "średnia"
tematy: "skille, agenci-kodujacy"
jezyk: "EN"
dostep: "streszczenie z narzędzia; kluczowe liczby sprawdzone w tekście PDF"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-06-23"
surowka: ""
---

# Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents

## Co mówi

- Długą rozmowę agent co jakiś czas streszcza, żeby zmieściła się w pamięci. Autor sprawdził, co wtedy dzieje się z zasadami, w 1323 próbach na siedmiu modelach.
- Z pełną rozmową zasad nie złamano ani razu, po jednym streszczeniu w 30% prób.
- Gdy zasada przetrwała w streszczeniu, było to 0%, a gdy wypadła, 38%.
- Pomaga trzymać zasady poza rozmową i wczytywać je dosłownie po każdym streszczeniu.

## Czego nie mówi

- Symulowane środowisko i bardzo ciasny limit pamięci.
- Dotyczy zakazów, a nie zasad analizy danych.
- Nie sprawdza skilli.
