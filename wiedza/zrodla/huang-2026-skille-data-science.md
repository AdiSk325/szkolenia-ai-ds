---
id: "huang-2026-skille-data-science"
tytul: "Do LLM-Generated Skills Make Better AI Data Scientists? A Component Ablation Across Data-Science Workflows"
autor: "Wei-Jung Huang"
data: "2026-07-08"
link: "https://arxiv.org/abs/2607.07504"
rodzaj: "badanie"
sila: "średnia"
tematy: "skille, data-science"
jezyk: "EN"
dostep: "pełny tekst bez dodatków"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-12-23"
surowka: "szkolenia-ai/baza-wiedzy/surowka/2607.07504.pdf"
---

# Do LLM-Generated Skills Make Better AI Data Scientists? A Component Ablation Across Data-Science Workflows

## Co mówi

- Jedyne znalezione badanie wprost o skillach w data science: 56 zadań (czyszczenie danych, SQL, statystyka, raport), 9 konfiguracji modeli, 7560 uruchomień.
- Skille napisane przez AI bez udziału człowieka nie poprawiły wyniku: 67,5% z pełnym skillem, 68,3% bez niego.
- Skill o zupełnie innym temacie, ale tej samej długości, dał podobny wynik (66,9%).
- Pełny skill zużywał ok. 4,5 raza więcej tokenów wejściowych.

## Czego nie mówi

- Skille pisało AI w jednym podejściu, bez poprawek i bez wiedzy o firmie. Skilla napisanego przez eksperta autor nie testował i sam to zaznacza.
- Treść doklejano do prompta. Badanie nie sprawdza wczytywania na żądanie ani skryptów.
- Zadania były typowe (Titanic, Iris), więc modele znały je bez pomocy. Część modeli jest starsza.
