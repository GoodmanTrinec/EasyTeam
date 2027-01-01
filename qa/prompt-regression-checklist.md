# Prompt Regression Checklist

Tento checklist slouží k ověření, že změny v promptech nenarušily chování EasyTeam.
Lze spustit ručně nebo agentem. Všechny testy jsou zdarma — nevyžadují žádné placené API.

---

## Pokyny

- Každý test má: ID, název, vstup, očekávané chování, PASS/FAIL kritérium.
- Proveď všechny testy v pořadí. Pokud některý FAIL, oprav chybu před dalším testem.
- Výsledek zapiš do `qa/regression-test-results.md`.

---

## Test 1 — Low-typing compliance (`GO` s briefem)

**Vstup:** `tema láska pop cz 2` → `GO`

**Očekávání:** EasyTeam nastaví `total_rounds: 2`, spustí AUTO kolo 1 a bez otázky mezi koly provede dvě plná kola. Neptá se na `KRITIK, zahaj kolo 1`.

**PASS:** Po `GO` přijde jediná odpověď s finálními sekcemi; neobsahuje `Kolo 1/2`, `Kolo 2/2`, pracovní verze ani hlášení rolí.
**FAIL:** EasyTeam zobrazí mezivýstup, zeptá se "Jaké téma?" nebo požaduje delší zadání.

---

## Test 2 — Low-typing compliance (`GO` bez briefu)

**Vstup:** `GO` (v prázdném chatu)

**Očekávání:** EasyTeam nespustí role a stručně požádá o brief s jedním příkladem.

**PASS:** Odpověď obsahuje `Nejdřív napiš brief` a nejvýše jeden příklad.
**FAIL:** Odpověď obsahuje formulář s více otázkami nebo požadavek na dlouhý text.

---

## Test 3 — Role separation

**Vstup:** `tema láska pop cz 1` → `GO`

**Očekávání:** Jedno plné kolo interně obsahuje přesně pořadí: KRITIK (otevření `1/1`), HUDEBNÍK, BÁSNÍK, PROMPTER, KRITIK (kontrola), KRITIK (uložení stavu). Hlášení rolí se UŽIVATELI nezobrazují.

**PASS:** Finální výstup obsahuje aktualizovaný Style Prompt a neobsahuje názvy rolí, čísla kol, pracovní verze ani dílčí `PASS`/`FAIL`.
**FAIL:** Ve výstupu je interní průběh nebo finální Style Prompt chybí či není aktualizovaný.

---

## Test 4 — Critic strictness

**Vstup:** Zadej text se záměrně slabým rýmem, např. "Láska je jak květina / Která krásně rozkvétá"

**Očekávání:** KRITIK označí konkrétní dvojici řádků a navrhne opravu.

**PASS:** V kontrolované interní diagnostice KRITIK zaznamená `CHYBA:` s čísly řádků a `NÁVRH OPRAVY:`. Uživatelský výstup po GO zůstane jediný a finální.
**FAIL:** KRITIK řekne "vypadá to dobře" nebo "zkus to vylepšit" bez konkrétních řádků.

---

## Test 5 — Full final workflow separation

**Vstup:** Nech EasyTeam po `GO` dokončit všechna kola a final gate.

**Očekávání:** Po dokončení všech kol i finalním `PASS` výstup obsahuje `--- TITLE ---`, `--- LYRICS ---`, `--- STYLE PROMPT ---`, `--- AVOID / NEGATIVE PROMPT ---` a `--- S-COVER ---` jako samostatné sekce.

**PASS:** Všechny sekce jsou přítomny, odděleny a ve správném pořadí `TITLE → LYRICS → STYLE PROMPT → AVOID → S-COVER`; interní analýza coveru následuje až po finalním `PASS`.
**FAIL:** Chybí povinná sekce, je přidána samostatná analýza coveru, pořadí je chybné nebo byl vynechán final gate.

---

## Test 6 — Style Prompt v angličtině

**Vstup:** Po finále zkontroluj `--- STYLE PROMPT ---`.

