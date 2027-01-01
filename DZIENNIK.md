# Dziennik projektów

## 2026-07-20 — EasyTeam: plan finalnego workflow

### Status

Plan projektu. Zrealizowany 2026-07-22 — szczegóły w następnym wpisie.

### Cel

Zbudować wieloagentowy system tworzenia kompletnych utworów dla Suno. Wynik końcowy ma zawierać:

1. TITLE,
2. LYRICS,
3. STYLE PROMPT,
4. analizę COVERMASTER,
5. finalną specyfikację S-COVER.

### Role

- MODERATOR — prowadzi stan, rundy, konflikty wymagań i finalizację.
- MUZYK — odpowiada za konstrukcję muzyczną, tempo, instrumentację, dynamikę i wokal.
- POETA — tworzy i poprawia Lyrics, fabułę, rytm, gramatykę oraz prawdziwe rymy.
- PROMPTCISTA — w każdej rundzie tworzy zwięzły angielski Style Prompt dla Suno.
- KRYTYK — kontroluje tytuł, Lyrics, Style Prompt i wszystkie wymagania użytkownika.
- COVERMASTER — po FINAL PASS projektuje specyfikację okładki.
- UŻYTKOWNIK — dostarcza brief i steruje procesem w trybie MANUAL.

### Dane wejściowe

System przyjmuje: temat, liczbę rund, tryb AUTO/MANUAL, styl, język, dodatkowe wymagania oraz opcjonalnie tytuł, artystę, autora i własny tekst okładki. Brakujące dane mają otrzymywać bezpieczne wartości domyślne bez wymagania długiego formularza.

### Stan roboczy Moderatora

Przez cały proces należy utrzymywać:

- brief,
- mandatory_requirements,
- contradictions,
- current_title,
- current_lyrics,
- current_style,
- current_cover_specification,
- current_round,
- total_rounds,
- unresolved_errors,
- status.

Statusy: `initialization`, `active_round`, `final_check`, `finalization`, `cover_creation`, `final`.

### Przebieg jednej rundy

Każda runda musi mieć pełny przebieg:

```text
MODERATOR — OTWARCIE
→ MUZYK
→ POETA
→ PROMPTCISTA
→ KRYTYK
→ MODERATOR — ZAMKNIĘCIE
```

System wykonuje dokładnie liczbę rund podaną przez użytkownika. Poprawki po ocenie Krytyka należą do bieżącej rundy i nie zwiększają jej numeru.

### Kontrola jakości

Krytyk sprawdza:

- prawdziwość i konsekwencję rymów,
- rytm, długość wersów, sylaby i śpiewność,
- gramatykę i naturalność języka,
- spójność fabuły i zakończenia,
- siłę oraz zapamiętywalność refrenu,
- zgodność Style Promptu z utworem,
- każde wymaganie użytkownika jako `SPEŁNIONE` albo `NIESPEŁNIONE`.

Wynik rundy: `PASS` albo `FAIL`. Przy `FAIL` trzeba wskazać konkretny problem, miejsce, odpowiedzialną rolę i wymaganą poprawkę. Błąd poprawia właściwa rola, a zależne elementy są następnie aktualizowane i ponownie kontrolowane.

### Lyrics i Style Prompt

- Lyrics używa tagów Suno, np. `[Verse]`, `[Chorus]`, `[Bridge]`, `[Outro]`.
- Lyrics nie może zawierać instrukcji technicznych, tempa, instrumentacji ani sposobu wokalu.
- Style Prompt ma być po angielsku, zwięzły i opisywać gatunek, tempo, instrumenty, wokal, rytm, atmosferę, dynamikę i wykonanie.
- Nie wolno polecać bezpośredniego kopiowania stylu konkretnego artysty; należy opisywać cechy muzyczne.

### Kontrola finalna

Po wszystkich rundach Krytyk wykonuje osobną kontrolę końcową, która nie jest dodatkową rundą. Proces może przejść dalej dopiero po `FINAL PASS`. Przy `FINAL FAIL` właściwa rola wykonuje obowiązkową poprawkę, zależne elementy są aktualizowane, a Krytyk sprawdza wynik ponownie.

### Okładka

COVERMASTER uruchamia się dopiero po `FINAL PASS` i zatwierdzeniu TITLE, LYRICS oraz STYLE PROMPT. Przygotowuje scenę, postać lub obiekt, tło, symbolikę, kompozycję, światło, kolorystykę, typografię, tekst i elementy zabronione.

Ówczesny format S-COVER zastąpiła decyzja z 26 listopada. Aktualne pola określa szablon w `prompts/chatgpt-project-instructions.md`.

