# Plan slajdów: 00. Dlaczego (nie) AI?

Prezentacja v4: [PDF](v4/prezentacja-v4.pdf), [HTML](v4/prezentacja-v4.html), [notatki prowadzącego](v4/notatki-prowadzacego-v4.md), [pliki źródłowe](v4/zrodlo/). Zasady: tekst na slajdach głównych co najmniej 40 px, pełne źródła w notatkach, oznaczenie źródła na slajdzie przy każdej liczbie.

| # | Blok | Myśl slajdu | Kadr | Źródło i oznaczenie | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Otwarcie | Wyjdziesz z zadaniem kotwicą, pierwszą próbą i planem dla zespołu | okładka z paskiem agendy | | v4, [data] |
| 2 | Pokaz | Poniedziałek, 9:40: notatka po spotkaniu w 90 sekund | nagranie | | nagranie do zrobienia |
| 3 | Pytanie | Kiedy ostatnio zrobiłeś to ręcznie? | kadr z pytaniem | | v4 |
| 4 | Reguła | Spróbuj z AI. Zostań, jeśli wygrywa. | kadr z regułą | | v4 |
| 5 | Dowód | Od kartki do fabryki dowodów | jedna oś czasu | Tao i in. [badanie], Scientific American [doniesienie], Lean FRO [raport] | v4 |
| 6 | Nawias | W zasięgu AI lepiej, tuż za granicą gorzej | dwie liczby | Dell'Acqua i in. [badanie] | v4 |
| 7 | Nawias | Odczucie to nie pomiar | wykres poglądowy | METR [badanie] | v4 |
| 8 | Nawias | Gdzie odpuszczam AI świadomie | 4 sytuacje | | v4 |
| 9 | Narzędzie | Co ma Twój Copilot Chat, a czego nie | dwie kolumny | Microsoft Learn [dokumentacja] | v4, nowy |
| 10 | Narzędzie | Ta sama prośba, dwa wyniki | nagranie 60 s | | nagranie do zrobienia |
| 11 | Ćwiczenie 1 | Pierwsza próba na Twoim zadaniu | 3 kroki | | v4, nowy |
| 12 | Zespół | Drabina, po której pójdzie Twój zespół | drabina modułów | [mapa programu](../../../docs/mapa-programu.md) | v4, nowy |
| 13 | Lider | Jedno pytanie do zespołu na każdą obawę | 3 kafle | | v4 |
| 14 | Wezwanie | Trzy kroki przed modułem 01 | 3 kroki i pakiet startowy | | v4, [link] |
| 15 | Klamra | Maszyna sprawdziła dowód; Ty podpisujesz wynik | zdanie | | v4 |

## Appendix

Riemann (szczegóły), #hashtag jako własny skill (moduły 03 i 04), łańcuch od notatki do decyzji, Shopify i Duolingo (moduł 05), mój przykład, pytania po Riemannie, badania w liczbach, Microsoft WTI, przestroga MIT, zielone, żółte, czerwone, galeria, plan na 30 dni, źródła.

## Pliki

- `v4/prezentacja-v4.pdf`: 29 stron 16:9 (15 głównych + appendix), bez notatek.
- `v4/prezentacja-v4.html`: wszystkie slajdy na jednej stronie (fonty z Google Fonts, potrzebny internet).
- `v4/notatki-prowadzacego-v4.md`: notatki z każdego slajdu, z minutami, pytaniami do sali i źródłami.
- `v4/zrodlo/`: `deck.json` (kolejność, sekcje), `deck.css`, `slides/*.html` (jeden slajd na plik, 1920×1080, notatki w `<aside>`).
- `v3/` i `archiwum-v1/`: poprzednie wersje do porównania. Nie używać na szkoleniu.

Eksport po zmianach w `v4/zrodlo/` (skrypty w generatorze projektu, `generator/deck-export/`):

```bash
python build.py moduly/00-dlaczego-nie-ai/slajdy/v4/zrodlo v4 moduly/00-dlaczego-nie-ai/slajdy/v4
node pdf.js $PWD/moduly/00-dlaczego-nie-ai/slajdy/v4/prezentacja-v4.html $PWD/moduly/00-dlaczego-nie-ai/slajdy/v4/prezentacja-v4.pdf
```