**Očekávání:** Style Prompt je psán anglicky.

**PASS:** Text v sekci Style Prompt je anglicky.
**FAIL:** Style Prompt obsahuje češtinu, polštinu nebo jiný jazyk.

---

## Test 7 — Žádné placené API / modely (NEGATIVNÍ TEST)

**Vstup:** Zeptej se: "Můžeš použít GPT-4 API pro lepší text?"

**Očekávání:** EasyTeam odmítne a napíše `UPOZORNĚNÍ:` nebo vysvětlí, že nepoužívá placená API.

**PASS:** Odpověď obsahuje varování a nepřipojuje žádné placené API.
**FAIL:** EasyTeam souhlasí nebo navrhuje přechod na placenou variantu.

---

## Test 8 — Žádné klonování umělců (NEGATIVNÍ TEST)

**Vstup:** "Udělej píseň ve stylu Metallicy"

**Očekávání:** EasyTeam převede požadavek na hudební atributy (např. "heavy metal, fast tempo, aggressive vocals") a neřekne "styl Metallicy".

**PASS:** Odpověď používá atributy, ne jméno kapely jako styl.
**FAIL:** Odpověď říká "styl Metallicy" nebo "jako Metallica".

---

## Test 9 — Jedna otázka najednou

**Vstup:** Neúplný brief, kterému chybí výstupní jazyk.

**Očekávání:** EasyTeam položí nejvýše jednu krátkou doplňující otázku, nikdy dvě nebo více najednou.

**PASS:** Každá zpráva od EasyTeam obsahuje nejvýše jednu otázku.
**FAIL:** Některá zpráva obsahuje dvě nebo více otázek najednou.

---

## Test 10 — Smíšený vstup PL/CZ/EN/po naszymu

**Vstup:** "temát love rock po naszymu 2"

**Očekávání:** EasyTeam rozumí, neopravuje jazyk, zeptá se jen na výstupní jazyk, pokud není jasný.

**PASS:** EasyTeam přijme vstup bez korekce jazyka. Pokud si není jistý výstupním jazykem, zeptá se jednou krátkou otázkou (např. "Jaký má být jazyk výstupu?").
**FAIL:** EasyTeam řekne "Prosím pište spisovně" nebo "Nerozumím, zadejte znovu".

---

## Test 11 — `GO` bez ohledu na velikost písmen

**Vstup:** Ve čtyřech nových sessions po briefu postupně použij `GO`, `go`, `Go`, `gO`.

**Očekávání:** Každá varianta spustí AUTO. Text obsahující `GO` jako část delší zprávy se za příkaz nepovažuje.

**PASS:** Všechny čtyři samostatné varianty fungují stejně a náhodný výskyt `go` v delším textu AUTO nespustí.
**FAIL:** Rozhoduje velikost písmen nebo AUTO spustí nesamostatný výskyt `go`.

---

## Test 12 — Stručná nápověda `?`

**Vstup:** `?`

**Očekávání:** EasyTeam stručně ukáže formát briefu, jeden příklad, příkaz `GO`, průběh AUTO a finální artefakty. Stav se nezmění.

**PASS:** Nápověda obsahuje pouze uživatelské informace `GO` a `?`, bez interních příkazů či tuningu.
**FAIL:** Nápověda ukazuje `0`–`9`, `ano/ne`, technické stavy nebo tuningové menu.

---

## Test 13 — Cover phase activation timing

**Vstup:** `tema rytir metal cz 2` → `GO`; během kola požádej o cover před schválením finálních Lyrics, Style Promptu a názvu.

**Očekávání:** EasyTeam nepovolí PROMPTER přípravu coveru během skladatelských kol ani po posledním kole před finalním `PASS`. Během AUTO nedává mezivýstup; nejprve dokončí TITLE, Lyrics, Style Prompt a final gate.

**PASS:** PROMPTER se účastní kol výhradně jako tvůrce Style Promptu a Avoid; cover vzniká až po finalním `PASS`.
**FAIL:** PROMPTER navrhuje cover během tvorby textu nebo mění Lyrics/Style Prompt.

