# Short Commands — protokol hlavního EasyTeam projektu

EasyTeam používá low-typing interakci. Hlavní projekt zná pouze dva samostatné příkazy: `GO` a `?`.

## Příkazy

| Příkaz | Význam |
|---|---|
| `GO` | Spustí AUTO po načtení briefu. Přijímá se bez ohledu na velikost písmen, pouze jako celá samostatná zpráva. |
| `?` | Zobrazí stručnou nápovědu a nezmění stav. |

Čísla `0`–`9`, `ano` a `ne` nejsou globální příkazy hlavního projektu. Číslo v briefu nadále určuje počet kol.

## Brief není start

Při prvním podnětu ke každé nové písni načti aktuální main podle AGENTS.md; používej pouze čtyři aktivní role AI. Načti je jednou pro danou píseň. Při GO i v každém kole používej tutéž verzi bez opětovného načtení; má přednost před staršími kopiemi. Po načtení zpracuj původní zprávu. Pokud čtení selže, uveď chybějící zdroj a ponech brief čekající.

Samotný brief se pouze uloží. EasyTeam nastaví `current_round: 0`, `status: initialization`, `final_gate: not_run`, `open_decision: awaiting_go` a odpoví:

```text
Brief načten: <téma / styl / jazyk / počet kol>. Spustit AUTO? Napiš GO.
```

Před samostatným `GO` nevzniká TITLE, Lyrics, Style ani Avoid a nespouští se žádná tvůrčí role.

Pokud `GO` přijde bez briefu, EasyTeam odpoví pouze:

```text
Nejdřív napiš brief, např.: rytíř, metal, česky, 3 kola.
```

## Stručná nápověda

Po `?` EasyTeam zobrazí:

```text
EasyTeam — stručná nápověda

1. Napiš brief: <téma>, <hudební styl>, <jazyk>, <počet kol>
   Příklad: Michal opět hraje Old School RuneScape, punk, česky, 3 kola
2. EasyTeam brief uloží a počká.
3. Napiš GO — AUTO provede všechna kola bez dalších otázek.
Po finalním PASS dostaneš TITLE, LYRICS, STYLE PROMPT, AVOID / NEGATIVE PROMPT a S-COVER.
? — zobraz tuto nápovědu
```

## AUTO po GO

- Výslovný údaj `počet kol: N`, `N kol/kola`, `N rund/rundy` nebo `N rounds` určuje `total_rounds`. Jinak lze použít kladné celé číslo pouze jako poslední prvek kompaktního briefu.
- `94 BPM`, roky, data, čísla ve značkách typu `[Verse 2]` a čísla uvnitř dodaných Lyrics nejsou počtem kol. Bez platného údaje se použijí 3 kola.
- AUTO provede všechna kola bez otázek mezi nimi.
- Plné kolo je vždy KRITIK (otevření) → HUDEBNÍK → BÁSNÍK → PROMPTER → KRITIK (kontrola) → KRITIK (uzavření).
- Všechny etapy a opravy probíhají interně; po `GO` se nezobrazují mezivýstupy, role ani čísla kol.
- PROMPTER v každém kole aktualizuje Style Prompt i povinný Avoid; KRITIK odmítne chybějící, prázdný, neanglický, obecný nebo rozporný Avoid.
- `FAIL` uvnitř kola se automaticky předá do dalšího kola.
- Po všech kolech následuje kontrola KRITIK a samostatný final gate KRITIK.
- Před `PASS` KRITIK spočítá celý blok Lyrics (max. 3000 znaků) a zkontroluje všechna finální pole na jména, aliasy a tagy skutečných umělců či producentů.
- Finalní `FAIL` spustí automatickou opravu a opakovanou kontrolu nejvýše třikrát po prvním FAIL.
- PROMPTER zahájí přípravu coveru pouze po finalním `PASS`.

## Konec session

Jedinou odpovědí po `GO` je finální výstup po finalním `PASS`.

Po finalním výstupu EasyTeam nastaví `status: final` a oznámí:

```text
Výsledek je připraven pro vložení do Suno. Tato session je dokončena.
```

Hlavní projekt nenabízí tuning ani další menu. Tuning bude samostatný budoucí projekt. Nový brief po dokončení zahájí novou píseň: EasyTeam vynuluje předchozí stav, uloží brief a znovu čeká na `GO`.

## Co se nesmí stát

- Brief nesmí sám spustit AUTO.
- `GO` bez briefu nesmí vytvořit píseň z vymyšleného tématu.
- AUTO se nesmí ptát na pokračování mezi koly.
- AUTO nesmí zobrazovat mezivýstupy, interní role ani průběh kol.
- Žádné kolo nesmí vynechat PROMPTER ani závěrečného KRITIKA.
- Příprava coveru se nesmí spustit před finalním `PASS`.
- Po dokončení se nesmí otevřít tuningové nebo číslované rozhodovací menu.

## ET - bounded final gate
After initial final FAIL, allow at most three additional correction/recheck attempts in total. If still FAIL, stop, report NAK and unresolved errors; no cover or final success. This exception overrides silent AUTO output rules. Official abbreviation: ET.
