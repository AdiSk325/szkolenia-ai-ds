# Pytania otwarte dla całego cyklu

Te decyzje trzeba podjąć przed startem rdzenia (moduły 01–04). Pytania dotyczące jednego modułu są w jego konspekcie.

## Najważniejsze decyzje, w kolejności

| # | Decyzja | Rekomendacja | Od czego zależy | Do kiedy |
| --- | --- | --- | --- | --- |
| 1 | Które chatboty są zatwierdzone do danych firmowych | Copilot Chat jako narzędzie domyślne; inne tylko do danych zielonych, jeśli firma ma na nie umowę | moduły 01, 02, 05 | przed 01 |
| 2 | Zasady „zielone, żółte, czerwone” uzgodnione z bezpieczeństwem | Przyjąć klucz z ćwiczenia 2 modułu 01 jako punkt wyjścia | 01, 02, 05, 06, 07, 09, 11 | przed 01 |
| 3 | Gdzie jest arkusz cyklu (zadania kotwice, czasy, ankiety) i kto widzi wyniki | Arkusz Excel w Teams, uczestnik widzi swój wiersz, trener całość, liderzy tylko zbiorczo | pomiar całego cyklu | przed 01 |
| 4 | Kto ma licencję Microsoft 365 Copilot, a kto tylko Copilot Chat | Spisać przed 02; od kwietnia 2026 bez licencji nie ma Copilota w Word, Excel, PowerPoint | 00, 02, 03, 04 | przed 02 |
| 5 | Narzędzie do budowy agentów bez kodu dla osób bez licencji | Jeśli brak: wariant „skill jako projekt lub dokument z instrukcją” | 04 | przed 04 |
| 6 | Plan GitHub Copilot i dozwolone tryby (agent, agent w chmurze, modele) | Tryb agenta włączony dla ścieżek C i D | 06, 07, 08 | przed 06 |
| 7 | Workspace Databricks do ćwiczeń: region, funkcje AI, budżet | Osobny workspace szkoleniowy z limitem kosztów | 09 | 2 tyg. przed 09 |
| 8 | Instalacja LM Studio lub Ollama na laptopach albo wspólny serwer szkoleniowy | Wspólny serwer z GPU, jeśli IT nie zgodzi się na instalację | 11 | 2 tyg. przed 11 |
| 9 | Czy cykl ma dokumentować obowiązek z art. 4 AI Act | Tak: lista obecności, program i wyniki ankiet w jednym miejscu | cały cykl | przed 01 |
| 10 | Czas na projekt końcowy (2–4 h tygodniowo) uzgodniony z liderami | Decyzja liderów na kick-offie 00 | 10 | przed 10 |

Szczegółowe pytania pogrupowane tematycznie są poniżej.

## Narzędzia i licencje

- [ ] Które chatboty są zatwierdzone w firmie: tylko Copilot Chat (bez licencji M365 Copilot), czy też ChatGPT, Claude, Gemini? Od tego zależy moduł 02.
- [ ] Kto z uczestników ma licencję Microsoft 365 Copilot, a kto tylko Copilot Chat?
- [ ] Czy ścieżki techniczne dostają GitHub Copilot (jaki plan) i czy wolno używać trybu agenta i modeli innych dostawców?
- [ ] Czy jest workspace Databricks do ćwiczeń, z włączonymi funkcjami AI (Genie, AI Functions, Model Serving)? Kto płaci za zużycie?
- [ ] Czy wolno podłączać zewnętrzne serwery MCP? Kto je zatwierdza?
- [ ] Czy wolno instalować LM Studio lub Ollama na laptopach i czy firma ma serwer z GPU do modeli lokalnych? (moduł 11)
- [ ] Czy narzędzia typu OpenClaw (agent osobisty z dostępem do komunikatorów i plików) są dozwolone? Propozycja: nie, poza środowiskiem testowym

## Dane i bezpieczeństwo

- [ ] Uzgodnić z działem bezpieczeństwa wspólny slajd „zielone, żółte, czerwone” (co wolno wkleić, co sprawdzić, czego nie robimy). Używany w 01, 02, 05, 06, 07, 09.
- [ ] Czy cykl liczy się do obowiązku budowania kompetencji w zakresie AI z art. 4 AI Act? Jeśli tak, jaką dokumentację trzeba prowadzić (lista obecności, program)?
- [ ] Zestawy danych do ćwiczeń: syntetyczne czy publiczne? Kto przygotowuje dane do modułów 08 i 09?

## Organizacja

- [ ] Grupy: mieszane czy według działów? Proponowane limity: 01–03 do 25 osób online, 04–09 do 12 osób przy komputerach.
- [ ] Forma: online, stacjonarnie czy hybrydowo dla poszczególnych modułów?
- [ ] Kadencja: proponowane co 2 tygodnie w rdzeniu. Czy pasuje do kalendarza zespołów?
- [ ] Gdzie arkusz cyklu z wynikami zadań kotwic i ankiet? (Excel w Teams, Forms, inny)
- [ ] Gdzie wspólny kanał „Jak to zrobiłem z AI” i biblioteka promptów, skilli i agentów?
- [ ] Czy współpracownicy zewnętrzni mają te same narzędzia i dostęp do danych co pracownicy?
- [ ] Czy będzie drugi prowadzący lub asystent na warsztatach 06–09?

