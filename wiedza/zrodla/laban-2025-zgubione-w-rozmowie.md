---
id: "laban-2025-zgubione-w-rozmowie"
tytul: "LLMs Get Lost In Multi-Turn Conversation"
autor: "Laban, Hayashi, Zhou, Neville (Microsoft Research, Salesforce Research)"
data: "2025-05-09"
link: "https://arxiv.org/abs/2505.06120"
rodzaj: "badanie"
sila: "mocna"
tematy: "prompty"
jezyk: "EN"
dostep: "pełny tekst"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-12-23"
surowka: "szkolenia-ai/baza-wiedzy/surowka/2505.06120.pdf"
---

# LLMs Get Lost In Multi-Turn Conversation

## Co mówi

- Gdy wymagania były podawane po kawałku w rozmowie, 15 modeli wypadło średnio o 39% gorzej niż przy pełnym poleceniu od razu (ponad 200 tys. symulowanych rozmów).
- Główny kłopot to niestabilność: modele za wcześnie zgadują brakujące założenia i potem się ich trzymają.
- Dwie rady dla użytkowników: zacznij nową rozmowę zamiast ciągnąć nieudaną i zbierz wszystkie wymagania w jednym poleceniu („Consolidate before retrying”).
- Praca przedstawiona na ICLR 2026.

## Czego nie mówi

- Rozmowy były symulowane. Autorzy piszą, że nie są reprezentatywne dla rozmów ludzi z AI.
- Zadania miały sprawdzalny wynik, głównie techniczny. Mniej mówi o poprawianiu stylu maila.
- Modele z 2025 r. i starsze.
