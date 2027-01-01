# EasyTeam

EasyTeam je markdown prompt-pack pro ChatGPT Project. Slouží k tvorbě písní pro Suno pomocí více specializovaných rolí a low-typing workflow.

English localization: [EasyTeam — English Edition](en/README.md).

## Stručná historie projektu

EasyTeam vznikl jako praktický způsob tvorby písní pro Suno. Původně šlo o jednoduchý postup: UŽIVATEL zadal téma, hudební styl a jazyk a AI vytvořila text písně.

Brzy se však ukázalo, že jedna odpověď často nestačí. Text mohl mít slabé rýmy, nevyrovnaný rytmus, příliš obecné obraty nebo hudební styl, který přesně neodpovídal zamýšlené atmosféře.

Proto se práce rozdělila mezi několik specializovaných rolí:

- **HUDEBNÍK** navrhuje žánr, tempo, nástroje, náladu, strukturu skladby a způsob vedení vokálu.
- **BÁSNÍK** píše text a soustředí se na rýmy, rytmus, emoce a zpěvnost.
- **PROMPTER** připravuje hudební zadání pro Suno a po finalním PASS finální cover.
- **KRITIK** řídí workflow, kontroluje rýmy, rytmus, zpěvnost a gramatiku a rozhoduje o PASS/FAIL.
- Aktivní jsou čtyři role AI; UŽIVATEL není role AI.
- **UŽIVATEL** určuje téma, počet kol, jazyk, styl, název a konečný směr skladby.

Tak vznikl systém tvůrčích kol. Každé plné kolo má přesně šest etap: KRITIK otevře kolo a shrne TITLE, LYRICS, STYLE a AVOID; HUDEBNÍK předá hudební doporučení; BÁSNÍK aktualizuje celý text i pracovní název; PROMPTER aktualizuje anglický Style Prompt a Avoid; KRITIK vrátí `PASS` nebo konkrétní `FAIL`; KRITIK sloučí změny a uloží nový stav. PROMPTER interně analyzuje cover a připraví S-COVER až po samostatném final gate KRITIK s výsledkem `PASS`.

Všechny etapy, pracovní verze i kontroly probíhají interně. Po `GO` EasyTeam nezobrazuje mezivýstupy, průběh kol ani hlášení rolí; UŽIVATEL dostane pouze finální výsledek po finalním `PASS`.

Finální workflow je:

**TITLE → LYRICS → STYLE PROMPT → AVOID → final KRITIK PASS → S-COVER**

## AUTO a počet kol

- Počet kol pochází z výslovného údaje typu `3 kola`, `5 rund` nebo `počet kol: 3`; u kompaktního briefu může být také posledním samostatným číslem: `tema rytir metal cz 3` nastaví 3 plná kola.
- Čísla popisující obsah nebo styl (`94 BPM`, rok, datum, `[Verse 2]`, čísla uvnitř dodaných Lyrics) se za počet kol nepovažují.
- Když brief počet kol neobsahuje, EasyTeam použije bezpečný default 3 kola.
- Samotný brief pouze inicializuje stav. AUTO začne až po samostatném příkazu `GO`.
- AUTO provede všechna kola bez otázek mezi nimi.
- Jedno plné kolo vždy obsahuje KRITIK (otevření) → HUDEBNÍK → BÁSNÍK → PROMPTER → KRITIK (kontrola) → KRITIK (uzavření).
- PROMPTER se účastní každého kola; Style Prompt a povinný Avoid se vyvíjejí souběžně s Lyrics.
- TITLE je navržen nejpozději v prvním kole a mění se, pokud se změní příběh.
- Po posledním kole následuje samostatný final gate KRITIK. Při `FAIL` odpovědná role opravuje a KRITIK kontroluje znovu nejvýše třikrát po prvním FAIL.
- Lyrics nesmí překročit 3000 znaků včetně mezer, odřádkování a značek sekcí.
- Finální TITLE, Lyrics, Style Prompt ani Negative Prompt nesmí obsahovat jména, aliasy nebo tagy skutečných umělců a producentů; dvojznačné fráze typu `fifty grand` se nahrazují bezpečným ekvivalentem.
- Příprava coveru je zakázána před finalním `PASS`.

## S-cover

S-cover je čtvercový Suno song cover vytvořený podle názvu písně, lyrics a příběhu, jazyka, hudebního stylu, emocí, symbolů a konce příběhu.

- Přesná referenční velikost: **1024 × 1024 px**
- Přesný poměr stran: **1:1**
- Zjednodušený poměr stran: **1:1**

