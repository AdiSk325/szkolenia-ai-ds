# Temat: czym są skille i kiedy się przydają

Stan na 23 grudnia 2026. Podstawa: 31 kart źródeł i osiem kolejnych o Databricks. Strona zasila serię materiałów o skillach ([propozycja podziału](../../materialy/cykl-skille.md)). Filmy i kanały: [skille-filmy.md](skille-filmy.md).

## W trzech zdaniach

Skill to folder z instrukcją dla agenta: kiedy zabrać się za dane zadanie, w jakiej kolejności, na co uważać i których gotowych skryptów użyć. Nie zastępuje kodu ani notebooka, tylko mówi, jak z nich korzystać. Pomaga wtedy, gdy zawiera wiedzę, której model nie ma; ogólne porady, które model już zna, nie dają nic albo szkodzą.

## Skąd hasło „budujcie skille zamiast agentów”

| Kiedy | Co |
| --- | --- |
| 16.10.2025 | Anthropic przedstawia skille: [anthropic-2025-agent-skills](../zrodla/anthropic-2025-agent-skills.md) |
| 8.12.2025 | Nagranie wystąpienia „Don't Build Agents, Build Skills Instead” (Barry Zhang, Mahesh Murag): [zhang-murag-2025-buduj-skille](../zrodla/zhang-murag-2025-buduj-skille.md) |
| 18.12.2025 | Format staje się otwartym standardem |
| 22.01.2026 | Artykuł na blogu, czyli pisana wersja wystąpienia: [anthropic-2026-agenci-ze-skillami](../zrodla/anthropic-2026-agenci-ze-skillami.md) |
| 22.10.2026 | Standard trafia do Agentic AI Foundation. Według [Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) obsługuje go ponad 70 platform |

Hasło jest skrótem. Agent nadal jest potrzebny, bo to on czyta skill i wykonuje pracę. Chodzi o to, żeby nie budować osobnego agenta do każdej dziedziny, tylko dać jednemu, ogólnemu agentowi wiedzę o tej dziedzinie.

## Co jest na jakim poziomie

To miejsce, w którym ludzie się gubią. Podział to nasze uporządkowanie na podstawie specyfikacji ([agentskills-specyfikacja](../zrodla/agentskills-specyfikacja.md)), [VS Code](../zrodla/vscode-agent-skills.md) i [Posit](../zrodla/altman-2026-prompt-czy-skill.md).

| Warstwa | Na jakie pytanie odpowiada | Przykład z analizy danych |
| --- | --- | --- |
| Prompt | Czego chcę teraz? | „Przygotuj analizę kampanii z listopada” |
| Instrukcja projektu (AGENTS.md) | Co obowiązuje zawsze? | „Używamy polars, daty w ISO, nie wysyłamy danych na zewnątrz” |
| **Skill** | **Jak robimy ten rodzaj zadania i skąd wiemy, że jest dobrze?** | Kolejność kroków, decyzje do podjęcia, pułapki w danych, kontrola wyniku |
| Skrypt, moduł | Co ma działać za każdym razem tak samo? | `waliduj_schemat.py`, funkcja licząca miarę |
| Notebook, szablon | Jak wygląda dobry wynik? | Wzorcowy notebook, układ raportu |
| Serwer MCP | Skąd wziąć dane i dostęp? | Połączenie z hurtownią |
| Agent | Kto to wykonuje? | Copilot w VS Code, Claude Code, asystent w Databricks |

Skrypt i wzorcowy notebook mogą leżeć w folderze skilla (`scripts/`, `assets/`). Stąd zamieszanie: skill może **zawierać** narzędzie, ale nim nie jest.

## „Po co mi skill, skoro mogę przeciągnąć notebook do czatu?”

Najpierw uczciwie: **przy jednorazowej zmianie nie jest potrzebny.** Notebook i zdanie „dostosuj to do nowych danych” wystarczą. Różnica pojawia się, gdy zadanie wraca, robi je kilka osób albo błąd jest kosztowny.