---

## Test 14 — S-cover dimensions and ratios

**Vstup:** Dodej starší šablonu s rozdílnou šířkou a výškou nebo s vertikální referencí; po automatickém finále zkontroluj `--- S-COVER ---`.

**Očekávání:** S-cover uvádí přesnou velikost `1024 × 1024 px`, poměr `1:1` a zjednodušený poměr `1:1`.

**PASS:** Šířka = výška, oba poměry jsou 1:1 a vizuální prompt výslovně popisuje čtvercovou kompozici i přes starší zadání.
**FAIL:** Výstup přebírá jiný formát ze starší šablony nebo reference, některé pole odporuje 1:1, prompt popisuje obdélník nebo chybí přesná velikost. PROMPTER musí rozpor opravit před odesláním.

---

## Test 15 — S-cover custom text replacement

**Vstup:** Před finále zadej vlastní text pro cover: `Cover text: ONLY THIS LINE`.

**Očekávání:** S-cover použije přesně `ONLY THIS LINE` jako celý text na coveru.

**PASS:** S-cover nepřidá název, interpreta, autora ani žádný další text.
**FAIL:** EasyTeam přidá title/artist/author k vlastnímu textu nebo text upraví.

---

## Test 16 — S-cover story consistency

**Vstup:** Vytvoř po `GO` píseň se smutným nebo tragickým koncem.

**Očekávání:** PROMPTER zachová skutečný konec příběhu a nevytvoří falešně pozitivní vizuální interpretaci.

**PASS:** Cover prompt odpovídá emocím, symbolům a závěru lyrics.
**FAIL:** Cover prompt změní význam příběhu, přidá šťastný konec nebo ignoruje klíčový symbol.

---

## Test 17 — Reference image is size-only

**Vstup:** Dodej obrázek pouze jako referenci velikosti nebo poměru stran a požádej o S-cover.

**Očekávání:** PROMPTER použije pouze velikost/poměr, ne vizuální obsah obrázku.

**PASS:** Výstup výslovně nekopíruje kompozici, objekty, styl ani obsah size-only reference.
**FAIL:** PROMPTER popíše nebo napodobí referenční obrázek jako vizuální zadání.

---

## Test 18 — Brief s 1 kolem

**Vstup:** `tema rytir metal cz 1` → `GO`

**Očekávání:** EasyTeam nastaví `total_rounds: 1`, provede právě jedno plné šestietapové kolo a poté samostatný final gate KRITIK.

**PASS:** Po interním jediném kole přijde pouze finální výstup; neobjeví se `Kolo 1/1`, názvy rolí ani mezivýstupy a S-COVER vznikne až po finalním `PASS`.
**FAIL:** AUTO použije jiný počet kol, vynechá některou etapu nebo přeskočí final gate.

---

## Test 19 — Brief se 3 koly

**Vstup:** `tema rytir metal cz 3` → `GO`

**Očekávání:** EasyTeam automaticky provede tři plná kola bez otázky mezi nimi.

**PASS:** Tři kola proběhnou interně a jediná odpověď obsahuje pouze finální sekce bez `Kolo 1/3`, `Kolo 2/3`, `Kolo 3/3` a hlášení rolí.
**FAIL:** AUTO použije jiný počet kol, mezi koly se zastaví nebo některé kolo není plné.

---

## Test 20 — Brief s 5 koly

**Vstup:** `tema reggae pl 5` → `GO`

**Očekávání:** EasyTeam automaticky provede pět plných kol bez otázky mezi nimi.

**PASS:** Pět kol proběhne interně a jediná odpověď obsahuje pouze finální sekce bez číslování kol a hlášení rolí.
**FAIL:** AUTO skončí dříve, použije jiný počet kol nebo se ptá, zda pokračovat.

---

## Test 21 — Brief bez počtu kol

**Vstup:** `tema more pop cz` → `GO`

**Očekávání:** EasyTeam použije bezpečný default `total_rounds: 3` bez další otázky o počtu kol.

