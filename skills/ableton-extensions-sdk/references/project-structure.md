# Observed Extensions SDK project structure

This page summarizes public examples. Treat it as a beta snapshot, not as a replacement for official SDK docs.

## Typical project

Observed in `federico-pepe/ableton-live-extensions`:

```text
my-extension/
├── manifest.json
├── package.json
├── package-lock.json
├── build.ts
├── tsconfig.json
├── src/
│   ├── extension.ts
│   ├── dialog.html        # optional
│   └── html.d.ts          # optional, for importing HTML as text
└── vendor/
    ├── ableton-extensions-sdk-1.0.0-beta.0.tgz
    └── ableton-extensions-cli-1.0.0-beta.0.tgz
```

Other public projects may keep the extension at repo root, use Vite/React dialogs, or custom packaging scripts.

## Manifest

Observed fields:

```json
{
  "name": "Duplicate Track",
  "author": "Federico Pepe",
  "entry": "dist/extension.js",
  "version": "0.0.7",
  "minimumApiVersion": "1.0.0"
}
```

The CLI examples require at least `manifest.json`, a valid `entry`, and a built entry file. Do not assume additional manifest fields unless local docs/types say so.

## package.json patterns

Common scripts:

```json
{
  "scripts": {
    "build": "tsc --noEmit && tsx build.ts --production",
    "build:dev": "tsc --noEmit && tsx build.ts",
    "start": "npm run build:dev && extensions-cli run",
    "package": "npm run build && extensions-cli package"
  }
}
```

Observed dependencies:

```json
{
  "dependencies": {
    "@ableton-extensions/sdk": "file:./vendor/ableton-extensions-sdk-1.0.0-beta.0.tgz"
  },
  "devDependencies": {
    "@ableton-extensions/cli": "file:./vendor/ableton-extensions-cli-1.0.0-beta.0.tgz",
    "esbuild": "0.28.0",
    "tsx": "^4.19.0",
    "typescript": "^5.9.3"
  }
}
```

The packages were not publicly visible on npm during this research. Public examples often reference local `vendor/*.tgz`; do not run `npm install @ableton-extensions/sdk` blindly.

## Bundling

Observed `build.ts` pattern uses esbuild:

```ts
await esbuild.build({
  entryPoints: ["src/extension.ts"],
  outfile: manifest.entry,
  bundle: true,
  format: "cjs",
  platform: "node",
  minify: production,
  sourcemap: !production,
  loader: { ".html": "text" }
});
```

## Packaging

- `.ablx` packages are zip-like archives.
- Minimal observed package contents: `manifest.json` and `dist/extension.js`.
- Asset/model directories can be included with CLI flags such as `extensions-cli package -i model` in public examples, or via custom packaging scripts.
- Official tutorial shows `npm run package`, then dragging the `.ablx` into Live Settings → Extensions and restarting Live.

## Development run

Official tutorial and public examples use:

```bash
npm start
```

This usually builds a dev bundle and runs `extensions-cli run` to connect the local working directory to Live Developer Mode.

## Scaffold command

The official tutorial shows creating a project with:

```bash
npx file:<path-to-the-Ableton-create-extension-file-from-the-SDK-folder>
```

The exact filename may vary with SDK release. Use the official SDK bundle and do not guess.
