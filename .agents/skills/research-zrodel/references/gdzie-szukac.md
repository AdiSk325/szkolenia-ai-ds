# Gdzie szukać i jak zapisać

## Badania

- Google Scholar, Semantic Scholar, arXiv: zapytanie po angielsku z mechanizmem, nie z produktem („LLM hallucination citation fabrication study”, „generative AI productivity randomized field experiment”).
- Zawsze sprawdź, czy preprint ma wersję opublikowaną (DOI przez doi.org). Cytuj opublikowaną.
- Zapisz: autorzy, rok, czasopismo lub serwer, liczba uczestników, narzędzie i jego wersja w czasie badania, główna liczba.

## Dokumentacja narzędzi

- Microsoft Learn i Microsoft Support (Copilot Chat, Microsoft 365 Copilot, licencje).
- Dokumentacja dostawców: OpenAI, Anthropic, Google, GitHub (Copilot), VS Code, Databricks.
- Zapisz datę sprawdzenia i dokładną nazwę strony. Dokumentacja nie ma wersji, więc data jest jedynym śladem.

## Raporty

- Microsoft Work Trend Index, raporty firm doradczych, raporty dostawców (np. Anthropic Economic Index).
- Zawsze zapisz, kto zlecił i czy to ankieta (deklaracje) czy pomiar (logi, zadania).

## Doniesienia

- Media branżowe i ogólne, wpisy na blogach, notatki firm. Tylko jako ilustracja, nigdy jako dowód skuteczności.
- Doniesienie sprzed kilku tygodni sprawdzamy ponownie tuż przed szkoleniem.

## Prawo i bezpieczeństwo

- EUR-Lex (AI Act i rozporządzenia zmieniające), ISAP (polskie akty), UODO, wytyczne firmy (te ostatnie tylko od właściciela repo; nie zgadujemy).

## Benchmark szkoleń

Gdzie: kursy dostawców narzędzi (Microsoft Learn, Google, Anthropic, OpenAI Academy), uczelnie i platformy (Coursera, edX, DeepLearning.AI), polskie firmy szkoleniowe, programy wewnętrzne opisane publicznie.

### Format benchmarku

```markdown
# Benchmark: NN. Tytuł modułu (RRRR-MM-DD)

| Szkolenie | Kto prowadzi | Dla kogo | Czas | Co robi uczestnik | Link | Sprawdzone |
| --- | --- | --- | --- | --- | --- | --- |

## Co przejmujemy
- (konkret: ćwiczenie, kolejność, narzędzie, sposób pomiaru)

## Czego unikamy
- (konkret i dlaczego, odniesienie do kryterium, np. T3 albo U5)
```

## Wiersz w zrodla.md

```markdown
| Twierdzenie na slajdzie | Źródło (autor, tytuł, gdzie, data, link) | oznaczenie | Czego NIE mówi | RRRR-MM-DD |
```

## Tryb „wędka”

Pięć kategorii, w każdej osobno po polsku i po angielsku. Wynik zapisujemy w [docs/materialy-otwarte.md](../../../../docs/materialy-otwarte.md).

| Kategoria | Gdzie szukać (EN) | Gdzie szukać (PL) | Na co uważać |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | Microsoft Learn i adoption.microsoft.com, Anthropic Academy, OpenAI Academy, Google Workspace i Google Skills, dokumentacja GitHub, Databricks, Ollama | wersje pl-pl stron dostawców (często tylko interfejs), programy dostawców dla Polski (np. Google „Umiejętności Jutra”) | dostawca chwali swoje narzędzie; część treści wymaga płatnej licencji |
| Kursy i szkolenia | kursy uczelni i fundacji (Elements of AI), Hugging Face Learn, nagrania wykładów praktyków na YouTube | Elements of AI po polsku, kursy uczelni i fundacji (gov.pl, Digital Poland) | darmowy dostęp vs płatny certyfikat; wymagany Python |
| Podcasty | katalog Apple Podcasts, strony serwisów (np. rephonic.com) z datą ostatniego odcinka | to samo, zapytanie „podcast sztuczna inteligencja” | data ostatniego odcinka; sklonowany głos; długość |
| Wywiady i rozmowy | długie rozmowy z badaczami i praktykami (Lex Fridman, Dwarkesh Patel), z rozdziałami | polskie kanały rozmów na YouTube (np. didaskalia) | opinia jednej osoby, nie przegląd badań |
| Debaty | Open to Debate (dawniej Intelligence Squared U.S.), debaty uczelni | panele konferencyjne na YouTube | nagranie za paywallem (Munk Debates); panel to nie debata z głosowaniem |

Zapytania, które zadziałały w grudniu 2026: „Elements of AI kurs po polsku darmowy”, „Open to Debate AI debate”, „Scrum.org AI product owner podcast”, „Hugging Face Agents Course free”.