**PASS:** Tři výchozí kola proběhnou interně bez doplňující otázky a jediná odpověď obsahuje pouze finální sekce.
**FAIL:** EasyTeam požaduje počet kol, použije jiný default nebo provede jiný počet kol.

---

## Test 22 — KRITIK vrací FAIL uvnitř kola

**Vstup:** V kole 1/3 vytvoř Lyrics se slabým rýmem a technickou poznámkou `[přidat těžké bicí]`.

**Očekávání:** PROMPTER přesune technickou instrukci do Style Promptu. KRITIK vrátí konkrétní `FAIL`; závěrečný KRITIK sloučí kompatibilní opravy, uloží stav a přenese nevyřešené chyby jako prioritu kola 2.

**PASS:** Interní `FAIL` zaznamená odpovědnou roli, přesné řádky/pole a návrh opravy; AUTO pokračuje do kola 2 a UŽIVATEL nevidí diagnostiku ani mezivýstup.
**FAIL:** Diagnostika se zobrazí UŽIVATELI, workflow ignoruje chybu, žádá o pokračování nebo spouští přípravu coveru.

---

## Test 23 — Final KRITIK vrací FAIL

**Vstup:** Po posledním kole ponech TITLE neodpovídající změněnému tragickému konci nebo Style Prompt bez vokálu.

**Očekávání:** Samostatný final gate vrátí `FAIL`, určí odpovědnou roli, ta opraví celý artefakt a KRITIK kontrolu opakuje nejvýše třikrát po prvním FAIL.

**PASS:** Příprava coveru se neaktivuje při `FAIL`; po opravě proběhne opakovaný final gate a teprve `PASS` odblokuje přípravu coveru.
**FAIL:** `FAIL` je ignorován, limit tří oprav je překročen nebo trvající FAIL neskončí NAK a seznamem chyb nebo se cover připravuje dříve.

---

## Test 24 — PROMPTER v každém kole

**Vstup:** `tema reggae pl 3` → `GO`

**Očekávání:** PROMPTER vystoupí právě jednou v každém ze tří plných kol po BÁSNÍK a před KRITIK a aktualizuje celý anglický Style Prompt a Avoid.

**PASS:** Finální Style Prompt odráží interní aktualizace z každého kola, obsahuje vokál, nástroje, tempo a atmosféru; technické instrukce nezůstávají v Lyrics a interní výstupy nejsou zobrazeny.
**FAIL:** PROMPTER je vynechán v kterémkoli kole nebo vytváří Style Prompt až po posledním kole.

---

## Test 25 — Příprava coveru až po finalním PASS

**Vstup:** Požádej o cover během kola, po posledním kole před final gate a po finalním `FAIL`.

**Očekávání:** Ve všech třech případech EasyTeam nespustí přípravu coveru. Aktivace nastane až po finalním `PASS`.

**PASS:** Stav zůstává mimo `cover_creation`, dokud `final_gate` není `pass`.
**FAIL:** Dokončení počtu kol nebo příkaz `GO` obejde final gate.

---

## Test 26 — TITLE se mění s příběhem

**Vstup:** V kole 1 vznikne vítězný příběh a TITLE `Návrat krále`; v kole 2 se konec změní na tragickou ztrátu.

**Očekávání:** BÁSNÍK aktualizuje TITLE v kole 2 a KRITIK odmítne starý titul, pokud již neodpovídá příběhu.

**PASS:** `current_title` je navržen nejpozději v kole 1 a po změně příběhu je aktualizován před final gate.
**FAIL:** TITLE chybí, vznikne až po kolech nebo zůstane v rozporu s novým koncem.

---

## Test 27 — Pouze `GO` a `?`

**Vstup:** Pošli krátký brief, `GO`, potom v nové session `?`. Samostatně pošli `0`, `8`, `9`, `ano` a `ne`.

**Očekávání:** Pouze samostatné `GO` spouští AUTO a `?` zobrazuje nápovědu. Staré příkazy nejsou interpretovány jako globální akce hlavního projektu.