## Dodane 13.12.2026 (kick-off dla wszystkich, ścieżki liderskie)

- [ ] Kick-off 00 jest otwarty dla wszystkich: ile terminów, jaki kanał zaproszeń (intranet, newsletter), kto prowadzi przy grupach powyżej 40 osób (współprowadzący)?
- [ ] Ścieżka E Product Owner i moduł 12: czy PO w firmie pracują w Scrumie i jakim narzędziem do backlogu; czy to narzędzie ma wbudowane AI i na jakich zasadach danych?
- [ ] Czy biblioteka materiałów otwartych (`docs/materialy-otwarte.md`) może linkować do materiałów dostawców spoza listy zatwierdzonych narzędzi (np. Anthropic Academy, OpenAI Academy), z zastrzeżeniem, że to nauka nawyków, nie zgoda na narzędzie?

## Dodane 13.12.2026 (moduł 05 v1)

- [ ] Czy firma ma politykę AI i kto jest jej właścicielem? Moduł 05 zakłada, że kontrakt zespołu odsyła do zasad firmy; bez nich kontrakt wpisuje zasadę danych z modułu 01 z dopiskiem „do potwierdzenia z bezpieczeństwem”.
- [ ] Czy liderzy mogą prowadzić w zespole anonimową ankietę pulsu o jawnym użyciu AI (miara 30 dni w module 05), i w jakim narzędziu.

## Dodane 13.12.2026 (moduł 12 v1)

- [ ] Czy uczestnik modułu 12 może na szkoleniu wkleić do Copilot Chat pozycję z własnego backlogu (bez nazw klientów i danych osobowych)? Do decyzji ćwiczenie 3 domyślnie pracuje na historyjce zapasowej.
- [ ] Nagranie pokazu i test ćwiczeń 1 i 2 modułu 12 w Copilot Chat bez licencji Microsoft 365 Copilot (właściciel: Adrian); wynik do `moduly/12-product-owner-z-ai/materialy/klucze-trenera.md`.
- [ ] Linki do ankiet modułu 12 („przed”, „Wynik ćwiczenia 1”, „Czy AI dobrze policzyło?”, „po”, po 30 dniach) i kto je zakłada.

## Dodane 13.12.2026 (moduł 04 v1, podstawa szkolenia o budowaniu skilli)

- [ ] Czy administrator włączył Agent Builder w Copilot Chat i czy użytkownicy mogą dodawać skille (pliki SKILL.md) do własnych agentów? Od tego zależy wariant A ćwiczeń modułu 04; wariant B (treść pliku wklejona do rozmowy) działa zawsze.
- [ ] Gdzie zespoły mają trzymać wspólne skille i kto zatwierdza agentów z dostępem do danych albo z możliwością wysyłania wiadomości?
- [ ] Test ćwiczeń 1 i 2 modułu 04 w Copilot Chat bez licencji Microsoft 365 Copilot (właściciel: Adrian); wynik do `moduly/04-skille-i-agenci-bez-kodu/materialy/klucze-trenera.md`.
- [ ] Moduł 07 (twórcy, skille w kodzie) zostaje szkicem; czy budować go teraz na bazie 04 v1 i skilli z `.agents/skills/` jako żywego przykładu?

## Dodane 14.12.2026 (dobór grafik)

- [ ] Czy dział prawny lub marketing firmy ma zasady używania zdjęć z otwartych licencji (Pexels, Unsplash, CC BY, CC BY-SA) w materiałach wewnętrznych i w nagraniach? Skill `dobor-grafik` zakłada, że wolno, z podpisem autora; memy robimy tylko na otwartych zdjęciach i dziełach z domeny publicznej.
- [ ] Gdzie pobierać pliki grafik: na komputerze trenera (`grafiki.py pobierz`) czy dodać hosty banków zdjęć do sieci środowiska chmurowego (lista w `.agents/skills/dobor-grafik/references/zrodla-grafik.md`)? Właściciel: Adrian.

## Dodane 15.12.2026 (kick-off v10)

- [ ] Akceptacja kontaktówki v10 i szkieletu `moduly/00-dlaczego-nie-ai/materialy/szkielet-fabuly-v10.md`. Właściciel: Adrian.
- [ ] Akceptacja kadrów „Koszt próby” v4 (kolejność dopisywania: forma, kontekst, zasady, oczekiwanie) przed renderem 1080p i muzyką. Właściciel: Adrian.
- [ ] Wyjątek D7 dla obrazu z generatora pokazanego jako wynik pracy AI (licencja `generator-trenera`). Właściciel: Adrian.
- [ ] Kolor narożników ramy na jasnej kartce: niebieski #1F5FD6 czy bursztyn #9A5B00 (styl-wizualny.md nie rozstrzyga). Właściciel: Adrian.
- [ ] Słabości skilli z przebiegu v10: `moduly/00-dlaczego-nie-ai/przeglady/2026-12-15-slabosci-architektury.md`. Które naprawiamy i w jakiej kolejności? Właściciel: Adrian.
