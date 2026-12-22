# bmad-mm

BMad-modulen `mm`: Melling, en domeneanalytiker som kartlegger et domene med
[Mellings metode](https://github.com/stigmelling/mellings_metode). Hver av de seks
boksene får sitt eget dokument: aktører, mål/hensikt, begrep, regler og beste praksis,
hendelser og prosess, og systemstøtte.

## Installere

Modulen krever [uv](https://docs.astral.sh/uv/) og skillene `bmad` og `bmad-facilitate`:

```bash
npx skills add bmad-code-org/BMAD-METHOD --skill bmad bmad-facilitate -y
npx skills add stigmelling/bmad-mm --skill mm-agent-melling -y
```

Be så agenten om `bmad setup mm`, og si «snakk med Melling» for å starte.

## Oppgradere

```bash
npx skills update -p -y
```

Kommandoen oppdaterer alle skills i prosjektet. Kjør `bmad setup mm` etterpå.
Legg egne tilpasninger i `_bmad/custom/`. Endringer i selve skill-mappen blir overskrevet.

## Gi ut en ny versjon

1. Endre skillen i `skills/mm-agent-melling/`.
2. Kjør testene: `uv run --with pytest pytest tests/mm-agent-melling`
3. Øk `version` i `skills/mm-agent-melling/bmod.toml`, og beskriv endringen i `CHANGELOG.md`.
4. Push til `main`. BMad leser versjonen derfra.

## Lisens

[MIT](LICENSE)
