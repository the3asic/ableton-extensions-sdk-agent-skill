# Validation checklist

## Skill/repo validation

- `SKILL.md` starts with `---` as the first bytes.
- Frontmatter includes `name` and `description`.
- Skill folder name matches `name`.
- `description` contains positive triggers and negative exclusions.
- Links in references point to existing files or public URLs.
- No Ableton SDK tarballs/docs are committed unless redistribution is explicitly permitted.

Run:

```bash
python3 skills/ableton-extensions-sdk/scripts/validate-skill.py skills/ableton-extensions-sdk
```

## Extension project validation

Before saying work is done:

1. Read `manifest.json`.
2. Read `package.json` and use its scripts.
3. Locate SDK docs/types and confirm API names.
4. Run typecheck/build.
5. Run package command if requested.
6. Inspect generated `.ablx` contents if possible.
7. Label Live-only verification as manual unless actually tested in Live.

Use `references/lab-validation.md` to separate skill/toolchain/build/dev-connection/Live-behavior claims.

## API validation

For API-specific code:

- Confirm imports exist in local SDK declarations.
- Confirm context-menu scope exists in `ContextMenuScope`.
- Confirm classes used with `getObjectFromHandle` are exported.
- Confirm mutation methods return `Promise` when awaited.
- Confirm units: beats vs seconds vs samples.
- Confirm paths: absolute file path vs imported project path.

## Safety validation

- Do not delete clips/tracks/devices without a clear user request.
- Use `withinTransaction` for grouped mutations when appropriate.
- Guard empty selections and empty clips.
- Clamp MIDI note values and parameter ranges.
- Avoid relying on device/preset names without checking local Live/device search.
