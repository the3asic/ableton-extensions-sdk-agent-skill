---
name: ableton-extensions-sdk
description: Use when building, debugging, packaging, or reviewing Ableton Live Extensions SDK projects for Live 12.4.5+ Suite beta using JavaScript/TypeScript, Node, .ablx packages, context-menu actions, modal UIs, or SDK API/types. Do not use for Max for Live, Python Remote Scripts/LOM, Ableton MCP control, Link SDK, or generic music production unless the user specifically asks for Extensions SDK.
---

# Ableton Extensions SDK

Use this skill for the **new Ableton Live Extensions SDK**: JavaScript/TypeScript tools packaged as `.ablx` and installed in Live's **Settings → Extensions**.

## First decision

Before coding, classify the request:

- **Use this skill**: Live 12.4.5+ Suite beta, Extensions SDK, `.ablx`, JavaScript/TypeScript extension, context-menu action, modal UI, SDK API/types, packaging/installing an Extension.
- **Do not treat as Extensions SDK**: Max for Live `.amxd`, Python Remote Script / LOM, Ableton MCP, Producer Pal REST, Ableton Link, VST/AU plug-ins, or generic "make me a beat" production help.

If the user mixes surfaces, stop and explain the distinction before writing code.

## Mandatory source policy

Read `references/source-policy.md` before API-specific work.

Core rule: **do not invent SDK imports, methods, manifest fields, package names, CLI commands, context-menu scopes, or lifecycle functions.** Use only:

1. Official Ableton SDK docs bundled with the user's SDK download.
2. Local `@ableton-extensions/sdk` / `@ableton-extensions/cli` type declarations.
3. The user's existing extension project files.
4. Verified public examples, clearly labeled as examples.

If those sources are missing, ask for the SDK folder/path or mark the API detail as unverified.

## Standard workflow

1. **Inspect project reality**
   - Read `manifest.json`, `package.json`, lockfile, `tsconfig.json`, `build.ts`/bundler config, and `src/extension.ts`.
   - Locate SDK package source: `node_modules/@ableton-extensions/sdk`, local `vendor/*.tgz`, or official SDK folder.
   - Check Node version. Ableton public page says Node `v24.16.0 (LTS)`; observed package engines say `>=22.11.0`. Prefer the project's own SDK docs/scripts.
   - For setup work, require the user to provide the Ableton SDK zip/folder and Live 12.4.5+ Suite beta installer locally. Do not download, commit, push, or redistribute Ableton beta files.

2. **Ground the API**
   - If type declarations are present, use them.
   - If not, run `scripts/extract-sdk-api.py <path-to-sdk.tgz-or-d.ts>` from this repo or inspect the local docs manually.
   - Compare against `references/api-index.md` only as a beta snapshot, not authority.

3. **Make the smallest safe change**
   - Use TypeScript.
   - Keep command IDs globally unique, e.g. reverse-DNS or package-name prefix.
   - Validate handles with `context.getObjectFromHandle(handle, ExpectedClass)`.
   - Mutate clips/tracks/devices only after checking empty selections, note ranges, beat ranges, and audio file paths.

4. **Build and verify**
   - Use the project's own scripts first, usually `npm run build` or `npm run package`.
   - Do not make up a packaging command if `package.json` or SDK docs disagree.
   - Report what was actually verified by typecheck/build/package.
   - Live behavior is not verified unless you actually ran it in Live 12.4.5+ Suite beta.
   - Report platform evidence separately. macOS/Tart build checks do not prove Windows Live runtime support, and Windows build/package checks do not prove Windows Developer Mode until the dev command connects to Live.

## Common confirmed patterns

See `references/extension-patterns.md` for source-cited examples.

High-level patterns seen publicly:

- Lifecycle: export an `activate(activation)` function and call `initialize(activation, "1.0.0")`.
- Context menu: `context.ui.registerContextMenuAction(scope, title, commandId)` plus `context.commands.registerCommand(commandId, callback)`.
- Handle resolution: `context.getObjectFromHandle(arg as Handle, MidiClip)` or another SDK class.
- Undo grouping: `context.withinTransaction(fn)`; the callback must be synchronous. Returning `Promise.all([...])` is a pattern in the SDK declarations/examples.
- Modal UIs: `context.ui.showModalDialog(url, width, height)`; public examples use `data:text/html,...` and webview bridges.
- Packaging: public examples use `npm run build && extensions-cli package`, with `.ablx` as a zip containing at least `manifest.json` and the built entry file.

## References

- `references/sdk-overview.md` — public official facts and video/tutorial notes.
- `references/source-policy.md` — source hierarchy and anti-hallucination rules.
- `references/project-structure.md` — observed file/manifest/build conventions.
- `references/api-index.md` — observed SDK 1.0.0-beta.0 API snapshot from public type declarations.
- `references/extension-patterns.md` — minimal, context menu, modal, MIDI, audio, device patterns.
- `references/related-ableton-apis.md` — what this is not.
- `references/troubleshooting.md` — beta/setup/build/install issues.
- `references/validation.md` — checklist before shipping or claiming success.
- `references/lab-validation.md` — claim levels for VM/dev-mode/Live behavior validation.

## Hard no's

- Do not commit Ableton SDK tarballs or docs unless their license explicitly permits redistribution.
- Do not accept installer EULAs on the user's behalf without explicit user confirmation.
- Do not paste large proprietary docs into the skill.
- Do not claim compatibility with Live Standard/Intro/Lite; public Ableton FAQ says Extensions are for Live 12 Suite beta 12.4.5+.
- Do not claim a generated extension works inside Live unless it has been manually tested in Live.