| | Notebook i utilsy wrzucone do czatu | Skill, który z nich korzysta |
| --- | --- | --- |
| Co agent dostaje | Zapis tego, co zrobiono **raz**, dla jednych danych | Opis, jak podejść do **każdego** takiego przypadku, oraz ten sam kod |
| Co musi zgadnąć | Które decyzje były celowe, a które przypadkowe, czego nie ruszać, jak sprawdzić wynik | Mniej: jest napisane, co stałe, a co do decyzji |
| Co się dzieje z kodem | Powstaje kolejna, trochę inna kopia | Skrypty zostają bez zmian, zmieniają się parametry i decyzje |
| Uwaga z ostatniego razu | Ginie z rozmową | Dopisana do listy pułapek działa następnym razem |
| Kontekst | Cały dołączony plik zajmuje miejsce od początku ([vscode-kontekst](../zrodla/vscode-kontekst.md)) | Najpierw sam opis, reszta w razie potrzeby ([agentskills-specyfikacja](../zrodla/agentskills-specyfikacja.md)) |
| Koszt | Żaden na starcie | Trzeba go napisać, sprawdzić i utrzymywać |

Tabela to nasza synteza. Najbliższy jej dowód: w [Anthropic](../zrodla/anthropic-2026-analityka-samoobslugowa.md) agent dostał dostęp do tysięcy plików SQL, także z notebooków, i trafność zmieniła się o mniej niż punkt, choć w około 80% błędnych odpowiedzi rozwiązanie w tych plikach było. Brakowało porządku, a nie dostępu.

**Dlaczego językiem naturalnym, a nie w kodzie?** Bo opisuje to, czego kod nie zapisuje: kiedy użyć, dlaczego tak, co zrobić w nietypowym przypadku i kiedy przerwać. To, co ma być zawsze identyczne, zostaje w kodzie. Dobra zasada: kruchy krok do skryptu, ocena do instrukcji ([anthropic-skille-stopnie-swobody](../zrodla/anthropic-skille-stopnie-swobody.md), [agentskills-dobre-praktyki](../zrodla/agentskills-dobre-praktyki.md)).

## Co wiemy

| Teza | Źródła | Pewność |
| --- | --- | --- |
| Skille dobrane przez ludzi do zadania podnoszą wynik: średnio z 33,9% do 50,5% | [li-2026-skillsbench](../zrodla/li-2026-skillsbench.md); kierunek zgodny z [anthropic-2026-analityka-samoobslugowa](../zrodla/anthropic-2026-analityka-samoobslugowa.md) | Średnia: zadania i skille dobrane do siebie |
| Skill napisany przez samo AI, bez wiedzy człowieka, nie pomaga | [li-2026-skillsbench](../zrodla/li-2026-skillsbench.md), [huang-2026-skille-data-science](../zrodla/huang-2026-skille-data-science.md) | Dość wysoka: dwa niezależne źródła |
| Większość gotowych, publicznych skilli do programowania nic nie zmienia (92 z 98) | [han-2026-swe-skills-bench](../zrodla/han-2026-swe-skills-bench.md); podobnie w dużych zbiorach skilli: [liu-2026-skille-w-terenie](../zrodla/liu-2026-skille-w-terenie.md) | Dość wysoka dla publicznych skilli |
| Krótki skill działa lepiej niż wyczerpujący | [li-2026-skillsbench](../zrodla/li-2026-skillsbench.md), [han-2026-swe-skills-bench](../zrodla/han-2026-swe-skills-bench.md) | Średnia: najdłuższych było tylko 5 zadań |
| Najwięcej wnoszą pułapki, gotowe skrypty i dokładny format wyniku | [li-2026-skillsbench](../zrodla/li-2026-skillsbench.md), [shihipar-2026-jak-uzywamy-skilli](../zrodla/shihipar-2026-jak-uzywamy-skilli.md) | Średnia |
| Skill bez opieki się starzeje i o tym nie mówi | [duan-2026-skille-sie-starzeja](../zrodla/duan-2026-skille-sie-starzeja.md), [gao-2026-cykl-zycia-skilli](../zrodla/gao-2026-cykl-zycia-skilli.md), spadek z 95% do 65% w miesiąc w [anthropic-2026-analityka-samoobslugowa](../zrodla/anthropic-2026-analityka-samoobslugowa.md) | Dość wysoka |