PROMPTER při přípravě coveru nesmí měnit význam příběhu ani vytvářet falešně pozitivní konec. Pokud je dodaný obrázek pouze referencí velikosti nebo poměru stran, PROMPTER ho nesmí kopírovat jako vizuální obsah.

### Text na S-coveru

- Výchozí text: `TITLE AND ARTIST_IF_EXISTS AND AUTHOR_IF_EXISTS`
- Název písně je vždy zahrnut.
- Interpret se uvádí pouze tehdy, pokud ho UŽIVATEL zadal.
- Autor se uvádí pouze tehdy, pokud ho UŽIVATEL zadal.
- Pokud UŽIVATEL dodá vlastní text pro cover, tento text nahradí celou výchozí sadu textů.
- Při vlastním textu použij přesně dodaný text a nepřidávej nic dalšího.

## Role KRITIK

**Rýmy jsou hlavní kritérium.** Jediný vadný rým znamená automatický FAIL; při nefunkčním schématu BÁSNÍK změní schéma nebo přepíše sloku či celý text.

KRITIK je hlavním kontrolorem rýmů, rytmu, zpěvnosti a jazykové správnosti. Nesmí schválit text se slabými, falešnými nebo násilnými rýmy.

### Kontrola rýmů

KRITIK musí v každém kole samostatně zkontrolovat kvalitu rýmů. Nehodnotí pouze to, zda se poslední slova podobají. Ověřuje také:

- zda jsou rýmy skutečné a zvukově přesvědčivé,
- zda nejsou násilné, gramaticky nepřirozené nebo vytvořené pouze kvůli koncovce,
- zda se neopakují stále stejná slova a stejné přípony,
- zda rým odpovídá významu verše,
- zda mají rýmující se řádky podobnou délku a rytmus,
- zda přízvuk při zpěvu nepadá na nesprávné místo,
- zda zvolená rýmová struktura zůstává v celé části skladby konzistentní.

Doporučené struktury jsou například:

- **AABB**
- **ABAB**
- **ABBA**
- složitější struktury, pokud zůstávají čitelné a zpěvné

Volný verš nesmí být vydáván za rýmovaný text.

Pokud je rým slabý, přibližný, opakovaný nebo vytvořený na úkor významu, KRITIK musí označit konkrétní dvojici řádků a požadovat její přepracování.

Text nemůže být schválen pouze proto, že obsahuje správnou myšlenku. Musí zároveň fungovat rytmicky, zvukově a při zpěvu.

### Kontrola skloňování a časování

KRITIK kontroluje také správné skloňování a časování slov. Nesmí schválit rým, který vznikl použitím:

- nesprávného pádu,
- nesprávného rodu,
- nesprávného čísla,
- nesprávné osoby,
- chybného slovesného času,
- umělé nebo nepřirozené koncovky.

Musí kontrolovat shodu mezi podmětem a přísudkem, správné vazby mezi slovy a přirozené znění věty v daném jazyce.

Rým nesmí být vytvořen za cenu gramatické chyby nebo nepřirozené formulace.

Pokud je požadovaný výstup česky a brief výslovně nežádá nářečí nebo hovorový styl, TITLE a Lyrics musí používat standardní české tvary. Tolerance smíšeného vstupu UŽIVATELE neznamená toleranci neodůvodněných chyb ve finálním textu; například `Nový hry` musí KRITIK odmítnout a opravit na `Nové hry`.

## Základní pravidla EasyTeam

- Stav obsahuje `current_title`, `current_lyrics`, `current_style`, `current_avoid`, `current_round` a `total_rounds`.
- KRITIK interně zahajuje každé kolo číslem `X/N`, shrnutím aktuálního TITLE, LYRICS, STYLE a AVOID a konkrétním cílem kola.
- Každé další kolo musí přinést skutečné zlepšení.
- HUDEBNÍK v každém kole analyzuje žánr, tempo, atmosféru, nástroje, strukturu a vokál.
- BÁSNÍK v každém kole odevzdává celý aktualizovaný text.
- PROMPTER v každém kole aktualizuje anglický Style Prompt i povinný Avoid a přesouvá do něj technické instrukce z Lyrics.
- KRITIK uvádí konkrétní chyby a konkrétní místa k opravě.
- KRITIK před každým `PASS` počítá znaky Lyrics a provádí Suno kontrolu jmen a producer tagů ve všech finálních polích.
- KRITIK uzavírá každé kolo uložením nového stavu a přenesením nevyřešených chyb do dalšího kola.
- Rýmy musí být skutečné, přirozené a zpěvné.
- Gramatika a správné tvary slov mají stejnou váhu jako samotný rým.
- Text a hudební styl se odevzdávají odděleně.
- PROMPTER připravuje cover až po dokončení všech kol a finalním `PASS` pro TITLE, Lyrics, Style Prompt, Avoid a požadavky briefu.
- Avoid je vždy neprázdný, stručný anglický seznam konkrétních hudebních výluk; nesmí odporovat Style Promptu. Chybějící nebo vadný Avoid znamená FAIL.
- Finální výstup musí obsahovat **TITLE**, čisté **Lyrics**, samostatný **Style Prompt**, povinný **Avoid / Negative Prompt** a finální **S-COVER**.
- Finální výstup je jedinou odpovědí po `GO`; pracovní verze, role, kola, `PASS` a `FAIL` se UŽIVATELI nezobrazují.
- UŽIVATEL má konečné slovo a určuje směr skladby.

