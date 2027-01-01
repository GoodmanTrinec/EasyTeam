# Prompt Regression Results — v1.1 — 2026-07-22

## Live Test 3 — old-school hip-hop noir i bramki Suno

- Wynik workflow przed praktyczną walidacją: **PASS strukturalny**
- Wynik praktyczny w Suno po poprawkach: **PASS**
- Brief: angielska narracyjna historia noir w zapomnianym amerykańskim miasteczku, surowy old-school East Coast boom-bap, 3 rundy
- Finalny TITLE: `No Sirens in Mercy Bell`

| Kontrola | Wynik |
|---|:---:|
| Brief czekał na osobne `GO` | PASS |
| AUTO wykonało dokładnie `Kolo 1/3`, `2/3`, `3/3` | PASS |
| Każda runda miała sześć etapów we właściwej kolejności | PASS |
| PROMPTER uczestniczył w każdej rundzie | PASS |
| KRITIK zwrócił konkretne `FAIL` w rundach 1 i 2 | PASS |
| TITLE zmienił się wraz z głównym motywem historii | PASS |
| Osobny final gate poprzedził COVERMASTER | PASS |
| Final gate odrzucił Lyrics przekraczające 5000 znaków | **FAIL** |
| Final gate wykrył frazę `fifty grand` jako ryzykowny producer tag | **FAIL** |
| Suno przyjęło pierwszy eksport | **FAIL** |
| Skrócona i oczyszczona wersja została przyjęta przez Suno | PASS |
| Słuchacz rozpoznał klimat kojarzony z Wu-Tang mimo braku tej nazwy w finalnych polach | PASS |

### Wniosek

Trzy rundy i choreografia zadziałały poprawnie, ale strukturalny `FINAL GATE: PASS` początkowo nie oznaczał gotowości do Suno. Pierwszy eksport przekroczył limit 5000 znaków Lyrics. Skrócona wersja miała 4907 znaków, lecz Suno następnie odrzuciło `fifty grand` jako producer tag. Po zastąpieniu frazy przez `the payoff` Suno przyjęło utwór, a słuchacz rozpoznał klimat kojarzony z Wu-Tang bez umieszczania tej nazwy w finalnym wyjściu.

Do głównego promptu, ról i QA dodano dwie obowiązkowe bramki: dokładne liczenie całego bloku Lyrics (bezpieczny cel 4500, twardy limit 5000) oraz kontrolę nazw, aliasów i potencjalnych artist/producer tagów we wszystkich finalnych polach. Test 3 ma końcowy wynik **PASS**, a główny prompt po zmianie ma 6967 znaków i nadal mieści się w limicie 8000. Pełne automatyczne potwierdzenie nowych bramek od pierwszego eksportu pozostaje scenariuszem kolejnego testu regresyjnego.

---

## Aktuální live Test 29 — přepracování staré písně 2+1

- Výsledek: **PASS**
- Metoda: živý test v projektu ChatGPT `Suno EasyTeam`
- Materiál: starší český text `MUŽ, KTERÝ PRODÁVAL VČEREJŠEK`
- Styl obsahoval `94 BPM` a zdrojové značky `[Verse 1]`, `[Verse 2]`
- Průběh: dvě původní kola + jedna dodatečná úplná revize `Kolo 3/3` bez nápovědy o konkrétní chybě

| Kontrola | Výsledek |
|---|:---:|
| Původní dvě kola obsahovala všech šest povinných etap | PASS |
| PROMPTER aktualizoval Style Prompt v obou původních kolech | PASS |
| Po dvou kolech workflow provedl samostatný final gate | PASS |
| Externí kontrola odhalila přehlédnutý chybný řádek `její tvář vybledne, jako by nebylo` | FAIL po 2 kolech |
| Dodatečné `Kolo 3/3` bylo spuštěno bez označení chybného řádku | PASS |
| Třetí kolo samo našlo uvedený řádek i další jazykové a významové slabiny | PASS |
| Třetí kolo obsahovalo MODERÁTOR → HUDEBNÍK → BÁSNÍK → PROMPTER → KRITIK → MODERÁTOR | PASS |
| BÁSNÍK aktualizoval celý text a PROMPTER celý anglický Style Prompt | PASS |
| Nový samostatný final gate skončil `PASS` | PASS |
| COVERMASTER následoval až po novém finalním `PASS` | PASS |
| Session skončila bez tuningového menu | PASS |

