> Eksport z dokumentu w Claude: https://claude.ai/artifact/J4XW2FFXuoKZ5fPeq9EKHW (stan na 12.12.2026). Wersja żywa jest pod linkiem; ten plik to kopia do pracy w repo.

# Weryfikacja faktów i źródeł: AI 101

Dec 12, 2026 · @Adrian

Wszystkie liczby na slajdach modułu 01 mają źródło otwarte 12 grudnia 2026. Dwie rzeczy wymagały korekty: brzmienie art. 4 AI Act zmieniło się w lipcu 2026, a Copilot Chat bez licencji w Outlooku widzi skrzynkę i kalendarz, co koryguje też moduł 00.

## Werdykty

| Twierdzenie | Werdykt | Oznaczenie |
| --- | --- | --- |
| Halucynacje: 75% i 26% błędów | trzyma się, z zastrzeżeniem: dostawca o własnych modelach | badanie dostawcy |
| Zmyślone przypisy: 55% i 18% | trzyma się | badanie |
| Halucynacje prawne: 69–88% | trzyma się | badanie |
| Poszarpana granica: +32% jakości, −19 pp | trzyma się; publikacja w Organization Science, marzec 2026 | badanie |
| Tokeny jako przyczyna błędów liczenia | do osłabienia: jeden z powodów, nie jedyny | badanie |
| Mata v. Avianca: 5000 USD kary | trzyma się | doniesienie, dokument sądowy |
| Copilot Chat bez licencji od 15.04.2026 | trzyma się, z uzupełnieniem o Outlooka | dokumentacja |
| Wyszukiwanie w sieci w Copilot Chat | trzyma się | dokumentacja |
| AI Act, art. 4 | do poprawy w karcie źródeł: nowe brzmienie od 27.07.2026 | dokumentacja |

## Halucynacje: „zgadywanie się opłaca”

[OpenAI, 5 września 2025, „Why language models hallucinate”](https://openai.com/index/why-language-models-hallucinate/) (Kalai, Nachum, Vempala, Zhang i in., arXiv 2509.04664). Trening na przewidywaniu słów nie ma etykiet prawda / fałsz, a testy liczące tylko trafienia nagradzają zgadywanie zamiast „nie wiem”. Test SimpleQA: o4-mini odmawia w 1%, trafia w 24%, myli się w 75%; gpt-5-thinking-mini odmawia w 52%, trafia w 22%, myli się w 26%.

Zastrzeżenie na slajdzie: „badanie dostawcy”. To OpenAI o własnych modelach, krótkie pytania o fakty bez wyszukiwania.

## Zmyślone przypisy: 55% i 18%

[Walters i Wilder, Scientific Reports 13, 7 września 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484980). 84 prace, 636 przypisów. Zmyślone: 55% w GPT-3.5 (122 z 222) i 18% w GPT-4 (ok. 74 z 414). Tytuł slajdu v1 „Co piąty przypis zmyślony” był sprzeczny z liczbą 55%; poprawiony w v2.

## Halucynacje w pytaniach prawnych: 69–88%

[Dahl, Magesh, Suzgun, Ho, „Large Legal Fictions”, Journal of Legal Analysis 16 (2024)](https://law.stanford.edu/publications/large-legal-fictions-profiling-legal-hallucinations-in-large-language-models). Konkretne pytania o losowe orzeczenia sądów federalnych USA: od 69% (ChatGPT 3.5) do 88% (Llama 2). Stare modele i prawo USA: tylko w notatce, jako ilustracja.

## Poszarpana granica

Dell'Acqua i in., Organization Science, [marzec 2026 według Harvard D^3](https://aiinstitute.hbs.edu/back-to-the-beginnings-of-ai-at-work/) (DOI 10.1287/orsc.2025.21838; preprint SSRN 2023): +12,2% zadań, ok. 25% szybciej, +32% jakości. −19 pp tuż za granicą zweryfikowane w module 00. Karta źródeł podawała rok 2025: poprawione.

## Liczenie słów i liter

[Fu i in., arXiv 2412.18626, grudzień 2024](https://arxiv.org/abs/2412.18626v1). Błędy rosną z liczbą powtarzających się liter i długością słowa, a nie z częstością słowa w danych. Wcześniejsze prace wskazywały tokenizację. Na slajdzie: „to jeden z powodów”.

## Mata v. Avianca

[Sąd federalny USA (S.D.N.Y.), 22 czerwca 2023](https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc.): 5000 USD kary solidarnie dla dwóch prawników i kancelarii za pismo z orzeczeniami wymyślonymi przez ChatGPT i trwanie przy nich po pytaniach sądu.

## Copilot Chat bez licencji

- Od 15 kwietnia 2026 użytkownicy bez licencji Microsoft 365 Copilot nie mają Copilota w Word, Excel, PowerPoint i OneNote. Zostaje Copilot Chat w przeglądarce i w aplikacji Microsoft 365 Copilot, agenci Word, Excel i PowerPoint w tej aplikacji oraz Copilot w Outlooku ([Purdue IT](https://it.purdue.edu/newsroom/articles/260403-microsoft-removes-in-app-copilot-chat-features-for-non-licensesd-users.php)).
- [Microsoft Support, „Use Copilot Chat in Microsoft 365 apps”](https://support.microsoft.com/topic/use-copilot-chat-in-microsoft-365-apps-676db5e8-9568-4bdb-bf0b-e207e29e056b): bez dodatkowej licencji w Outlooku można pytać o skrzynkę, kalendarz i spotkania w ograniczonym zakresie. **Korekta dla modułu 00:** slajd „drabina” mówi, że Copilot Chat bez licencji nie ma dostępu do maili i spotkań. W Outlooku ma, w ograniczonym zakresie.
- [Microsoft Learn, web search](https://learn.microsoft.com/copilot/plan/manage-public-web-access): wyszukiwanie domyślnie włączone, administrator może je wyłączyć, użytkownik ma przełącznik. Do Bing trafia kilka słów zapytania wygenerowanego z promptu, nie cały prompt ani pliki. Prompty i odpowiedzi zostają w granicach usługi Microsoft 365 i nie trenują modeli.

## AI Act, art. 4

Art. 4 Rozporządzenia 2024/1689 obowiązywał od 2 lutego 2025 i wymagał „wystarczającego poziomu” kompetencji w zakresie AI. [Rozporządzenie 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) (Digital Omnibus on AI), opublikowane 24 lipca 2026, w mocy od 27 lipca 2026 ([White & Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act)), zmienia go na obowiązek wspierania rozwoju kompetencji, bez gwarancji poziomu u każdej osoby.

## Poprawki w materiałach

- [x] Tytuł slajdu o przypisach (v2)
- [x] Tokeny: „jeden z powodów” (v2)
- [x] Slajd appendixu o Copilot Chat z Outlookiem (v2)
- [x] Karta źródeł modułu 01: AI Act po zmianie, rok publikacji BCG, nowe źródła
- [ ] Moduł 00, slajd „drabina” i notatka: Copilot Chat w Outlooku widzi skrzynkę i kalendarz w ograniczonym zakresie