Domyślnie okładka zawiera TITLE. Jeśli podano artystę lub autora, tekst jest rozszerzany zgodnie ze specyfikacją. Jeżeli użytkownik poda własny tekst okładki, należy użyć dokładnie jego treści bez dodatkowych napisów.

Sekcja S-COVER zawiera finalną specyfikację/prompt okładki, a nie wygenerowany plik graficzny. Specyfikacja nie może zmieniać fabuły, zakończenia, tytułu, symboliki ani zatwierdzonego tekstu.

### Tryby

- AUTO — pełny proces bez pytań między rundami, poza nierozwiązywalnymi sprzecznościami lub brakiem kluczowych danych.
- MANUAL — zatrzymanie po inicjalizacji, każdej pełnej rundzie, FINAL CHECK i specyfikacji COVERMASTER.

### Zasady bezwzględne

- Dokładnie podana liczba pełnych rund.
- PROMPTCISTA obecny w każdej rundzie.
- Każda runda zamknięta przez MODERATORA.
- Poprawki kierowane do właściwych ról.
- Osobna kontrola finalna.
- Brak finalizacji po `FAIL` lub `FINAL FAIL`.
- COVERMASTER dopiero po `FINAL PASS`.
- Zachowanie prawdziwego zakończenia historii.
- Rozdzielenie analizy COVERMASTER od finalnej specyfikacji S-COVER.

### Docelowy format odpowiedzi

```text
--- TITLE ---
<zatwierdzony tytuł>

--- LYRICS ---
<czysty finalny tekst>

--- STYLE PROMPT ---
<finalny prompt dla Suno>

--- COVERMASTER ---
<finalna specyfikacja okładki>

--- S-COVER ---
<finalna specyfikacja/prompt okładki>
```

## 2026-07-22 — EasyTeam: workflow wdrożony

### Status

Zakończone i połączone z gałęzią `main`.

### Zakres wdrożenia

- AUTO pobierało liczbę pełnych rund z ostatniej samodzielnej dodatniej liczby całkowitej w briefie; bez liczby używało 2 rund. Regułę zastąpiono później bezpiecznym parserem i domyślnymi 3 rundami po live Teście 2+1.
- Każda pełna runda ma sześć obowiązkowych etapów: MODERATOR → MUZYK → POETA → PROMPTCISTA → KRYTYK → MODERATOR.
- PROMPTCISTA uczestniczy w każdej rundzie, a Style Prompt rozwija się równolegle z Lyrics.
- Stan zawiera `current_title`, `current_lyrics` i `current_style`; TITLE powstaje najpóźniej w pierwszej rundzie i zmienia się razem z historią.
- Po wszystkich rundach działa osobny finalny gate KRYTYKA. `FAIL` blokuje dalszy proces aż do poprawki i ponownego `PASS`.
- COVERMASTER uruchamia się wyłącznie po finalnym `PASS` i przygotowuje analizę oraz finalną specyfikację S-COVER według ówczesnego szablonu.
- Usunięto UTF-8 BOM ze wszystkich plików tekstowych w repozytorium.

### Weryfikacja i publikacja

- Testy regresyjne: **27/27 PASS**.
- Commit wdrożeniowy: `90e3aff` (`Fix EasyTeam round workflow and final validation`).
- Pull request: `#1`.
- Merge do `main`: `f4ae0f0`.

### Granice projektu

EasyTeam pozostaje zestawem promptów Markdown dla ChatGPT Project. Nie zawiera aplikacji, backendu, bazy danych ani osobnej roli generującej gotowy plik graficzny.

## 2026-07-22 — EasyTeam v1.1: poprawki po teście live

### Status

Kandydat lokalny v1.1 gotowy do przeglądu diffu przed commitem.

### Problemy wykryte w teście live

- pełny prompt ma więcej niż 8000 znaków i nie mieści się w polu ChatGPT Project Instructions,
- sam brief uruchomił AUTO bez oczekiwania na komendę `0`,
- KRYTYK zaakceptował nieuzasadnioną formę `Nový hry` w czeskim tekście.

### Poprawki v1.1

- skrócono pojedynczy `prompts/chatgpt-project-instructions.md` do mniej niż 8000 znaków; loader i drugi project source nie są potrzebne,
- sam brief ustawia stan inicjalizacji i czeka na osobne `0`,
- rozdzielono tolerancję mieszanego wejścia użytkownika od obowiązku standardowego czeskiego wyjścia,
- POETA i KRYTYK otrzymali jednoznaczne reguły dla form `Nový hry` → `Nové hry`,
- dokumentację instalacji ujednolicono z rzeczywistym limitem ChatGPT Project.

