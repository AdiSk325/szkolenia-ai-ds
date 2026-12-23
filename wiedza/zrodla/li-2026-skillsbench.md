---
id: "li-2026-skillsbench"
tytul: "SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks"
autor: "Xiangyi Li, Yimin Liu, Wenbo Chen i in."
data: "2026-06-14 (wersja 4)"
link: "https://arxiv.org/abs/2602.12670"
rodzaj: "benchmark"
sila: "średnia"
tematy: "skille"
jezyk: "EN"
dostep: "pełny tekst, wybrane rozdziały i dodatki"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-12-23"
surowka: "szkolenia-ai/baza-wiedzy/surowka/2602.12670.pdf"
---

# SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks

## Co mówi

- 87 zadań z 8 dziedzin, 18 zestawów modelu i narzędzia. Skille dobrane przez ludzi podniosły średni odsetek zaliczonych zadań z 33,9% do 50,5%.
- Największy zysk w naukach przyrodniczych (+28,8 pkt proc.), w programowaniu +11,6. Pomaga wiedza o konkretnej procedurze, której model nie zna.
- Skill napisany przez samego agenta przed zadaniem **pogorszył** wynik o 8,1–11,5 pkt proc. względem pracy bez skilla (3 zestawy).
- Krótkie i średnie skille dały +19,0 i +21,5 pkt proc., wyczerpujące tylko +0,7 (ale to zaledwie 5 zadań).
- W zadaniach z największym zyskiem powtarzały się: gotowy skrypt z dobrymi ustawieniami domyślnymi, wskazane źródło danych i jego dziwactwa, dokładny format wyniku, precyzyjny opis.
- W 13 z 87 zadań skill zaszkodził, zwykle dlatego, że narzucał za ciężką procedurę albo nie mówił, kiedy go nie używać.

## Czego nie mówi

- Starsze omówienia podają inne liczby (84 zadania, +16,2), bo opisują wcześniejszą wersję pracy.
- Skille były dopasowane do zadań. W zwykłej pracy trzeba je dopiero znaleźć: [liu-2026-skille-w-terenie](liu-2026-skille-w-terenie.md).
- Zadania bez mierzalnej różnicy między warunkami odrzucano, więc zysk może być zawyżony.
- W prześledzonych próbach z Codexem i Gemini CLI agent w 10 z 12 przypadków w ogóle nie użył skilla, który sam napisał. Słaby wynik to więc nie tylko kwestia treści.
- Autorzy przyznają, że część zysku może pochodzić z samego dodatkowego kontekstu. Nie porównali skilla z tą samą treścią wklejoną do prompta.