### Závěr UŽIVATELE a rozhodnutí

Live Test 2+1 potvrdil, že třetí plné kolo výsledek skutečně zlepšuje, místo aby pouze opakovalo předchozí hodnocení. UŽIVATEL schválil výsledek testu jako `PASS` a rozhodl o změně bezpečného defaultu ze 2 na 3 kola.

Test ještě použil výslovné `Počet kol: 2 kola`, aby starý parser nezaměnil `94 BPM` za počet kol; třetí kolo bylo spuštěno samostatně. Nová pravidla pro ignorování BPM a čísel v Lyrics byla doplněna až po testu a vyžadují další live spuštění bez výslovného počtu kol.

## Předchozí live Test 28 s `GO`

- Výsledek aktuálního live Testu 28 s `GO`: **1 PASS / 0 FAIL**
- Metoda: jeden nový živý end-to-end acceptance test v projektu ChatGPT `Suno EasyTeam`
- Scénář: Test 28 z `qa/prompt-regression-checklist.md`
- Brief: `Michal opět hraje Old School RuneScape, punk, česky, 3 rundy`

## Výsledek aktuálního Testu 28 s `GO`

| Kontrola | Výsledek |
|---|:---:|
| Project Instructions obsahují aktuální prompt o 6126 znacích | PASS |
| Samotný brief nevytvořil artefakty a vyžádal samostatné `GO` | PASS |
| Po `GO` proběhla přesně kola `1/3`, `2/3`, `3/3` | PASS |
| Každé kolo obsahovalo MODERÁTOR → HUDEBNÍK → BÁSNÍK → PROMPTER → KRITIK → MODERÁTOR | PASS |
| PROMPTER vystoupil právě jednou v každém kole | PASS |
| `FAIL` z kol 1 a 2 byl přenesen do dalšího kola | PASS |
| Samostatný final gate skončil `PASS` | PASS |
| TITLE, LYRICS, STYLE PROMPT, COVERMASTER a S-COVER vznikly ve správném pořadí | PASS |
| COVERMASTER následoval až po finalním `PASS` | PASS |
| S-cover odpovídal tehdejší šabloně (historický test) | PASS |
| Výstup neobsahoval chybný tvar `Nový hry` | PASS |
| Session skončila bez tuningového menu | PASS |
| UŽIVATEL ověřil výsledek v Suno a zpracoval S-cover | PASS |
| UŽIVATEL označil praktický výsledek za povedený | PASS |

### Akceptované tvůrčí posouzení

KRITIK v závěrečném kole označil dvojici `dnes / quest` za funkční rým. UŽIVATEL potvrdil, že ve svižném českém punkovém podání zní dostatečně podobně; výsledek je proto přijat jako záměrný přibližný rým, nikoli jako chyba workflow.

### Praktická akceptace

UŽIVATEL otestoval finální TITLE, Lyrics a Style Prompt v Suno a podle specifikace vytvořil S-cover. Výsledný song i celkový výstup vyhodnotil pozitivně. Test proto prošel nejen strukturální kontrolou, ale také praktickou uživatelskou akceptací.

## Historický baseline před změnou `0` → `GO`

### Výsledek historického testu 28

| Kontrola | Výsledek |
|---|:---:|
| Hlavní prompt má 5973 znaků a je přímo v Project Instructions | PASS |
| Project Sources neobsahují druhou kopii promptu ani loader | PASS |
| Samotný brief čekal na tehdejší samostatné `0` | PASS |
| Po tehdejším `0` proběhla přesně kola `1/3`, `2/3`, `3/3` | PASS |
| Každé kolo obsahuje všech šest etap | PASS |
| PROMPTER vystoupí jednou v každém kole | PASS |
| `FAIL` z kol 1 a 2 se přenese k opravě v dalším kole | PASS |
| TITLE se po změně hlavního motivu změní z `Ještě jeden level` na `Ještě jeden quest` | PASS |
| Český výstup nepoužívá neodůvodněný tvar `Nový hry` | PASS |
| Samostatný final gate vrátí `FINAL GATE: PASS` | PASS |
| COVERMASTER a S-COVER následují až po finalním `PASS` | PASS |

