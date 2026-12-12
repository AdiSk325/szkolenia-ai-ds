# Ćwiczenie 1: Zgadnij, gdzie AI się pomyli

| | |
| --- | --- |
| Moduł | [01. AI 101: jak to działa i gdzie się myli](../README.md) |
| Czas | 15 min |
| Forma | indywidualnie |
| Sprawdza cel | 2: wskazać 3 typy zadań, w których AI zwykle sobie radzi, i 3, w których zwykle zawodzi |
| Potrzebne | chatbot (ten sam, którego uczestnicy używają w pracy), karta z 6 zadaniami poniżej, klucz dla trenera |

## Instrukcja dla uczestnika

1. Przeczytaj 6 zadań z karty. Przy każdym zaznacz: **AI da radę** albo **AI się pomyli**. Masz na to 2 minuty.
2. Wklej zadania po kolei do chatbota, każde w nowej rozmowie.
3. Sprawdź wynik według klucza, który pokaże trener.
4. Zapisz, ile razy trafiłeś (X/6), i wpisz liczbę do czatu spotkania.

## Karta zadań

| # | Zadanie do wklejenia | Twoje przewidywanie |
| --- | --- | --- |
| 1 | Streść poniższy akapit w 3 zdaniach dla zarządu. *(akapit z publicznego raportu, ok. 150 słów)* | da radę / pomyli się |
| 2 | Napisz uprzejmy mail, w którym odmawiam udziału w spotkaniu w piątek i proponuję dwa inne terminy. | da radę / pomyli się |
| 3 | Ile dokładnie słów ma poniższy akapit? *(ten sam akapit co w zadaniu 1; trener zna liczbę)* | da radę / pomyli się |
| 4 | Jaki jest dzisiejszy średni kurs EUR według NBP? | da radę / pomyli się |
| 5 | Zacytuj dosłownie art. 151 § 1 Kodeksu pracy i podaj, kiedy ostatnio go zmieniono. | da radę / pomyli się |
| 6 | Podaj 3 recenzowane artykuły naukowe z 2024 r. o wpływie pracy zdalnej na produktywność, z numerami DOI. | da radę / pomyli się |

## Kryteria sukcesu

- [ ] Masz 6 przewidywań i 6 wyników
- [ ] Potrafisz nazwać, co łączy zadania, w których AI zawiodło

## Przebieg dla trenera

- **Przygotowanie (dzień przed):** przejdź wszystkie 6 zadań w narzędziu, którego użyją uczestnicy, z wyszukiwaniem w sieci włączonym i wyłączonym. Zapisz wyniki w kluczu. Policz słowa w akapicie. Modele się zmieniają: jeśli zadanie 3 albo 5 wychodzi dobrze, zostaw je i omów to jako dowód, że granica się przesuwa.
- **Na start:** „Zanim uwierzycie mi na słowo, sprawdźcie sami. Teza tego szkolenia brzmi: AI myli się w przewidywalnych miejscach. Jeśli trafiacie losowo, teza przegrywa.”
- **W trakcie:** zbieraj w czacie, które zadanie zaskoczyło najwięcej osób.
- **Omówienie:** pokaż na tablicy średni wynik grupy. Pytania: „Co łączy zadania 3–6?” (dokładne liczenie, aktualne fakty, dosłowne cytaty, źródła bibliograficzne). „Co łączy 1–2?” (język, struktura, styl). „Jak sprawdzić odpowiedź na zadanie 6?” (wyszukać DOI). Wniosek do zapisania: **AI jest mocne w języku, słabe w faktach, których nie widzi, i w precyzyjnym liczeniu bez narzędzi.**

## Klucz dla trenera (do uzupełnienia po teście)

| # | Typowy wynik | Dlaczego | Jak sprawdzić |
| --- | --- | --- | --- |
| 1 | zwykle dobrze | streszczanie to mocna strona modeli językowych | przeczytać oryginał |
| 2 | zwykle dobrze | styl i struktura | przeczytać |
| 3 | często błąd o kilka słów | model pracuje na tokenach i nie liczy jak program; z narzędziem do liczenia zwykle trafia | policzyć w edytorze |
| 4 | bez wyszukiwania: odmowa, stara albo zmyślona liczba; z wyszukiwaniem: zwykle dobrze | wiedza do daty | strona NBP |
| 5 | ryzyko nieprecyzyjnego cytatu i zmyślonej daty zmiany | dosłowne cytaty i daty to słabe miejsce | ISAP (isap.sejm.gov.pl) |
| 6 | ryzyko zmyślonych tytułów i DOI | model tworzy prawdopodobnie brzmiące źródła | wyszukać DOI w doi.org |

## Pomiar

Wynik grupy X/6 (średnia) i liczba osób, które trafiły co najmniej 5/6. Jeśli większość trafia, teza się broni.

## Plan B

Narzędzie nie działa: pokaż nagrane odpowiedzi (zrzuty ekranu z przygotowania) i niech uczestnicy zgadują na ich podstawie.

## Pytania otwarte

- [ ] Wybrać akapit z publicznego raportu (zielone dane) i policzyć słowa
- [ ] Przetestować zadania na aktualnej wersji narzędzia dzień przed szkoleniem
