---
id: "gao-2026-cykl-zycia-skilli"
tytul: "From Registry to Repository: How AI Agent Skills Are Written, Adapted, and Maintained"
autor: "Haoyu Gao, Jai Lal Lulla, Hong Yi Lin i in."
data: "2026-07-06 (wersja 2)"
link: "https://arxiv.org/abs/2607.00911"
rodzaj: "badanie"
sila: "średnia"
tematy: "skille"
jezyk: "EN"
dostep: "pełny tekst, bez bibliografii"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-12-23"
surowka: "szkolenia-ai/baza-wiedzy/surowka/2607.00911.pdf"
---

# From Registry to Repository: How AI Agent Skills Are Written, Adapted, and Maintained

Przykłady do opowiadania: [bank](../przyklady/gao-2026-cykl-zycia-skilli.md).

## Co mówi

- Przeanalizowano 18 463 skille z katalogu skills.sh i 23 199 skilli z repozytoriów projektów na GitHubie. Ręcznie opisano 180 skilli i zmiany w 444.
- **Kopiuje się raz i zostawia.** Z 2462 przejętych skilli o inżynierii oprogramowania 53% nikt potem nie zmienił. W 40% takich przypadków oryginał tymczasem zaktualizowano.
- **Skille tylko rosną.** W skillach pisanych na miejscu zmiany dodające przeważają nad usuwającymi 6,1 do 1.
- **Co się najczęściej starzeje:** opis zastosowania, ścieżki, nazwy, polecenia i wersje narzędzi.
- **Czego się prawie nie rusza:** reguł rozmowy z użytkownikiem, obserwowania pracy i reakcji na błędy. Autorzy radzą dopracować je na początku.
- Skille z repozytoriów projektów mają medianę 1114 tokenów, a 63% opisanych skilli zawiera reguły rozmowy z człowiekiem, np. zgodę przed scaleniem zmian.

## Czego nie mówi

- Opisuje, jak ludzie postępują, a nie, czy skille działają ani czy brak zmian szkodzi.
- Tylko otwarte repozytoria z co najmniej 10 gwiazdkami. Skille firmowe mogą żyć inaczej.
- Pochodzenie skilla ustalono po nazwie i podobieństwie tekstu, więc mocno przerobione kopie mogły umknąć.