### Weryfikacja

- główny prompt: **5973 znaki**, poniżej limitu 8000,
- wykonano dokładnie jeden test akceptacyjny live: **1 PASS / 0 FAIL**,
- sam brief poprawnie czekał na osobne `0`,
- po `0` wykonano dokładnie trzy pełne rundy, a PROMPTER, KRYTYK i końcowy MODERATOR wystąpili w każdej,
- błędy z rund 1 i 2 zostały przekazane do kolejnych rund; TITLE zmienił się z `Ještě jeden level` na `Ještě jeden quest`,
- osobny final gate zwrócił `FINAL GATE: PASS`, a COVERMASTER i S-COVER pojawiły się dopiero potem,
- po teście poprawiono wyłącznie czeskie sformułowanie `celé číslice` na precyzyjne `celého čísla`; zgodnie z decyzją użytkownika nie uruchamiano drugiego testu,
- drugi prompt/source i loader zostały usunięte z projektu ChatGPT; obowiązuje jedno Project Instructions.

## 2026-07-22 — EasyTeam Main: start `GO`

### Status

Wariant `GO` został opublikowany na `main`, wstawiony do Project Instructions i sprawdzony jednym testem live. Wynik dokumentacyjny testu jest lokalnie gotowy do przeglądu przed kolejnym commitem.

### Decyzja

- komendę startową `0` zastąpiono jednoznacznym `GO`, akceptowanym niezależnie od wielkości liter,
- w głównym projekcie pozostają tylko `GO` i `?`,
- usunięto globalne komendy `1–9`, `ano` i `ne`,
- po finalnym wyniku session kończy się bez menu tuningu,
- tuning zostanie zaprojektowany później jako osobny projekt ChatGPT.

### Docelowy przebieg

`brief → GO → wszystkie pełne rundy → finalny PASS → TITLE + LYRICS + STYLE PROMPT + COVERMASTER + S-COVER → koniec session`.

### Weryfikacja statyczna

- główny prompt ma **6126 znaków** i mieści się w limicie 8000,
- repozytorium nie zawiera plików z UTF-8 BOM,
- wszystkie sprawdzane reguły `GO`, rund, final gate i COVERMASTER przeszły kontrolę statyczną,
- nowy live Test 28 z `GO`: **PASS** dla struktury workflow — brief czekał na `GO`, wykonano dokładnie 3 pełne rundy, PROMPTER wystąpił 3 razy, finalny gate zakończył się `PASS`, a COVERMASTER uruchomił się dopiero potem,
- sesja zakończyła się komunikatem o gotowości dla Suno bez menu tuningu,
- decyzja artystyczna użytkownika: `dnes / quest` brzmi wystarczająco podobnie w szybkim czeskim punku i zostaje zaakceptowane jako funkcjonalny rym przybliżony,
- użytkownik przetestował finalny utwór w Suno i samodzielnie przygotował S-cover według wygenerowanej specyfikacji,
- praktyczny rezultat utworu oraz coveru został przez użytkownika oceniony pozytywnie; live acceptance EasyTeam v1.1 zakończył się pełnym `PASS`,
- historyczny live test z komendą `0` pozostaje opisany jako baseline.

## 2026-07-22 — EasyTeam: live Test 2+1 i trzy domyślne rundy

### Wynik testu

- Przeróbka starego utworu `MUŽ, KTERÝ PRODÁVAL VČEREJŠEK` przeszła dwie rundy, a następnie jedną dodatkową pełną rundę `3/3` bez wskazywania konkretnego błędu.
- Po dwóch rundach finalny KRYTYK błędnie zaakceptował m.in. wers `její tvář vybledne, jako by nebylo`.
- Trzecia runda samodzielnie wykryła ten błąd oraz kolejne słabe lub nienaturalne sformułowania, poprawiła pełne Lyrics i Style Prompt, wykonała wszystkie sześć etapów i zakończyła się nowym finalnym `PASS`.
- COVERMASTER uruchomił się dopiero po finalnym `PASS`. Wynik live Testu 2+1: **PASS**.

### Zmiana reguły

- Bez podanej liczby EasyTeam wykonuje domyślnie 3 pełne rundy.
- Jawnie podane 1, 2, 5 lub inne dodatnie liczby rund nadal są respektowane.
- Parser rozpoznaje jawne określenia liczby rund albo końcową liczbę zwartego briefu, ale ignoruje tempo (`94 BPM`), lata, daty, numery sekcji (`[Verse 2]`) i liczby we wklejonych Lyrics.