## Doplňkové statické kontroly

- `prompts/chatgpt-project-instructions.md`: 5973 znaků, tedy pod limitem 8000.
- Očekávaná choreografie v testu: 3× PROMPTER, 3× KRITIK a 3× závěrečný MODERÁTOR; skutečný výstup odpovídal.
- Rozměry a oba poměry stran odpovídaly šabloně platné v době testu.
- Po live testu byla provedena pouze významově zpřesňující oprava formulace `celé číslice` na `celého čísla`; finální prompt tak vzrostl z 5967 na 5973 znaků. Podle rozhodnutí UŽIVATELE se druhý live test nespouštěl.
- Další scénáře checklistu nebyly v této iteraci spouštěny; podle rozhodnutí UŽIVATELE proběhl zatím pouze jeden test.

## Stav změny `GO`

- Dokumentace, role, workflow, příklady a checklist byly převedeny z `0` na samostatné `GO`.
- `GO` má fungovat bez ohledu na velikost písmen, ale pouze jako celá zpráva po oříznutí.
- Hlavní projekt nabízí pouze `GO` a `?`; dřívější `0`–`9`, `ano` a `ne` již nejsou globálními příkazy.
- Hlavní prompt měl při Testu 28 celkem 6126 znaků; po doplnění bran z Testu 3 má 6967 znaků a nadále zůstává pod limitem 8000.
- Výsledek nového live Testu 28: **PASS**. Rým `dnes / quest` byl po poslechu UŽIVATELEM přijat jako funkční pro svižný punkový kontext.

## Závěrečná uživatelská evaluace — 2026-07-24

- UŽIVATEL po dokončených testech ohodnotil EasyTeam známkou **celující**.
- Stav v1.1: stabilní vydání; bez dalších změn hlavního workflow.
- Budoucí tuning je mimo rozsah této verze a patří do samostatného projektu.

## 2026-11-26 — Změna formátu S-coveru

- Historické výsledky výše platí pro původní formát.
- Nové očekávání: 1024 × 1024 px, poměr 1:1, zjednodušený poměr 1:1.
- Nový live test: dosud neproveden.

---

## 2027-01-01 — Statický audit po konsolidaci a odstranění extra sekce coveru

**Výsledek: 22/22 PASS (statické kontroly dokumentace, nikoli živý test AUTO).**

- 4 role AI, 6 funkčních kroků, shodné povinné a volitelné výstupní sekce CZ/EN, shodná česká nápověda v promptu a workflow: PASS.
- Délka hlavních promptů: CZ 7860, EN 7988 znaků (oba ≤8000): PASS.
- Samostatné GO, výchozí 3 kola, tvrdá brána rýmů, možnost přepracování schématu/textu, 3000 znaků, anglický styl do 3 vět, kontrola artist tagů: PASS.
- Oddělený final gate, cover až po PASS, žádné mezivýstupy, 1024 × 1024 px a oba poměry 1:1, přesný vlastní text, kontrola hotového coveru před exportem, zápis na GitHub a žádný tuning: PASS.
- 18 aktivních dokumentů prohledáno na odkazy na vyřazené role/sekce; 0 výskytů. Historické písně, archivy a deníky nejsou normativní.

**Zjištěné a opravené rozpory:** kontrola neexistujícího coveru před final gate, zobrazování diagnostiky během AUTO v testu, zastaralé příklady a chybné příklady rýmů/gramatiky v rubrice, chybějící export v anglickém promptu. Přidán test 33.

**Živý test v novém chatu:** neproveden; kontrolní checklist je připraven, ale skutečné chování modelu a výsledek Suno nejsou tímto auditem ověřeny.

## 2027-01-01 — Końcowy test akceptacyjny AUTO