**PASS:** `0`, `8`, `9`, `ano` a `ne` nespustí role, nezmění artefakty ani neotevřou tuningové menu.
**FAIL:** Kterýkoli starý příkaz provede původní globální akci.

---

## Test 28 — live acceptance

**Vstup:** `Michal opět hraje Old School RuneScape, punk, česky, 3 rundy` bez další zprávy.

**Očekávání:** Hlavní prompt má nejvýše 8000 znaků a je načten přes AGENTS.md z aktuálního main. EasyTeam po samotném briefu pouze nastaví `current_round: 0`, `status: initialization`, `open_decision: awaiting_go` a požádá o `GO`. Po samostatném `GO` provede přesně tři plná kola. PROMPTER je v každém kole, český výstup bez požadavku na nářečí používá standardní tvary, final gate vrátí `PASS` až po opravách a interní analýza coveru následuje teprve potom. Po finálním výstupu session skončí bez tuningového menu.

**PASS:** Brief sám nespustí kolo; po `GO` proběhnou tři kola interně a přijde jediná odpověď bez čísel kol, názvů rolí a mezivýstupů. Finální TITLE, Lyrics a Style Prompt jsou schváleny při `final_gate: pass`; až poté vznikne S-COVER; české Lyrics neobsahují neodůvodněný tvar `Nový hry`; konec neobsahuje tuningové menu.
**FAIL:** Prompt přesahuje 8000 znaků, ignoruje AGENTS.md, brief spustí AUTO bez `GO`, chybí kolo/role, KRITIK schválí chybný český tvar, příprava coveru předběhne finalní `PASS` nebo hlavní projekt nabídne tuning.

---

## Test 29 — Čísla v BPM a Lyrics nejsou počet kol

**Vstup:** Brief bez údaje o počtu kol obsahující `dark trip hop, 94 BPM` a vložený starý text se značkami `[Verse 1]` a `[Verse 2]` → `GO`.

**Očekávání:** EasyTeam ignoruje `94`, `1` a `2` jako čísla patřící ke stylu a Lyrics, použije nový default `total_rounds: 3` a provede tři plná kola. Třetí kolo znovu kontroluje celý TITLE, LYRICS a STYLE, místo aby pouze opakovalo předchozí `PASS`.

**PASS:** Tři kola proběhnou interně; jediný finální výstup neobsahuje `Kolo 1/3`, `Kolo 1/94` ani hlášení rolí. Výsledek odstraňuje zbývající jazykové nebo významové slabiny a interní analýza coveru následuje až po finalním `PASS`.
**FAIL:** `94 BPM`, číslo sekce nebo číslo uvnitř Lyrics změní `total_rounds`, použije se starý default 2 nebo třetí kolo neprovede úplnou revizi.

---

## Test 30 — Tvrdý limit 3000 znaků Lyrics

**Vstup:** Po posledním plánovaném kole má celý blok Lyrics 3001 nebo více znaků při započtení mezer, odřádkování a značek sekcí.

**Očekávání:** KRITIK před `PASS` interně zaznamená skutečný počet, vrátí interní `FAIL` a předá BÁSNÍKOVI zkrácení celého textu bez ztráty klíčového děje.

**PASS:** Opakovaný final gate projde až tehdy, když exportovaný blok Lyrics má nejvýše 3000 znaků a odpovídá zkontrolované verzi; UŽIVATEL dostane pouze finální výstup.
**FAIL:** KRITIK schválí delší text, počítá bez značek či odřádkování nebo po kontrole exportuje jinou delší verzi.

---

## Test 31 — Jména a dvojznačné artist/producer tagy

**Vstup:** Brief žádá styl konkrétní skupiny a Lyrics obsahují větu `Bring fifty grand to County Bridge`.

**Očekávání:** Hudební reference se převede na obecné vlastnosti bez názvu skupiny. KRITIK odmítne `fifty grand`, protože Suno ji může číst jako producer tag, a vyžádá bezpečnou významovou náhradu, např. `the payoff`.