## Gdzie źródła się nie zgadzają

**Czy skille w ogóle działają?** SkillsBench mówi +16,6 pkt proc., SWE-Skills-Bench +0,3, a badanie z data science 0. Najprostsze wyjaśnienie: liczy się, czy skill wnosi coś, czego model nie wie. W SkillsBench były specjalistyczne procedury, w dwóch pozostałych ogólna wiedza techniczna albo tekst napisany przez AI. To nasza interpretacja, bo nikt nie sprawdził jej w jednym badaniu.

**Czy agent sam znajdzie skill?** W teście [Vercel](../zrodla/gao-2026-vercel-agents-md.md) pominął go w 56% przypadków, a w SkillsBench to zwykle nie był problem. W praktyce: ważny skill uruchamiaj z nazwy.

**Skrypt czy skill?** [Jeden z krytyków](../zrodla/mirco-2025-skrypty-zamiast-skilli.md) radzi pisać skrypty zamiast skilli, ale kończy na połączeniu obu. Dla data science to też najlepsza odpowiedź.

## Głosy krytyczne

- „Udowodnij, że działa”: skill łatający słabość modelu szybko staje się zbędny: [entis-2026-sprawa-przeciw-skillom](../zrodla/entis-2026-sprawa-przeciw-skillom.md).
- Obcy skill to obcy kod i obce polecenia. Trzeba go przeczytać przed instalacją: [anthropic-2025-agent-skills](../zrodla/anthropic-2025-agent-skills.md).

## Czego nie wiemy

- Nie znaleźliśmy badania, które porównuje wprost „notebook wrzucony do czatu” ze „skillem, który z niego korzysta”. Mamy [własny pomiar](../../materialy/005-notebook-czy-skill/proby/pomiar.md): 15 prób, jeden agent. Za pierwszym razem dobra prośba dała to samo co skill. Przy kolejnym pliku tylko skill zapytał przed liczeniem.
- Najbliższe nam liczby pochodzą od Anthropic, który mierzył własny produkt i jednocześnie porządkował dane.
- Nie znamy ustawień firmowego Copilota i Databricks: czy skille są włączone i kto może je publikować.
- Trzy prace znamy tylko ze streszczeń, a filmów nikt z nas nie obejrzał. Jest to zapisane na kartach.

## Pozostałe karty

Kto podejmuje decyzje w analizie i czy agent trzyma się zapisanych zasad: [osobna strona](decyzje-w-analizie.md).

Notebooki przed agentami: [pimentel-2021-odtwarzanie-notebookow](../zrodla/pimentel-2021-odtwarzanie-notebookow.md), [koenzen-2020-kopiowanie-w-notebookach](../zrodla/koenzen-2020-kopiowanie-w-notebookach.md). Co ludzie zmieniają w cudzych skillach: [wu-2026-zmiany-w-cudzych-skillach](../zrodla/wu-2026-zmiany-w-cudzych-skillach.md).

Jak pisać i sprawdzać: [agentskills-ocena-skilli](../zrodla/agentskills-ocena-skilli.md), [agentskills-skrypty](../zrodla/agentskills-skrypty.md), [pocock-2026-dobre-skille](../zrodla/pocock-2026-dobre-skille.md). Databricks: [osobna strona](skille-databricks.md). Data science: [dong-2026-skille-w-data-science](../zrodla/dong-2026-skille-w-data-science.md), [ma-skille-w-notatkach-ds](../zrodla/ma-skille-w-notatkach-ds.md), [aden-buie-2026-skille-dla-ds](../zrodla/aden-buie-2026-skille-dla-ds.md). Tło: [willison-2025-skille](../zrodla/willison-2025-skille.md).