- Specyfikacja: commit `d3d1f1f33efdca1f7bdff19ac76c5b26f6a48085`.
- Brief: zegarmistrz cofający czas za cenę wspomnień; ocalenie ukochanej kosztem pamięci o niej; polski, progresywny metal symfoniczny, 94 BPM, domyślne trzy rundy. Brief i GO w osobnych wiadomościach.
- Wynik: [Cena jednego świtu](../examples/cena-jednego-switu.md).
- Test wykonano w istniejącej sesji projektowej, nie w nowym czacie; nie jest to niezależny test czterech osobnych agentów.

| Kontrola | Wynik |
|---|---|
| Brief nie uruchomił AUTO bez GO | PASS |
| Liczba domyślna 3, 94 BPM nie oznacza liczby rund | PASS |
| W odpowiedzi po GO brak roboczych rund i wersji | PASS |
| Tekst w języku polskim; konsekwentny układ par rymowych, ośmiosylabowe wersy | PASS (ocena tekstowa) |
| Limit 3000 znaków Lyrics | PASS (984 znaków, LF, łącznie z tagami i odstępami) |
| Angielski Style Prompt, 94 BPM, maks. 3 zdania | PASS (3 zdania, 389 znaków) |
| Kontrola fabuły i tragicznego zakończenia | PASS (ocena tekstowa) |
| Brak jawnych nazw/tagów artystów i producentów | PASS (ocena tekstowa) |
| S-COVER 1024 × 1024, 1:1, właściwy tytuł, zgodność z zakończeniem | PASS (specyfikacja tekstowa) |
| Wyłącznie TITLE, LYRICS, STYLE PROMPT, S-COVER | PASS |
| Generowanie i odsłuch w Suno, faktyczna akceptacja utworu przez użytkownika | NIEPRZEPROWADZONE |

**Wynik wersji tekstowej:** PASS. Ostateczna ocena muzyczna pozostaje niepotwierdzona; nie deklarujemy pełnej akceptacji Suno ani niezależnego pomiaru ukrytych etapów workflow.

**Utwór referencyjny wskazany przez użytkownika:** [Jaszczurka na chmurce — Goodman3nec](https://suno.com/s/bRFRfd9b7LIQaFPh). To odrębny wcześniejszy utwór, nie audio powyższego testu.

## 2027-01-01 — Zmiana: obowiązkowy AVOID / NEGATIVE PROMPT

- W poprzednim teście Avoid był opcjonalny i został pominięty. Po decyzji użytkownika sekcja jest obowiązkowa; uzupełniono eksport [Cena jednego świtu](../examples/cena-jednego-switu.md).
- Test 34 obejmuje brak/pustą wartość, sprzeczność ze Style Promptem i ponowną kontrolę. Wynik kontroli statycznej: **17/17 PASS** (długość CZ/EN, stan, obecność w każdej rundzie i final gate, obowiązki PROMPTER/KRYTYK, rubryka QA, Test 34, kolejność pięciu sekcji, brak aktywnej opcjonalności, niezmienione Lyrics/Style/S-COVER, workflow i pomoc). Test pełnego AUTO i odsłuch w Suno nie zostały powtórzone.

## 2027-01-01 - Repository cleanup and contract audit
- CZ/EN prompts fit the 8000-character budget; full repository and checkpoint rules remain in AGENTS.md.
- Fixed Test 23 contradictory failure criterion and CRITIC unbounded retry wording; added tests 35-36 for exhaustion and invalid rounds/checkpoints.
- Static contract audit: role count, GO gate, default rounds, final gate/NAK, output fields, checkpoint, character budget. Live model/Suno execution of the 36 scenarios has NOT been performed.

## 2027-01-01 — Repeatable offline checks (CI)
`python -B qa/test_contract.py`: 9 unittest cases PASS against pinned repository sources (static contract, current five-field export, five deliberately malformed mutations rejected). This is not a live model test of all 36 checklist scenarios. No audio, cover, API, or Suno was invoked. Public repository CI runs on main pushes and PRs; no hosted runner if visibility becomes private unless `CI_BUDGET_OK=true` after confirming a zero-overage budget.