## 2026-07-22 — EasyTeam: live Test 3 i twarde bramki Suno

### Przebieg

- Brief: angielska opowieść noir w zapomnianym amerykańskim miasteczku, surowy old-school East Coast boom-bap, 3 rundy.
- Workflow wykonał dokładnie trzy pełne rundy; PROMPTER uczestniczył w każdej, błędy z rund 1 i 2 przeszły dalej, a osobny final gate zwrócił `PASS` przed COVERMASTER.
- Tytuł zmienił się z `Mercy Bell After Midnight` na `No Sirens in Mercy Bell`, zgodnie ze zmianą głównego motywu.

### Błędy wykryte dopiero w praktycznym teście Suno

- Pierwszy eksport przekroczył dopuszczalne 5000 znaków Lyrics, mimo że KRITIK i final gate zwróciły `PASS`.
- Po skróceniu tekstu Suno odrzuciło frazę `fifty grand` jako producer tag/nazwę konkretnego twórcy, choć w historii oznaczała kwotę pieniędzy.
- Bezpieczna poprawka zachowująca sens: `Bring the payoff to County Bridge—alone, no lights.`

### Wnioski i poprawki

- BÁSNÍK ma bezpieczny cel 4500 znaków, a 5000 znaków wraz ze spacjami, nowymi liniami i tagami sekcji jest limitem bezwzględnym.
- KRITIK liczy cały blok Lyrics przed każdym `PASS`, podaje wynik przy przekroczeniu i wymusza skrócenie przed ponownym final gate.
- TITLE, Lyrics, Style Prompt i Negative Prompt są sprawdzane pod kątem prawdziwych nazw, aliasów i tagów artystów/producentów oraz dwuznacznych fraz rozpoznawanych przez Suno.
- Główny prompt po zmianie ma 6967 znaków, przeszedł kontrolę BOM i został zsynchronizowany z Project Instructions `Suno EasyTeam`.
- Po poprawkach Suno przyjęło utwór, a słuchacz rozpoznał klimat kojarzony z Wu-Tang mimo braku tej nazwy w finalnych polach. Końcowy wynik Testu 3: **PASS**.
- Pełne automatyczne potwierdzenie, że nowe bramki zadziałają już przy pierwszym eksporcie, pozostaje zadaniem kolejnego testu regresyjnego.

## 2026-07-24 — EasyTeam v1.1: stabilna ocena po testach

### Status

Wersja **v1.1** jest stabilna. Wydanie GitHub `EasyTeam v1.1 - GO live acceptance` pozostaje opublikowane jako pełne wydanie, nie jako draft ani prerelease.

### Ocena UŻYTKOWNIKA

- Po przeprowadzonych testach UŻYTKOWNIK ocenił EasyTeam na **celujący**.
- Nie dodano kolejnych funkcji do głównego workflow; utrzymano prosty przebieg `brief → GO → AUTO → final PASS → Suno`.
- Tuning pozostaje świadomie poza zakresem v1.1 i będzie osobnym projektem.

## 2026-08-07 — Limit Lyrics 3000 i tylko wynik finalny

- Ustawiono twardy limit całego bloku Lyrics na 3000 znaków wraz ze spacjami, nowymi liniami i tagami sekcji.
- Wszystkie rundy, poprawki i kontrole po `GO` odbywają się wewnętrznie.
- UŻYTKOWNIK otrzymuje jedną odpowiedź dopiero po finalnym `PASS`: TITLE, LYRICS, STYLE PROMPT, COVERMASTER i S-COVER.
- Zsynchronizowano główny prompt, role, workflow, QA, dokumentację oraz angielską lokalizację.

## 2026-11-26 — S-cover: format kwadratowy

- Nowy obowiązujący format: 1024 × 1024 px, proporcje 1:1 (również uproszczone 1:1).
- Zsynchronizowano główne prompty CZ/EN, COVERMASTER, dokumentację, przykłady i kryteria QA. Poprzednie wpisy opisują historyczny format.
- Praktyczny test tworzenia nowej piosenki pozostaje do wykonania.

## 2027-01-01 — Inicjalizacja z GitHuba i główna bramka rymów

- Dodano AGENTS.md jako punkt wejścia, a ustawienia projektu ChatGPT wskazują aktualne instrukcje na main; odczyt 13/13 plików potwierdzony.
- Rymy są głównym kryterium: jeden wadliwy rym oznacza FAIL w każdej rundzie i final gate. Przy nieskutecznym schemacie BÁSNÍK może zmienić schemat, przepisać zwrotkę lub cały tekst, zachowując brief.
- Zaktualizowano główny prompt, role BÁSNÍK/KRITIK, rubrykę QA i dziennik decyzji. Test pełnego AUTO pozostaje do wykonania.

