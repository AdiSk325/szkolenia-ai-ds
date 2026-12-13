# Słownik pojęć AI

Żywy słownik cyklu. Rośnie razem ze szkoleniami: każde nowe pojęcie, które pada na sali, trafia tutaj, a konspekty modułów odsyłają do odpowiednich sekcji. Stan na 13 grudnia 2026 r.

Nazwy produktów i wersji modeli zmieniają się co kilka tygodni. Słownik uczy kategorii (czym jest model otwartowagowy, czym jest agent kodujący), a nazwy produktów podaje jako przykłady z datą sprawdzenia. Wersji modeli (np. numerów GPT czy Gemini) celowo nie wpisujemy.

## Spis treści

1. [Podstawy](#1-podstawy)
2. [Modele: duże, małe, otwarte, polskie](#2-modele-duże-małe-otwarte-polskie)
3. [Dostawcy i ich produkty](#3-dostawcy-i-ich-produkty)
4. [Sposoby dostępu do modeli](#4-sposoby-dostępu-do-modeli)
5. [Praca z modelem: prompty, instrukcje, skille](#5-praca-z-modelem-prompty-instrukcje-skille)
6. [Agenci i narzędzia do budowy agentów](#6-agenci-i-narzędzia-do-budowy-agentów)
7. [AI w kodowaniu](#7-ai-w-kodowaniu)
8. [Infrastruktura: chmura, on-prem, lokalnie](#8-infrastruktura-chmura-on-prem-lokalnie)
9. [Bezpieczeństwo, dane i prawo](#9-bezpieczeństwo-dane-i-prawo)
10. [Decyzje językowe](#10-decyzje-językowe)
11. [Jak rozwijać słownik](#11-jak-rozwijać-słownik)
12. [Źródła](#12-źródła)

Kolumna „Moduł” mówi, gdzie pojęcie pada po raz pierwszy i gdzie wraca.

## 1. Podstawy

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| AI, sztuczna inteligencja | Szeroka dziedzina. Na szkoleniach mówimy głównie o modelach językowych i narzędziach na nich zbudowanych | 01 |
| Zadanie kotwica | Jedno powtarzalne zadanie uczestnika (co tydzień, co najmniej 20 minut), na którym przez cały cykl sprawdza AI: z AI i bez AI, z pomiarem czasu i jakości. Pojęcie cyklu, nie branżowe | 00, 01, 04, 05, 12 |
| Model językowy, LLM | Model (Large Language Model) wytrenowany na ogromnej ilości tekstu, który przewiduje kolejne fragmenty tekstu na podstawie tego, co dostał. Z tej prostej zasady biorą się zarówno jego umiejętności, jak i błędy | 01 |
| Token | Kawałek tekstu, na którym pracuje model (słowo, część słowa, znak). Za tokeny płaci się w API i w tokenach mierzy się okno kontekstowe. Polski tekst zużywa zwykle więcej tokenów niż angielski | 01, 02 |
| Okno kontekstowe, kontekst | Wszystko, co model „widzi” naraz: instrukcje, rozmowa, wklejone pliki. Co się nie mieści albo nie zostało podane, tego model nie wie | 01, 03 |
| Parametry, wagi | Liczby wewnątrz modelu ustalone w treningu. Liczba parametrów (np. 8B = 8 miliardów) mówi z grubsza o wielkości modelu i potrzebnym sprzęcie | 01, 11 |
| Trening, fine-tuning | Trening uczy model od zera na ogromnych danych. Fine-tuning (dostrajanie) douczą gotowy model na mniejszym, wyspecjalizowanym zbiorze | 01, 11 |
| Wnioskowanie, inference | Używanie gotowego modelu do odpowiedzi. To za wnioskowanie płacimy w API i to ono potrzebuje GPU przy uruchamianiu modelu u siebie | 08, 11 |
| Halucynacja | Wiarygodnie brzmiąca, ale fałszywa odpowiedź. Wynika z tego, że model przewiduje prawdopodobny tekst, a nie sprawdza fakty | 01 |
| Data wiedzy, knowledge cutoff | Moment, do którego sięgają dane treningowe. O późniejszych wydarzeniach model wie tylko wtedy, gdy korzysta z wyszukiwania lub dostał dokumenty | 01, 02 |
| Model rozumujący, reasoning | Model, który przed odpowiedzią „myśli” w kilku krokach. Lepszy w zadaniach wieloetapowych, wolniejszy i droższy | 02 |
| Multimodalność | Praca nie tylko z tekstem, ale też z obrazem, dźwiękiem, plikami, wideo | 02 |
| Embedding | Zamiana tekstu na wektor liczb tak, żeby teksty o podobnym znaczeniu miały podobne wektory. Podstawa wyszukiwania semantycznego | 07, 11 |
| RAG | Retrieval-Augmented Generation: przed odpowiedzią system wyszukuje pasujące fragmenty dokumentów i dokleja je do kontekstu. Tak działa większość „chatbotów na firmowych dokumentach” | 04, 11 |
| Poszarpana granica, jagged frontier | Obraz z badania BCG i Harvardu: AI świetnie radzi sobie z jednymi zadaniami i zawodzi w podobnych obok, a granicy nie widać z zewnątrz | 00, 01 |
| Weryfikacja formalna, Lean | Sprawdzenie dowodu albo programu przez program, mechanicznie i w całości, a nie przez czytanie. Lean to język i narzędzie do takich dowodów w matematyce. W cyklu pytanie „co jest naszym Lean?” znaczy: co w naszej pracy sprawdza wynik mechanicznie (np. testy automatyczne) | 00 |

## 2. Modele: duże, małe, otwarte, polskie

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| Model frontierowy | Najmocniejsze modele światowych dostawców (OpenAI, Anthropic, Google i kilku innych). Dostępne zwykle tylko przez ich aplikacje i API, działają w ich chmurze | 01, 02 |
| Mały model, SLM | Model rzędu kilku do kilkunastu miliardów parametrów. Słabszy w trudnych zadaniach, ale szybki, tani i możliwy do uruchomienia na laptopie lub własnym serwerze | 01, 11 |
| Model otwartowagowy, open weights | Model, którego wagi są publicznie do pobrania, więc można go uruchomić u siebie bez wysyłania danych do dostawcy. Licencja określa, czy wolno go używać komercyjnie | 01, 11 |
| Open weights a open source | Otwarte wagi nie oznaczają, że znamy dane treningowe i kod treningu. Model w pełni open source publikuje też to. Licencje modeli bywają własne (np. „community license”) i trzeba je czytać | 11 |
| Kwantyzacja | Zmniejszenie precyzji wag (np. do 4 bitów), żeby model zmieścił się w mniejszej pamięci. Kosztem jest trochę jakości | 11 |
| Rodziny modeli otwartowagowych | Przykłady (stan na 2026 r.): Llama (Meta), Gemma (Google), Mistral (Francja), Qwen (Alibaba), DeepSeek, Kimi (Moonshot AI), GLM (Z.ai), gpt-oss (OpenAI). Ranking zmienia się co kilka miesięcy | 11 |
| Bielik | Polski otwartowagowy model językowy Fundacji SpeakLeash, trenowany z ACK Cyfronet AGH. Wersja 11B v3.1 (listopad 2026) na licencji Apache 2.0 z dodatkowymi warunkami użytkowania (bielik.ai/terms), obsługuje 56 języków, zoptymalizowana pod polski. Wyniki benchmarków podaje sama fundacja | 01, 11 |
| PLLuM | Rodzina polskich modeli rozwijana przez konsorcjum pod kierunkiem NASK (projekt HIVE AI) z Ministerstwem Cyfryzacji. W maju 2026 wydano 11 modeli w rozmiarach 4B, 8B, 12B i 70B, w wariantach bazowym, instrukcyjnym i dialogowym. Licencje różne: modele z „nc” w nazwie tylko do użytku niekomercyjnego, PLLuM-12B i 4B z serii 2512 na Apache 2.0, Llama-PLLuM na licencji Llama 3.1 | 01, 11 |
| Duży czy mały model: kiedy który | Duży: trudne rozumowanie, kod, długie dokumenty, gdy dane mogą trafić do chmury. Mały i otwarty: dane, które nie mogą wyjść z firmy, proste powtarzalne zadania (klasyfikacja, ekstrakcja, streszczenia), niski koszt w dużej skali, praca bez internetu | 11 |

## 3. Dostawcy i ich produkty

Firma, model i aplikacja to trzy różne rzeczy. Ta sama firma ma zwykle rodzinę modeli, chatbota dla ludzi, API dla programistów i osobne narzędzia do kodowania.

| Dostawca | Modele | Chatbot i aplikacje | Narzędzia dla programistów | Moduł |
| --- | --- | --- | --- | --- |
| OpenAI (USA) | GPT, otwartowagowe gpt-oss | ChatGPT | API, Codex (agent kodujący: CLI, rozszerzenie IDE, chmura, aplikacja) | 02, 06 |
| Anthropic (USA) | Claude | Claude (web, desktop, mobile; od września 2026 z wbudowanymi funkcjami dawnego Cowork, plus Claude Docs i Claude Slides w becie) | API, Claude Code (agent kodujący w terminalu i IDE) | 02, 06 |
| Google (USA) | Gemini, otwartowagowe Gemma | Gemini | API (AI Studio, Vertex AI), Google Antigravity (agentowa platforma programistyczna: aplikacja, CLI, SDK) | 02, 06 |
| Microsoft (USA) | korzysta głównie z modeli OpenAI i innych dostawców | Microsoft 365 Copilot (licencja płatna, widzi dane z pracy) i Copilot Chat (bez licencji: web, aplikacja Microsoft 365 Copilot, Edge, Outlook i Teams na otwartej treści, wgrane pliki; od 15.04.2026 bez Copilota w Word, Excel, PowerPoint, OneNote; stan na 13.12.2026) | GitHub Copilot, Microsoft Foundry (dawniej Azure AI Foundry), Copilot Studio | 00, 02, 04, 06 |
| Meta (USA) | Llama (otwartowagowe) | Meta AI | wagi do pobrania | 11 |
| Mistral AI (Francja) | Mistral (część otwartowagowa) | Le Chat | API, wagi do pobrania | 11 |
| DeepSeek, Alibaba (Qwen), Moonshot (Kimi), Z.ai (GLM) (Chiny) | otwartowagowe | własne chatboty | API, wagi do pobrania | 11 |
| xAI (USA) | Grok | Grok | API | 02 |
| SpeakLeash, NASK (Polska) | Bielik, PLLuM | Bielik ma demo czatu; PLLuM ma serwis rządowy | wagi do pobrania | 01, 11 |
| Databricks (USA) | korzysta z modeli różnych dostawców i otwartowagowych | Genie, Genie One | Genie Code, AI Functions, Agent Bricks, Model Serving | 09 |

## 4. Sposoby dostępu do modeli

Ten sam model może być dostępny na kilka sposobów, a od sposobu dostępu zależy, co dzieje się z danymi, ile to kosztuje i kto tym zarządza.

| Sposób | Jak to wygląda | Dane i kontrola | Koszt | Moduł |
| --- | --- | --- | --- | --- |
| Chatbot w przeglądarce, konto prywatne | ChatGPT, Claude, Gemini na prywatnym koncie (darmowym lub płatnym) | Zależnie od ustawień dostawca może używać rozmów do trenowania. Firma nie ma kontroli. Danych firmowych nie wklejamy | 0 zł lub abonament | 01, 02 |
| Subskrypcja firmowa | ChatGPT Business i Enterprise, Claude Team i Enterprise, Gemini w Google Workspace | Umowa z firmą, zwykle bez trenowania na danych, panel administratora, SSO | abonament za osobę | 02 |
| Asystent wbudowany w narzędzie | Copilot Chat i Microsoft 365 Copilot, Genie w Databricks, Copilot w GitHub | Dane zostają w ramach usługi, którą firma już ma; uprawnienia jak w tym narzędziu | w licencji narzędzia lub dodatkowo | 02, 06, 09 |
| Dedykowany chatbot | Chatbot zbudowany przez firmę na własnych dokumentach (RAG), np. w Copilot Studio, Databricks lub na własnym serwerze | Firma decyduje o danych i dostępie | koszt budowy i utrzymania | 04, 09, 11 |
| API | Program wysyła zapytania do modelu z kluczem API | Warunki umowy API; dane zwykle nie służą do trenowania | płatność za tokeny | 07 |
| Platforma chmurowa | Modele różnych dostawców przez Microsoft Foundry, AWS Bedrock, Google Vertex AI, Databricks | Dane w chmurze i regionie, które firma wybrała, pod jej umową z chmurą | płatność za tokeny lub zarezerwowaną moc | 09, 11 |
| Lokalnie lub on-prem | Model otwartowagowy uruchomiony na laptopie (LM Studio, Ollama) lub na serwerze firmy (vLLM) | Dane nie wychodzą poza firmę | sprzęt, prąd, utrzymanie | 11 |

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| Klucz API | Hasło dla programu, które pozwala korzystać z modelu na koszt właściciela. Nie wklejamy go do kodu ani do czatu | 07 |
| API zgodne z OpenAI | Format zapytań, który stał się standardem. LM Studio, Ollama, vLLM i wielu dostawców go obsługuje, więc ten sam program może zmieniać model przez zmianę adresu | 11 |
| Limit użycia | Ograniczenie liczby zapytań lub tokenów w abonamencie albo w API | 02, 06 |

## 5. Praca z modelem: prompty, instrukcje, skille

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| Prompt | Polecenie dla modelu. Dobry prompt ma cel, kontekst, przykład, format i kryteria | 03 |
| Instrukcja stała | Polecenie, które narzędzie dołącza do każdej rozmowy (custom instructions, pamięć, projekt) | 03, 04 |
| Pamięć | Funkcja chatbota, która zapamiętuje fakty między rozmowami. Nie zawsze działa niezawodnie, dlatego ją testujemy | 03 |
| Projekt | Przestrzeń w chatbocie z własnymi plikami i instrukcjami dla serii rozmów | 02, 03 |
| Skill | Spakowana procedura wielokrotnego użytku: instrukcja, przykłady, czasem skrypty, w otwartym formacie `SKILL.md`. Agent wczytuje go, gdy zadanie pasuje | 04, 07 |
| Biblioteka promptów i skilli | Wspólne miejsce zespołu na sprawdzone prompty, skille i agentów | 03, 04, 07 |
| Ewaluacja | Systematyczne sprawdzenie jakości na zestawie przypadków testowych z oczekiwanym wynikiem | 04, 07, 09 |

## 6. Agenci i narzędzia do budowy agentów

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| Agent | Model, który sam planuje kroki i używa narzędzi, żeby wykonać zadanie, zamiast tylko odpowiadać | 04 |
| Narzędzie, tool | Funkcja, którą agent może wywołać: wyszukiwarka, plik, API, baza danych, wysłanie wiadomości | 04, 07 |
| MCP | Model Context Protocol: otwarty standard podłączania narzędzi i danych do agentów. Jeden serwer MCP działa z wieloma narzędziami (VS Code, Claude, ChatGPT i innymi) | 07 |
| Subagent, orkiestracja | Agent główny rozdziela pracę między wyspecjalizowanych agentów i składa wyniki | 07 |
| Człowiek w pętli | Punkt, w którym człowiek zatwierdza krok agenta przed jego wykonaniem | 04, 07 |
| Platformy bez kodu i low-code | Budowa agentów i automatyzacji w interfejsie graficznym. Przykłady: Copilot Studio (Microsoft), n8n, Make, Zapier, Dify, Flowise | 04, 07 |
| n8n | Platforma do automatyzacji przepływów z węzłami AI i agentów. Można ją postawić u siebie (Docker). Licencja „fair-code” (Sustainable Use License): wolno używać wewnętrznie, nie wolno odsprzedawać jako usługi | 04, 07, 11 |
| Frameworki agentowe w kodzie | Biblioteki do budowy agentów w Pythonie lub innych językach. Przykłady: LangGraph, CrewAI, Microsoft Agent Framework (następca AutoGen i Semantic Kernel), SDK dostawców (OpenAI Agents SDK, Claude Agent SDK, Antigravity SDK) | 07 |
| Agent Bricks | Narzędzie Databricks do budowy i ewaluacji agentów na danych w Unity Catalog | 09 |
| OpenClaw | Otwartoźródłowy agent osobisty uruchamiany na własnym komputerze lub serwerze (dawniej Clawdbot, potem Moltbot; nazwa od stycznia 2026). Łączy model (np. Claude, GPT) z plikami, przeglądarką, skryptami i komunikatorami (WhatsApp, Telegram, Slack). Bardzo popularny, ale niebezpieczny w domyślnej konfiguracji: szerokie uprawnienia, odnotowane nadużycia w rynku skilli. Dobry przykład do rozmowy o ryzykach agentów | 07, 11 |
| Prompt injection | Atak, w którym złośliwe polecenie ukryte w treści (mailu, stronie, dokumencie) przejmuje agenta | 04, 07 |

## 7. AI w kodowaniu

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| Agent kodujący | Agent, który czyta repozytorium, planuje, zmienia wiele plików, uruchamia testy i poprawia błędy | 06 |
| Tryb agenta | Tryb w edytorze, w którym AI nie tylko podpowiada, ale samodzielnie wykonuje zadanie | 06 |
| GitHub Copilot | Asystent i agent kodujący Microsoftu w VS Code, innych edytorach i na GitHubie; obsługuje modele różnych dostawców | 06 |
| Claude Code | Agent kodujący Anthropic działający w terminalu, IDE i przeglądarce | 06 |
| OpenAI Codex | Agent kodujący OpenAI: CLI (otwartoźródłowe), rozszerzenie IDE, wersja w chmurze i aplikacja | 06 |
| Google Antigravity | Agentowa platforma programistyczna Google z modelami Gemini, wydana w listopadzie 2025 r. jako darmowe IDE. Od maja 2026 (wersja 2.0) ma aplikację do równoległej pracy wielu agentów, Antigravity CLI (zastępuje Gemini CLI dla użytkowników indywidualnych) i SDK | 06 |
| Cursor | Edytor kodu z wbudowanymi agentami, oparty na VS Code | 06 |
| Plik instrukcji repo | Plik z zasadami dla agenta w repozytorium (`AGENTS.md`, `.github/copilot-instructions.md`, `CLAUDE.md`) | 06, 07 |

## 8. Infrastruktura: chmura, on-prem, lokalnie

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| Chmura | Model działa na serwerach dostawcy lub chmury publicznej. Najmocniejsze modele, brak sprzętu do utrzymania, płatność za użycie | 11 |
| On-prem | Model i cała infrastruktura działają na serwerach firmy. Pełna kontrola nad danymi, ale sprzęt, utrzymanie i zwykle słabsze modele | 11 |
| Hybryda | Dane wrażliwe obsługuje model lokalny, resztę model w chmurze. Najczęstszy wybór dojrzałych firm | 11 |
| Suwerenność danych | Wymóg, żeby dane i przetwarzanie zostały w określonym kraju, regionie lub firmie | 11 |
| LM Studio | Aplikacja desktopowa z interfejsem graficznym do pobierania i uruchamiania modeli otwartowagowych na własnym komputerze; ma wbudowany lokalny serwer API zgodny z OpenAI. Od lipca 2025 darmowa także do użytku w pracy | 11 |
| Ollama | Narzędzie do uruchamiania modeli lokalnie z linii poleceń i jako usługa w tle, z API zgodnym z OpenAI | 11 |
| llama.cpp, GGUF | Silnik, na którym działa wiele lokalnych narzędzi, i format plików modeli, których używa | 11 |
| vLLM | Serwer do wydajnego udostępniania modeli wielu użytkownikom na GPU. Typowy wybór do on-prem w skali zespołu lub firmy | 11 |
| Open WebUI | Otwarty interfejs czatu dla modeli lokalnych i chmurowych, który można postawić u siebie | 11 |
| GPU, VRAM | Karta graficzna i jej pamięć. Ilość VRAM decyduje, jak duży model (po kwantyzacji) da się uruchomić | 11 |
| Baza wektorowa | Baza do przechowywania embeddingów i wyszukiwania po znaczeniu (np. pgvector, Qdrant). Element RAG | 11 |

## 9. Bezpieczeństwo, dane i prawo

| Pojęcie | Co to jest | Moduł |
| --- | --- | --- |
| Zielone, żółte, czerwone | Wspólne zasady cyklu: co wolno wkleić do AI, co trzeba najpierw sprawdzić, czego nie robimy | 01 |
| Trenowanie na danych użytkownika | Czy dostawca używa rozmów do ulepszania modeli. Zależy od rodzaju konta i ustawień; w kontach firmowych i API zwykle wyłączone | 02 |
| Shadow AI | Używanie AI w pracy na prywatnych kontach, bez wiedzy i zasad firmy. W badaniu Deloitte w Wielkiej Brytanii (2026) dotyczyło 31% użytkowników AI | 05 |
| Kontrakt zespołu (AI) | Jednostronicowa umowa zespołu i lidera: do czego zachęcamy, jakie dane gdzie, jak mówimy o użyciu AI, kto sprawdza, czego nie robimy z AI. Uzupełnia politykę firmy, nie zastępuje jej | 05 |
| AI Act | Rozporządzenie UE 2024/1689 o sztucznej inteligencji. Art. 4 od 27.07.2026 (po zmianie rozporządzeniem 2026/1744) zobowiązuje firmy do podejmowania środków, które wspierają rozwój kompetencji pracowników w zakresie AI; nie trzeba gwarantować poziomu każdej osoby | 01, 05 |
| RODO a AI | Dane osobowe w promptach i plikach podlegają RODO tak samo jak w innych narzędziach | 01 |

## 10. Decyzje językowe

Angielskie słowa zostają tylko wtedy, gdy są w tym słowniku. Pierwsze użycie na szkoleniu zawsze z polskim wyjaśnieniem.

| Termin | Na slajdach |
| --- | --- |
| prompt, chatbot, agent, skill, MCP, notebook, token | po angielsku |
| model językowy (LLM w modułach technicznych) | po polsku, skrót angielski |
| model otwartowagowy (open weights) | po polsku, angielski w nawiasie przy pierwszym użyciu |
| ewaluacja, wnioskowanie, kwantyzacja, okno kontekstowe | po polsku |
| człowiek w pętli (human-in-the-loop) | po polsku |
| poszarpana granica (jagged frontier) | po polsku |
| on-prem, chmura | „on-prem” zostaje, bo tak mówią zespoły IT |
| Product Owner, Scrum Master, backlog, refinement, sprint | po angielsku, bo tak mówią zespoły produktowe; przy pierwszym użyciu w module 12 krótko po polsku (backlog: uporządkowana lista pracy produktu; refinement: spotkanie, na którym zespół doprecyzowuje pozycje backlogu; sprint: kilkutygodniowy cykl pracy) |
| historyjka użytkownika (user story), kryteria akceptacji | po polsku; kryterium w formie „zakładając…, gdy…, wtedy…” (moduł 12) |
| preprint | po polsku z wyjaśnieniem: badanie opublikowane przed recenzją naukową |

Do decyzji: „skill” czy „umiejętność”. Propozycja: „skill”, bo tak nazywają to narzędzia.

## 11. Jak rozwijać słownik

- Nowe pojęcie dopisujemy, gdy pada na szkoleniu albo w pytaniu uczestnika i nie ma go tutaj.
- Wpis: pojęcie, wyjaśnienie w 1–2 zdaniach prostym językiem, moduł, w którym pada.
- Fakty o produktach (nazwy, wersje, licencje, daty) mają źródło w sekcji 12 i datę sprawdzenia. Przed każdą edycją modułu przeglądamy wpisy z jego numerem.
- Gdy produkt zmienia nazwę lub znika, poprawiamy wpis i zostawiamy dawną nazwę w nawiasie.
- Wersje modeli zostają poza słownikiem.

## 12. Źródła

Oznaczenia według [zrodla-i-oznaczenia.md](zrodla-i-oznaczenia.md). Sprawdzone 12 grudnia 2026 r.

| Wpis | Źródło | Oznaczenie |
| --- | --- | --- |
| Bielik 11B v3.1 | [pasqualepillitteri.it, listopad 2026](https://pasqualepillitteri.it/en/news/32601/bielik-11b-v31-polish-llm-56-languages); [Bielik 11B v2 Technical Report](https://arxiv.org/html/2505.02410v2) | doniesienie; badanie (raport techniczny autorów) |
| PLLuM, 11 modeli z maja 2026 | [tabletowo.pl, maj 2026](https://www.tabletowo.pl/polska-ai-pllum-nowe-modele-05-2026/); [gov.pl: „Cześć, jestem PLLuM”](https://www.gov.pl/web/cyfryzacja/czesc-jestem-pllum-jak-powstaje-polski-ekosystem-modeli-jezykowych); [raport techniczny PLLuM](https://arxiv.org/abs/2511.03823v1) | doniesienie; dokumentacja; badanie |
| Google Antigravity i wersja 2.0 | [Google Developers Blog](https://developers.googleblog.com/en/build-with-google-antigravity-our-new-agentic-development-platform/); [The Next Web, 19 maja 2026](https://thenextweb.com/news/google-antigravity-2-desktop-cli-sdk-io-2026) | dokumentacja; doniesienie |
| OpenAI Codex | [Codex changelog](https://learn.chatgpt.com/codex/changelog); [repozytorium Codex CLI](https://github.com/openai/codex) | dokumentacja |
| Claude, koniec Cowork jako osobnego produktu | [VentureBeat, 16 września 2026](https://venturebeat.com/technology/anthropic-is-killing-off-cowork-and-folding-it-into-claude-launching-claude-docs-and-claude-slides) | doniesienie |
| OpenClaw | [TechRadar: What is OpenClaw?](https://www.techradar.com/pro/what-is-openclaw) | doniesienie |
| n8n i licencja | [Jimmy Song: n8n Deep Dive](https://jimmysong.io/en/blog/n8n-deep-dive/) (wpis z 2025 r., licencję sprawdzić w repozytorium n8n) | doniesienie |
| LM Studio, Ollama, llama.cpp | [Machine Learning Mastery, lipiec 2026](https://machinelearningmastery.com/ollama-vs-lm-studio-vs-llama-cpp-which-local-ai-runtime-should-you-use-in-2026/) | doniesienie |
| Rodziny modeli otwartowagowych | [DEV: Best open-weight LLMs in July 2026](https://dev.to/techlatestnet/best-open-weight-llms-in-july-2026-tested-compared-2f33) | doniesienie |
| Licencje PLLuM i Bielika | [SSD Nodes: Bielik vs PLLuM na własnym serwerze, 9 grudnia 2026](https://www.ssdnodes.com/learn/lang/pl/bielik-vs-pllum-on-your-own-server); karty modeli na Hugging Face | doniesienie; dokumentacja |
| LM Studio darmowe w pracy | [Blog LM Studio, 8 lipca 2025](https://www.lmstudio.ai/blog/free-for-work) | dokumentacja |
| Copilot Chat z licencją i bez | [Microsoft Support, aktualizacja 18 listopada 2026](https://support.microsoft.com/en-au/topic/what-s-the-difference-between-using-copilot-chat-with-or-without-a-microsoft-365-copilot-license-5810b659-fbe0-48ee-9fe6-d731fe86cdeb); [Purdue IT, kwiecień 2026](https://it.purdue.edu/newsroom/articles/260403-microsoft-removes-in-app-copilot-chat-features-for-non-licensesd-users.php) | dokumentacja; doniesienie |
| Microsoft Foundry (dawniej Azure AI Foundry, zmiana nazwy na Ignite 2025) | [Microsoft Foundry Blog, grudzień 2025](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-oct-nov-2025/) | dokumentacja |
| Shadow AI: 31% użytkowników AI w pracy bez wiedzy pracodawcy | [Deloitte UK GenAI Workforce Survey 2026](https://www.deloitte.com/uk/en/issues/generative-ai/genai-workforce-survey-shadow-ai.html) | raport |
| Skille w VS Code i GitHub Copilot | [VS Code: Agent Skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills); [GitHub Changelog, 18 grudnia 2025](https://github.blog/changelog/2025-12-18-github-copilot-now-supports-agent-skills/) | dokumentacja |
| Genie One, Genie Code | [Databricks, 16 czerwca 2026](https://www.databricks.com/company/newsroom/press-releases/databricks-launches-genie-one-all-new-agentic-coworker-every-team) | doniesienie (informacja dostawcy) |
| Microsoft Agent Framework | [Microsoft Learn: Compare orchestration frameworks](https://learn.microsoft.com/en-us/training/modules/aaai-implement-multi-agent-orchestration-azure-ai-foundry/6-compare-orchestration-frameworks) | dokumentacja |
| AI Act, art. 4 | [EUR-Lex: Rozporządzenie 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) | dokumentacja |

Do sprawdzenia przy następnej aktualizacji: aktualna licencja n8n w repozytorium projektu, warunki użytkowania Bielika, zmiany w Copilot Chat bez licencji (Microsoft zmienia zakres co kilka miesięcy).
