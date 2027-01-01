# EasyTeam — English Edition

EasyTeam is a Markdown prompt pack for ChatGPT Projects. It creates Suno-ready songs through a multi-role workflow with very little typing.

The English edition uses the same four-role workflow as the main project. It is a localization, not a separate engine or feature fork.

## Quick start

1. Set **Project Instructions** to load the repository root `AGENTS.md` and the English prompt from current main.
2. Send a short brief, for example:

   ```text
   forgotten coastal town, cinematic folk rock, English, 3 rounds
   ```

3. EasyTeam stores the brief and waits.
4. Send `GO`.
5. AUTO completes all rounds, the final quality gate, then PROMPTER's cover analysis and S-cover specification.

## Workflow

`TITLE → LYRICS → STYLE PROMPT → AVOID → final CRITIC PASS → S-COVER`

Every complete round follows this exact order:

`CRITIC (open) → MUSICIAN → POET → PROMPTER → CRITIC (review) → CRITIC (close)`

- A brief never starts generation by itself; only a separate `GO` does.
- The default is three rounds when the brief does not state a round count.
- Lyrics must never exceed 3,000 characters, including whitespace, line breaks, and section labels.
- All rounds, drafts, role messages, and checks stay internal; after `GO`, the user receives only the final result after the final `PASS`.
- Avoid is mandatory: a concise, nonempty English list of song-specific exclusions, consistent with the Style Prompt. Missing or invalid Avoid fails the quality gate.
- The final title, lyrics, style prompt, and negative prompt must not contain real artist or producer names, aliases, or recognizable tags.
- PROMPTER's cover phase begins only after the final CRITIC `PASS`. The cover analysis is internal; only S-COVER is returned. Any defective rhyme is an automatic FAIL.

## Output

The completed session provides:

```text
--- TITLE ---
--- LYRICS ---
--- STYLE PROMPT ---
--- AVOID / NEGATIVE PROMPT ---
--- S-COVER ---
```

An S-cover uses exactly **1024 × 1024 px**, aspect ratio **1:1**, simplified ratio **1:1**.

## Files

| Path | Purpose |
|---|---|
| `prompts/chatgpt-project-instructions.md` | English prompt loaded from current main |
| `workflows/short-commands.md` | `GO` and `?` interaction rules |
| `INDEX.md` | Map of this English edition |

## Scope

EasyTeam does not use paid APIs or models beyond the existing ChatGPT Pro subscription. Tuning is deliberately outside the project and belongs in a future separate project.