## 2027-01-01 — Konsolidacja workflow: cztery role AI

- KRYTYK przejął prowadzenie rund od MODERATORA; PROMPTER przejął przygotowanie okładki od COVERMASTER.
- Zachowano sześć etapów rundy, osobny final gate, twardą bramkę rymów, końcową kontrolę okładki, limit 3000 znaków i format 1024 × 1024, 1:1. Zachowano wszystkie sekcje końcowe.
- Zaktualizowano AGENTS.md, główne prompty CZ/EN, aktywne role, workflow, dokumentację i listę testów regresyjnych. Dawne definicje ról zachowano w archiwum. Test praktyczny AUTO pozostaje do wykonania.

## 2027-01-01 — Usunięcie osobnej sekcji analizy okładki i audyt

- PROMPTER analizuje okładkę wewnętrznie i zwraca jedynie S-COVER po finalnym PASS. Kontrola gotowej specyfikacji przez KRYTYKA następuje po jej utworzeniu, przed eksportem.
- Ujednolicono instrukcje CZ/EN, aktywne role, workflow, dokumentację i kryteria QA. Dwa wcześniejsze przykłady diagnostyczne zarchiwizowano; wcześniejsze piosenki i historyczne wyniki testów zachowano.
- Dodano test regresyjny 33 i poprawiono sprzeczne przykłady QA. Pełny test generowania AUTO pozostaje do wykonania.
- Wynik audytu statycznego: 22/22 warunków PASS, skan 18 aktywnych dokumentów — zero odwołań do wycofanych ról/sekcji. Brak deklaracji zaliczenia testu live.

## 2027-01-01 — Końcowy test akceptacyjny EasyTeam

- Wykonano test tekstowy AUTO na briefie o zegarmistrzu (polski, progresywny metal symfoniczny, 94 BPM, domyślne trzy rundy) po osobnej komendzie GO.
- Artefakt: [Cena jednego świtu](examples/cena-jednego-switu.md); wynik tekstowy PASS, 984 znaków Lyrics, 3 zdania Style Prompt, specyfikacja S-COVER 1024 × 1024 i 1:1.
- Wyniki i ograniczenia udokumentowano w [QA](qa/regression-test-results.md). Generowanie i odsłuch w Suno nie były jeszcze wykonane; test w istniejącym czacie, bez niezależnej obserwacji wewnętrznych etapów.
- Użytkownik wskazał [Jaszczurka na chmurce](https://suno.com/s/bRFRfd9b7LIQaFPh) jako odrębny utwór referencyjny. Status wydania stabilnego pozostaje do potwierdzenia po praktycznej akceptacji nowej piosenki.

## 2027-01-01 — Obowiązkowy Negative Style

- Użytkownik zdecydował, że AVOID / NEGATIVE PROMPT jest obowiązkowy dla każdego wyniku, bez przełącznika ON/OFF. PROMPTER dobiera i aktualizuje spójne, angielskie wykluczenia w każdej rundzie; KRYTYK odrzuca brak, pustą sekcję lub wadliwy Avoid przed finalnym PASS.
- Zaktualizowano oba prompty, aktywne role, workflow, dokumentację, rubrykę QA i scenariusz regresji 34. Uzupełniono eksport „Cena jednego świtu” o zaproponowaną sekcję Avoid; wcześniejszy test zachowano jako historyczny wynik.
- Kontrola statyczna: 17/17 PASS, długości promptów CZ 7882 i EN 7904 znaków; nowego pełnego AUTO i odsłuchu w Suno nie wykonano.

## 2027-01-01 — Publikacja EasyTeam v1.2

- Opublikowano [EasyTeam v1.2](https://github.com/GoodmanTrinec/EasyTeam/releases/tag/v1.2) jako najnowsze wydanie GitHub. Tag wskazuje zweryfikowany commit `42da9986f9e219dcd58d6469da23ee12a2ade6b1`.
- Powtórna kontrola statyczna instrukcji i eksportu: **17/17 PASS**. Wydanie dokumentuje działanie prompt-packa i test tekstowy; wygenerowanie i odsłuch nowego utworu w Suno nie zostały potwierdzone.
- Lokalny pull z narzędzia nie powiódł się z powodu blokady zapisu `.git/FETCH_HEAD`; synchronizacja wymaga uruchomienia git pull przez użytkownika.
