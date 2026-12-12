# Ćwiczenie 1: Model na moim komputerze

| | |
| --- | --- |
| Moduł | [11. Modele otwarte, lokalnie i on-prem: własna infrastruktura AI](../README.md) |
| Czas | 30 min |
| Forma | indywidualnie |
| Sprawdza cel | 2: uruchomić model otwartowagowy (np. Bielik, PLLuM, Gemma, Qwen) w LM Studio lub Ollama i połączyć się z nim przez lokalne API zgodne z OpenAI |
| Potrzebne | laptop z min. 16 GB RAM, instrukcja instalacji wysłana tydzień wcześniej, modele pobrane wcześniej (kilka GB) |

## Instrukcja dla uczestnika

1. Zainstaluj LM Studio (interfejs graficzny) albo Ollama (linia poleceń), jeśli nie zrobiłeś tego przed szkoleniem.
2. Pobierz polski model (Bielik lub PLLuM w rozmiarze, który zmieści się w pamięci) i jeden mały model innego dostawcy.
3. Zadaj obu to samo pytanie po polsku. Sprawdź zużycie pamięci i szybkość odpowiedzi.
4. Włącz lokalny serwer API i wyślij zapytanie z krótkiego skryptu albo z VS Code.

## Kryteria sukcesu

- [ ] Model odpowiada bez połączenia z internetem
- [ ] Skrypt dostał odpowiedź z lokalnego API

## Przebieg dla trenera

- **Przygotowanie:** Instrukcja instalacji LM Studio lub Ollama wysłana tydzień wcześniej, modele pobrane przed szkoleniem (kopia na dysku sieciowym), skrypt testowy do lokalnego API.
- **Na start:** „Za 30 minut odetniesz Wi-Fi, a model dalej będzie odpowiadał.”
- **W trakcie:** Pomagaj dobrać rozmiar modelu do pamięci: przy 16 GB RAM modele ok. 8–12B w kwantyzacji 4-bit.
- **Omówienie:** Kto uruchomił Bielika lub PLLuM? Jak szybko odpowiada? Pokaz skryptu z lokalnym API.

## Pomiar

Odsetek uczestników z działającym modelem i lokalnym API.

## Plan B

Słabe laptopy: wspólny serwer szkoleniowy z Ollama lub vLLM i Open WebUI.

## Pytania otwarte

- [ ] Materiały z pola „Potrzebne” przygotowane i sprawdzone na aktualnej wersji narzędzia
