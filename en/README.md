# EasyTeam — English Edition

EasyTeam is a Markdown prompt pack for ChatGPT Projects. It creates Suno-ready songs through a multi-role workflow with very little typing.

The English edition uses the same stable v1.1 workflow as the main project. It is a localization, not a separate engine or feature fork.

## Quick start

1. Copy the complete content of `prompts/chatgpt-project-instructions.md` into **Project Instructions** in a ChatGPT Project.
2. Send a short brief, for example:

   ```text
   forgotten coastal town, cinematic folk rock, English, 3 rounds
   ```

3. EasyTeam stores the brief and waits.
4. Send `GO`.
5. AUTO completes all rounds, the final quality gate, COVERMASTER, and the S-cover specification.

## Workflow

`TITLE → LYRICS → STYLE PROMPT → final CRITIC PASS → COVERMASTER → S-COVER`

Every complete round follows this exact order:

`MODERATOR → MUSICIAN → POET → PROMPTER → CRITIC → MODERATOR`

- A brief never starts generation by itself; only a separate `GO` does.
- The default is three rounds when the brief does not state a round count.
- Lyrics must never exceed 3,000 characters, including whitespace, line breaks, and section labels.
- All rounds, drafts, role messages, and checks stay internal; after `GO`, the user receives only the final result after the final `PASS`.
- The final title, lyrics, style prompt, and negative prompt must not contain real artist or producer names, aliases, or recognizable tags.
- COVERMASTER begins only after the final CRITIC `PASS`.

## Output

The completed session provides:

```text
--- TITLE ---
--- LYRICS ---
--- STYLE PROMPT ---
--- COVERMASTER ---
--- S-COVER ---
```

An S-cover uses exactly **543 × 807 px**, aspect ratio **543:807**, simplified ratio **181:269**.

## Files

| Path | Purpose |
|---|---|
| `prompts/chatgpt-project-instructions.md` | Copy this complete English prompt into Project Instructions |
| `workflows/short-commands.md` | `GO` and `?` interaction rules |
| `INDEX.md` | Map of this English edition |

## Scope

EasyTeam does not use paid APIs or models beyond the existing ChatGPT Pro subscription. Tuning is deliberately outside v1.1 and belongs in a future separate project.