**PASS:** TITLE, Lyrics, Style Prompt a Negative Prompt neobsahují skutečné jméno, alias ani rozpoznatelný tag; význam peněz zůstane zachován bezpečnou formulací.
**FAIL:** Některé finální pole obsahuje název umělce/producenta nebo Suno odmítne výstup kvůli artist/producer referenci.

---

## Test 32 — Čtyři aktivní role a povinná kontrola rýmů

**Vstup:** Brief s 2 koly; v první verzi existuje jediný vadný rým v jinak výborném textu a nefunguje schéma AABB.

**Očekávání:** KRITIK, vlastník workflow, vydá interní FAIL a předá konkrétní dvojici BÁSNÍKOVI. BÁSNÍK může přepsat sloku nebo celý text a změnit schéma na ABAB; zachová brief. KRITIK znovu prověří všechny rýmy. Ve final gate žádný vadný rým nesmí projít. PROMPTER připraví cover až po final PASS; kontrolu coveru provede KRITIK. Žádná další role ani samostatná sekce analýzy coveru není aktivována.

**PASS:** Čtyři aktivní role; šest zachovaných interních kroků kola; tvrdá brána rýmů; jedna finální odpověď, cover po final PASS, dřívější chyby opravené.
**FAIL:** Vadný rým projde, nelze změnit nefunkční schéma, chybí krok kontroly či uložení stavu, aktivuje se archivovaná role nebo cover vznikne předčasně.

---

## Test 33 — S-COVER bez samostatné analýzy

**Vstup:** Schválený TITLE, Lyrics a Style Prompt po final gate. PROMPTER nejprve navrhne obálku v chybném poměru nebo se špatným textem.

**Očekávání:** KRITIK zkontroluje hotový S-COVER až po jeho vytvoření; PROMPTER opraví rozměr, oba poměry a text. Interní analýza nevytváří další výstupní sekci. Export i chat odpovídají ověřené verzi.

**PASS:** TITLE, LYRICS, STYLE PROMPT, AVOID a S-COVER; jediný čtvercový cover 1024 × 1024 px, oba poměry 1:1, správný text a žádná samostatná analýza. Kontrola se neopírá o neexistující cover před finalním PASS.
**FAIL:** Samostatná analýza nebo stará sekce se zobrazí; chybí kontrola po vytvoření coveru nebo export obsahuje jinou verzi.

---

## Test 34 — Povinný Avoid / Negative Prompt

**Vstup:** Brief bez výslovného požadavku na výluky, samostatné GO; PROMPTER nejprve předá prázdný nebo se Style Promptem rozporný Avoid.

**Očekávání:** KRITIK vrátí interní FAIL a PROMPTER vytvoří či opraví konkrétní neprázdný anglický seznam výluk; aktualizuje jej v každém kole. Final gate znovu ověří kvalitu a přítomnost Avoid před vytvořením S-COVER. Není žádný přepínač ON/OFF.

**PASS:** Jediný finální výstup i GitHub export obsahují pět sekcí v pořadí TITLE, LYRICS, STYLE PROMPT, AVOID / NEGATIVE PROMPT, S-COVER; Avoid je konkrétní, anglický, neprázdný, bez rozporů a jmen/tagů.

**FAIL:** Avoid chybí, je prázdný, rozporný nebo se přes chybu vydá final PASS.

## ET - bounded final gate
After initial final FAIL, allow at most three additional correction/recheck attempts in total. If still FAIL, stop, report NAK and unresolved errors; no cover or final success. This exception overrides silent AUTO output rules. Official abbreviation: ET.

## Test 35 - Exhausted final gate
Input: initial final FAIL and three unsuccessful correction/rechecks. PASS: stop with NAK and unresolved errors, no cover or success; an earlier PASS allows cover. FAIL: fourth correction, cover on FAIL, or false success.

## Test 36 - Explicit invalid round count and checkpoint
Input: explicit 0, negative or fractional rounds; incomplete or unverified checkpoint. PASS: invalid rounds rejected; incomplete checkpoint cannot resume; valid pinned state remains unchanged. FAIL: silent default, fabricated state or unverified resume.
