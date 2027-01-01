# EasyTeam — Index projektu

EasyTeam je **markdown prompt-pack pro ChatGPT Pro**, ne aplikace.
Cílem je tvorba písní pro Suno pomocí multi-agentního workflow s minimem psaní.

Anglická lokalizace: [en/README.md](en/README.md).

## Struktura

| Cesta | Obsah |
|---|---|
| README.md | Úvod, koncept, historie projektu |
| INDEX.md | **Tento soubor** — mapa celého projektu |
| DZIENNIK.md | Oficiální chronologický deník průběhu a stavu projektu |
| prompts/ | Hlavní prompt pro ChatGPT Project Instructions a definice rolí |
| AGENTS.md | Inicializace z aktuálního main |
| prompts/roles/ | Čtyři role AI (KRITIK, BÁSNÍK, HUDEBNÍK, PROMPTER) a rozhraní UŽIVATEL |
| docs/archive/roles/ | Historické neaktivní role |
| workflows/ | Protokoly a pravidla interakce |
| examples/ | Hotové historické skladby a aktuální ukázka GET STARTED (`empty-go-recovery.md`) |
| qa/ | Kritéria kvality, regresní checklisty |
| docs/ | Dokumentace workflow s ChatGPT a GitHubem |

## Interakce

- **Low-typing**: stačí krátký brief a samostatné `GO`.
- `GO` = AUTO start po načtení briefu; velikost písmen se neřeší.
- `?` = stručná nápověda.
- Čísla `0`–`9`, `ano` a `ne` nejsou globální příkazy hlavního projektu.

## Pravidla

- **Žádné placené API ani modely** nad rámec stávajícího ChatGPT Pro.
- Pokud by něco vyžadovalo platbu, EasyTeam pouze varuje a nepřipojí to.
- GitHub je primární zdroj pravdy; do repozitáře patří jen oficiální markdown, příklady, QA a konfigurace.
- Počet kol v AUTO pochází pouze z výslovného údaje o kolech nebo z koncového čísla kompaktního briefu; `94 BPM`, roky a čísla v Lyrics se ignorují. Chybějící počet znamená 3 kola.
- Samotný brief pouze inicializuje stav a čeká na samostatný příkaz `GO`; bez něj AUTO nezačne.
- Plné kolo je **KRITIK (otevření) → HUDEBNÍK → BÁSNÍK → PROMPTER → KRITIK (kontrola) → KRITIK (uzavření)** a AUTO se mezi koly neptá.
- Celý průběh kol je interní; po `GO` se nezobrazují mezivýstupy ani hlášení rolí, pouze finální výsledek po `PASS`.
- Stav obsahuje `current_title`, `current_lyrics`, `current_style` a `current_avoid`; TITLE vznikne nejpozději v prvním kole a sleduje změny příběhu.
- Po všech kolech následuje samostatný final gate KRITIK; PROMPTER připravuje cover pouze po `PASS`.
- Lyrics mají tvrdý limit 3000 znaků včetně mezer, odřádkování a značek; před `PASS` se současně kontrolují jména, aliasy a tagy skutečných umělců či producentů.
- Avoid je povinný, stručný anglický seznam konkrétních výluk; chybějící, prázdný nebo rozporný Avoid znamená FAIL.
- Výstupem je vždy **TITLE → Lyrics → Style Prompt → Avoid → S-COVER**.
- S-cover používá přesnou velikost **1024 × 1024 px**, poměr **1:1** a zjednodušený poměr **1:1**.
- Vstup toleruje mix PL/CZ/EN a nářečí po naszymu.
- Český výstup je standardní čeština, pokud brief výslovně nepožaduje nářečí nebo hovorový styl.
- Project Instructions odkazují na `AGENTS.md`; hlavní prompt se načítá z GitHubu.

## Plánované artefakty

- AGENTS.md — inicializace
- prompts/chatgpt-project-instructions.md — hlavní prompt
- prompts/roles/poet.md — role BÁSNÍK
- prompts/roles/musician.md — role HUDEBNÍK
- prompts/roles/prompter.md — role PROMPTER
- prompts/roles/critic.md — role KRITIK
- prompts/roles/user.md — role UŽIVATEL
- workflows/short-commands.md — protokol krátkých příkazů
- docs/archive/examples/czech-folk-metal-low-typing.md — historická ukázka (neaktivní)
- docs/archive/examples/pop-ballad-auto.md — historická ukázka (neaktivní)
- examples/empty-go-recovery.md — ukázka `GO` bez briefu
- qa/critic-rubric.md — kritéria hodnocení kvality
- qa/prompt-regression-checklist.md — regresní checklist
- qa/regression-test-results.md — poslední výsledky logických regresních testů
- docs/github-workflow.md — workflow s GitHubem
- docs/decision-log.md — rozhodovací deník
- DZIENNIK.md — chronologický průběh, stav implementace a odkazy na releasové commity
