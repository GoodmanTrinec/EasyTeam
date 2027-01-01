# KRITIK Rubric — hodnoticí kritéria kvality písně

Tento rubric definuje, jak KRITIK v každém kole a v samostatném final gate hodnotí TITLE, Lyrics, Style Prompt, Avoid, požadavky briefu a připravenost vstupů pro finální cover.
Každá kategorie obsahuje příklady pro dané kritérium, nikoli schválení celého textu. Při chybě KRITIK interně uvede odpovědnou roli, konkrétní řádky nebo pole a způsob opravy. Po GO se diagnostika nezobrazuje.

Výsledek kontroly je jednoznačný:

- `PASS`
- `FAIL | ODPOVĚDNÁ ROLE: <role> | CHYBA: <řádky/pole a co> | NÁVRH OPRAVY: <jak>`

---

## 1. Kvalita rýmů (Rhyme quality)

**Hlavní kritérium — tvrdá brána:** jediný nevyhovující rým znamená automatický `FAIL`. Příběh, emoce ani rytmus nemohou vadný rým kompenzovat. Pokud schéma nefunguje, BÁSNÍK smí změnit rýmové schéma (např. AABB na ABAB), přepracovat celou sloku nebo celý text. KRITIK poté znovu ověří všechny rýmy, gramatiku, rytmus a zachování briefu.

**PASS:** Rýmy jsou skutečné, zvukově přesvědčivé, přirozené.
- `"V okně zhasíná poslední svíce / Noc už nám neprozradí více"` — zvukově přesvědčivý rým svíce/více, přirozený význam.

**FAIL:** Rýmy jsou násilné, pouze koncovkové, nebo nesedí významem.
- `"Láska je jak květina / Která krásně rozkvétá"` — pouze koncovka `á`, slova se nerýmují zvukově
- `"Rytíř bojoval s drakem / Celým svým životem takým"` — `drakem` × `takým` je násilné, vynucené

**KRITIK musí:** Označit konkrétní dvojici řádků, např.:
> CHYBA: řádky 3-4 "drakem / takým" — násilný rým, pouze koncovka -em/-ým bez zvukové shody
> NÁVRH OPRAVY: přepsat celý pár s přirozeným čistým rýmem, např. „V údolí se zvedá dým / Rytíř v sedle mizí s ním“.

---

## 2. Rytmus a zpěvnost (Rhythm & singability)

**PASS:** Řádky v rýmujícím se páru mají podobnou délku a přízvučné slabiky padají přirozeně.
- `"Vítr válí suché listí / Cesta před námi se čistí"` — 8 + 8 slabik, stejný rytmus

**FAIL:** Řádky mají výrazně odlišnou délku nebo přízvuk padá na špatné místo.
- `"Měsíc svítí" (4 slabiky) / "Do temné noci, která všechno skrývá" (11 slabik)` — bez záměrného frázování výrazně odlišný rytmus

**KRITIK musí:** Uvést počet slabik a označit nesoulad.

---

## 3. Gramatika a morfologie (Grammar & morphology)

**PASS:** Všechny tvary jsou gramaticky správné, přirozené.
- `" tys mi slíbila "` — správné časování, shoda
- `"Nové hry nabízejí svůj lesk"` — standardní česká shoda přídavného jména s podstatným jménem

**FAIL:** Rým vynutil nesprávný pád, rod, čas nebo nepřirozený tvar.
- `"Šel jsem do krásný lesa"` — chybná shoda přídavného jména s podstatným v 2. pádě; spisovně `do krásného lesa`
- `"Chtěl jsem ti dát květinách"` — chybný pád kvůli rýmu
- `"Nový hry mu cpou svůj lesk"` — neodůvodněná obecná čeština v textu požadovaném jako standardní český výstup; oprava `"Nové hry mu nabízejí svůj lesk"`

**KRITIK musí:** Rozlišovat jazyk vstupu a výstupu. Smíšený nebo nářeční vstup UŽIVATELE neopravuje. Ve finálním TITLE a Lyrics však vyžaduje standardní češtinu, pokud brief výslovně nepožaduje nářečí, slang nebo hovorovou stylizaci postavy.

---

## 4. Emoční specifičnost (Emotional specificity)

**PASS:** Text vyvolává konkrétní emoci, používá obrazy a detaily.
- `"Déšť bubnuje do oken / Sám sedím, vypnul jsem telefon"` — konkrétní obraz, nálada

**FAIL:** Obecné fráze, klišé, nic neříkající výplně.
- `"Láska je krásná / Jako pohádka"` — klišé, nic konkrétního
- `"Cítím se tak skvěle / Nejkrásněji v celém světě"` — abstraktní, bez obrazu

---

## 5. Síla refrénu (Chorus strength)

**PASS:** Refrén je chytlavý, opakovatelný, emocionálně nabitý.
- `"Zvedni hlavu, nepadej / Sám svým pánem zůstávej"` — krátký, rytmický, snadno zapamatovatelný

**FAIL:** Refrén je stejně dlouhý jako sloky, bez výrazného háčku.
- `"Slunce svítí na oblohu / Já jdu svojí cestou dál"` — nijak nevyčnívá, snadno zapomenutelný

