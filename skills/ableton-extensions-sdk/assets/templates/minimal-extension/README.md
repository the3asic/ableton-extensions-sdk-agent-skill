# Minimal Ableton Extensions SDK template

This is a lightweight scaffold for an `.ablx` TypeScript extension. It does **not** include Ableton SDK tarballs.

## Setup

1. Download the official SDK through Ableton's beta/Centercode flow.
2. Copy the SDK and CLI tarballs into `vendor/`.
3. Adjust `package.json` file paths to match the actual tarball names.
4. Run:

```bash
npm install
npm start      # dev connection to Live Developer Mode
npm run package
```

Use the official `ableton-create-extension` scaffold when available; this template is mainly for agents to understand project shape.
