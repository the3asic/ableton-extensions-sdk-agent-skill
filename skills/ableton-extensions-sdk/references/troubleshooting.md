# Troubleshooting

## SDK/docs not found

Ask the user for the official SDK folder or an existing extension project. Public Ableton pages route downloads through the beta/Centercode flow; this repo does not include SDK tarballs.

Look for:

- `docs/index.html`
- an API docs folder
- `@ableton-extensions/sdk*.tgz`
- `@ableton-extensions/cli*.tgz`
- an `ableton-create-extension` package/file

## npm package 404

During this research, `@ableton-extensions/sdk` and `@ableton-extensions/cli` were not confirmed as public npm packages. Public examples use local `file:./vendor/*.tgz` dependencies. If `npm install` fails, check the SDK bundle and local `vendor/` references.

## Node version mismatch

- Ableton public FAQ says Node JS `v24.16.0 (LTS)`.
- Observed beta package metadata says `>=22.11.0`.
- Prefer the SDK docs bundled with the user's actual version. If unsure, install/use the version Ableton names.

## Live does not show the extension

Check:

- Live is Suite 12.4.5+ beta.
- Extension installed in Settings → Extensions.
- Developer Mode status matches the workflow:
  - `npm start` for development connection.
  - packaged `.ablx` installed and Live restarted for installed mode.
- `manifest.json` entry path matches the built output.
- Build actually produced `dist/extension.js` or the manifest entry.

## Context-menu action missing

Check:

- The registered scope matches the object being right-clicked.
- Command ID in `registerContextMenuAction` exactly matches `registerCommand`.
- Extension loaded successfully; inspect console/logs from `npm start`.
- Scope is in local `ContextMenuScope` type.

## Build fails on HTML imports

Public examples use esbuild loader:

```ts
loader: { ".html": "text" }
```

and a `src/html.d.ts` file such as:

```ts
declare module "*.html" {
  const content: string;
  export default content;
}
```

## Packaging assets/models

If the extension needs models, UI bundles, samples, or other assets, do not assume they are included. Check the CLI docs and package script. Public examples use `extensions-cli package -i model` or custom zip scripts.

## Manual Live testing

A successful TypeScript build/package only verifies syntax and packaging. It does not prove the extension behaves correctly inside Live. State this clearly unless you actually tested in Live.