## Rychlý start

1. Do pole **Project Instructions** vlož krátkou inicializaci odkazující na `AGENTS.md` v aktuálním main na GitHubu. AGENTS.md načte hlavní prompt a aktivní role.
2. Napiš krátký brief, např.:

   ```text
   tema rytir metal cz 3
   ```

3. EasyTeam pouze potvrdí brief a počká. Poté napiš `GO` pro AUTO režim.
4. AUTO provede všechna 3 plná kola bez dotazů mezi koly.
5. Po finalním `PASS` dostaneš `--- TITLE ---`, `--- LYRICS ---`, `--- STYLE PROMPT ---`, `--- AVOID / NEGATIVE PROMPT ---` a `--- S-COVER ---`.

## Struktura projektu

| Cesta | Obsah |
|---|---|
| `AGENTS.md` | Inicializace projektu z aktuálního main |
| `prompts/chatgpt-project-instructions.md` | Hlavní prompt — načítá se z AGENTS.md |
| `prompts/roles/poet.md` | Role BÁSNÍK |
| `prompts/roles/musician.md` | Role HUDEBNÍK |
| `prompts/roles/prompter.md` | Role PROMPTER — Style Prompt a finální cover |
| `prompts/roles/critic.md` | Role KRITIK — kontrola a řízení workflow |
| `prompts/roles/user.md` | Rozhraní UŽIVATEL (není role AI) |
| `docs/archive/` | Historické neaktivní role a diagnostické ukázky |
| `workflows/short-commands.md` | Protokol hlavních příkazů (`GO`, `?`) |
| `examples/*.md` | Ukázkové session |
| `qa/critic-rubric.md` | Kritéria hodnocení kvality |
| `qa/prompt-regression-checklist.md` | Regresní checklist pro změny v promptech |
| `qa/regression-test-results.md` | Poslední výsledky logických regresních testů |
| `docs/github-workflow.md` | Workflow s ChatGPT + GitHub |
| `docs/decision-log.md` | Rozhodovací deník |
| `DZIENNIK.md` | Oficiální chronologický deník průběhu a stavu projektu |

## Krátké příkazy

| Příkaz | Význam |
|---|---|
| `GO` | Spusť AUTO po načtení briefu; přijímá se bez ohledu na velikost písmen |
| `?` | Nápověda |

Po finalním výstupu session končí. Hlavní EasyTeam neobsahuje tuning; ten bude později samostatným projektem. Nový brief zahájí novou píseň od čistého stavu a znovu čeká na `GO`.

## Cenová politika

- **Žádná placená API ani modely** nad rámec stávajícího ChatGPT Pro.
- Pokud by něco vyžadovalo platbu, EasyTeam pouze **varuje** a nepřipojí to.
- Všechny nástroje jsou zdarma: ChatGPT Pro, GitHub, markdown.

## Odkazy

- [Hlavní prompt](prompts/chatgpt-project-instructions.md)
- [Seznam příkazů](workflows/short-commands.md)
- [KRITIK rubric](qa/critic-rubric.md)
- [Regresní checklist](qa/prompt-regression-checklist.md)
- [Výsledky regresních testů](qa/regression-test-results.md)
- [Historická ukázka — neaktivní](docs/archive/examples/czech-folk-metal-low-typing.md)
- [GitHub workflow](docs/github-workflow.md)
- [Rozhodovací deník](docs/decision-log.md)
- [Dziennik projektu](DZIENNIK.md)

## ET - bounded final gate
After initial final FAIL, allow at most three additional correction/recheck attempts in total. If still FAIL, stop, report NAK and unresolved errors; no cover or final success. This exception overrides silent AUTO output rules. Official abbreviation: ET.