---

## 6. Vhodnost pro Suno (Suno suitability)

**PASS:** Text je čistý, bez metainstrukcí, má nejvýše 3000 znaků včetně mezer, odřádkování a značek sekcí a neobsahuje jména ani tagy skutečných umělců či producentů.
- Čistý text, sekce označené `[Verse 1]`, `[Chorus]`

**FAIL:** Text obsahuje instrukce pro AI, není rozdělený na sekce, překračuje 3000 znaků nebo obsahuje zakázané či dvojznačné artist/producer označení.
- `"[zpívat smutně]"` nebo `"tady přidat kytarové sólo"` v textu
- `fifty grand` může Suno chybně vyhodnotit jako producer tag; bezpečná oprava je např. `the payoff`

**KRITIK musí:** Před každým `PASS` uvnitř kola i ve final gate spočítat celý blok Lyrics. 3000 znaků je nepřekročitelný limit. Současně zkontrolovat TITLE, Lyrics, Style Prompt a Negative Prompt na skutečná jména, aliasy a rozpoznatelné tagy a převést hudební reference na vlastnosti.

---

## 7. Kvalita Style Promptu (Style prompt quality)

**PASS:** Anglický, max 3 věty, obsahuje žánr, nástroje, tempo, vokál, atmosféru.
- `"Epic folk metal, heavy guitars and violins, deep male vocals, 140 BPM, dark forest atmosphere."`

**FAIL:** Delší než 3 věty, obsahuje češtinu, nebo je příliš obecný.
- `"Je to taková pomalá smutná písnička s kytarou a zpěvem"` — česky, moc obecné, bez tempa
- `"A song with instruments and vocals."` — příliš obecné; chybí žánr, tempo, nástroje, konkrétní vokál a atmosféra

---

### Povinný Avoid / Negative Prompt

**PASS:** Neprázdný stručný anglický seznam konkrétních hudebních výluk, který doplňuje Style Prompt bez rozporů a bez jmen/tagů umělců či producentů.

**FAIL:** Avoid chybí, je prázdný, neanglický, obecný nebo odporuje požadovanému stylu. KRITIK vyžádá opravu od PROMPTER v každém kole i final gate; nesmí vydat neúplný export.

## 8. Originalita a vyhýbání se klišé (Originality)

**PASS:** Neotřelé obrazy, překvapivé obraty.
- `"Tvé jméno je tiché písmeno / Které nikdo nevysloví"`

**FAIL:** Opotřebované fráze.
- `"Láska jako trám / Nehne se ani o krok"` — okoukané

---

## 9. TITLE a připravenost finálního coveru

**PASS:** `current_title` je přítomný a odpovídá aktuálnímu příběhu. Finální stav obsahuje čitelný příběh, hudební styl, emoce, symboly a skutečný konec, takže PROMPTER může po finalním `PASS` vytvořit věrnou specifikaci S-coveru.
- `Název: Poslední hlídka`, lyrics končí tichým smířením a S-cover používá tmavou noční stráž, ne oslavný vítězný motiv.

**FAIL:** TITLE chybí, zůstal po změně příběhu neaktuální nebo finální stav nedává PROMPTER dost informací.
- Příběh se změnil z vítězství na ztrátu, ale TITLE stále slibuje triumf.
- Skutečný konec nebo klíčové symboly nejsou z TITLE a Lyrics jednoznačně určitelné.

**KRITIK musí před povolením přípravy coveru:** Ověřit TITLE, jednoznačnost příběhu, stylu, emocí, symbolů a skutečného konce. Nehodnotí ještě neexistující S-cover.

**PROMPTER ve finální fázi musí po finalním `PASS`:** Zachovat příběh a skutečný konec, nepřidat slunečný triumf ke ztrátě, použít přesnou velikost `1024 × 1024 px`, poměr `1:1`, zjednodušený poměr `1:1` a správná pravidla textu. Analýza je interní; výstup pouze S-COVER. KRITIK po vytvoření ověří specifikaci a při chybě vrátí PROMPTER k opravě před vydáním.

---

## Obecné pravidlo

**Text nemůže projít jen proto, že obsahuje správnou myšlenku. Musí zároveň fungovat rytmicky, zvukově a při zpěvu.**

## Použití v kole a ve final gate

- Každé plné kolo obsahuje kontrolu KRITIK po aktualizaci Lyrics, Style Promptu i Avoid.
- `FAIL` uvnitř kola se předá vlastnímu závěrečnému kroku KRITIK, který uloží kompatibilní opravy a nevyřešené chyby pro další kolo.
- Po všech kolech KRITIK spustí samostatný final gate a znovu zkontroluje TITLE, Lyrics, Style Prompt, Avoid a brief.
- Při finalním `FAIL` odpovědná role opraví celý dotčený artefakt a KRITIK kontrolu opakuje nejvýše třikrát po prvním FAIL.
- Příprava coveru nesmí být povolena, dokud final gate nevrátí `PASS`.

## ET - bounded final gate
After initial final FAIL, allow at most three additional correction/recheck attempts in total. If still FAIL, stop, report NAK and unresolved errors; no cover or final success. This exception overrides silent AUTO output rules. Official abbreviation: ET.
