# Ściąga: od promptu do skilla

Jedna strona po module 04. Skill to plik tekstowy SKILL.md: działa bez Ciebie, u Ciebie i u kolegi.

## Drabina: na którym szczeblu się zatrzymać

| Szczebel | Co to jest | Wystarczy, gdy |
| --- | --- | --- |
| Prompt | Jedno polecenie w rozmowie | Robisz to raz |
| Instrukcja stała | Polecenie dołączane do każdej rozmowy | Zawsze chcesz tego samego tonu albo formy |
| Skill | Plik z opisem „kiedy użyć”, krokami, formą, zasadami, przykładem | Robisz to trzeci raz albo ktoś inny ma to robić tak samo |
| Agent | AI, które samo planuje kroki i używa narzędzi (pliki, poczta, systemy) | Zadanie ma wiele kroków i dostęp do narzędzi, a ktoś zatwierdza ruchy |
| Automatyzacja | Uruchamia się sama, bez Twojej prośby | Proces stały, sprawdzony na wielu przypadkach |

## Plik SKILL.md

Nagłówek: `name` (krótka nazwa) i `description` (co robi i kiedy użyć; po nim narzędzie wybiera skill). Treść: oczekiwanie, wejście, kroki, forma wyniku, zasady („nie zgaduj, napisz »do ustalenia«”), przykład, właściciel. Pełny szablon: [szablon-skill.md](szablon-skill.md).

## Gdzie go użyć

- Wariant B, zawsze: wklej treść pliku jako pierwszą wiadomość nowej rozmowy, potem wejście.
- Wariant A: agent w Copilot Chat z dodanym skillem (folder ze SKILL.md spakowany do .zip), jeśli administrator na to pozwala.
- Ten sam format działa w wielu narzędziach (otwarty standard Agent Skills): GitHub Copilot, VS Code, ChatGPT i inne. Zawsze według zasad firmy.

## Test na pięciu przypadkach

Cztery typowe wejścia i jedno brzegowe (brak danych, dziwny format, nic do zrobienia). Dla każdego: zaliczony, jeśli spełnia Twoje kryteria. Po pierwszym błędzie popraw plik, nie wynik. Na szkoleniu puszczasz ponownie tylko ten przypadek; w pracy, po każdej poprawce, wszystkie pięć, bo poprawka mogła zepsuć inny przypadek.

## Test bez autora

Daj plik jednej osobie. Niech go użyje bez pytania Ciebie. Każde jej pytanie to brakujące zdanie w pliku.

## Czego agent nie robi bez człowieka

- Nie wysyła niczego na zewnątrz, nie zmienia danych w systemach, nie decyduje o ludziach.
- Treść z zewnątrz (mail, strona, dokument) może zawierać ukryte polecenia. Agent, który czyta takie treści, nie powinien mieć szerokich uprawnień.
- Najmniej uprawnień, ile potrzeba do zadania.

## Twoje zadanie kotwica na 30 dni

Skill dla Twojego zadania kotwicy, pięć własnych przypadków testowych, jedna osoba, która go używa. Pierwszy krok w tym tygodniu: zbierz pięć wejść do testu (bez danych klientów, jeśli zasady firmy tego wymagają). Zapisz wynik X z 5 i czas zadania przed i po. Spróbuj z AI. Zostań, jeśli wygrywa.

## Dalej na własną rękę

- **EN** [Add skills to your declarative agent in Agent Builder (Microsoft Learn)](https://learn.microsoft.com/pl-pl/plugins/agent-builder-add-skills): jak dodać SKILL.md do agenta w Copilot Chat (polski interfejs, treść po angielsku)
- **EN** [Copilot skilling center](https://adoption.microsoft.com/copilot/skilling-center): katalog materiałów Microsoft o agentach
- **EN** [Building effective AI agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents): kiedy agent, a kiedy prosty przepis
- **EN** [AI Fluency (Anthropic Academy)](https://anthropic.skilljar.com/): kurs o nawykach pracy z AI, darmowa rejestracja
- **EN** [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog): 16 minut od autorów formatu
- **EN** [Hard Fork](https://podcasts.apple.com/us/podcast/id1528594034): podcast o zmianach w AI, także o agentach
- **EN** [Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308): debaty, m.in. o zaufaniu do agentów
- **PL** [AI CODZIENNIE](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig): krótko o AI po polsku
- **PL** [Czy sztuczna inteligencja pomoże Polsce?](https://www.youtube.com/watch?v=xioRP0tHigU): panel o AI w gospodarce

Po polsku nie znaleźliśmy sprawdzonego kursu ani rozmowy o skillach (stan 13.12.2026).
