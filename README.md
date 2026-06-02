# Ableton Extensions SDK Agent Skill

A portable `SKILL.md`-based Agent Skill for building, debugging, reviewing, and packaging **Ableton Live Extensions SDK** projects.

This is for the new JavaScript/TypeScript `.ablx` Extensions SDK introduced with **Ableton Live 12.4.5 Suite beta**. It deliberately separates that surface from Max for Live, Python Remote Scripts/LOM, Ableton MCP bridges, Ableton Link, and audio plug-in SDKs.

This repo is meant to evolve from real extension-development work. When a project exposes a setup problem, documentation gap, missing API, packaging edge case, or Live-only behavior, fold that evidence back into the skill instead of treating this as a static one-shot prompt.

## What this repo gives an agent

- A concise activation skill: `skills/ableton-extensions-sdk/SKILL.md`
- Source-grounding rules so the agent does not invent SDK APIs
- Public research notes from official Ableton pages, official videos, and public example repos
- Project-structure and packaging conventions observed in public `.ablx` projects
- A compact observed API index for SDK `1.0.0-beta.0` based on public example-package type declarations
- Templates for a minimal TypeScript extension scaffold
- Validation scripts for skill format and generated API references

## Install

Clone the repo, then copy or symlink the skill directory into your agent's skills folder.

```bash
git clone https://github.com/the3asic/ableton-extensions-sdk-agent-skill.git
```

### Claude Code

```bash
mkdir -p ~/.claude/skills
ln -s "$PWD/ableton-extensions-sdk-agent-skill/skills/ableton-extensions-sdk" ~/.claude/skills/ableton-extensions-sdk
```

### Codex / OpenAI agents

```bash
mkdir -p ~/.agents/skills
ln -s "$PWD/ableton-extensions-sdk-agent-skill/skills/ableton-extensions-sdk" ~/.agents/skills/ableton-extensions-sdk
```

### Gemini CLI

```bash
mkdir -p ~/.gemini/skills
ln -s "$PWD/ableton-extensions-sdk-agent-skill/skills/ableton-extensions-sdk" ~/.gemini/skills/ableton-extensions-sdk
```

### Hermes

```bash
mkdir -p ~/.hermes/skills
ln -s "$PWD/ableton-extensions-sdk-agent-skill/skills/ableton-extensions-sdk" ~/.hermes/skills/ableton-extensions-sdk
```

## Use

Ask your coding agent something like:

- "Build an Ableton Extensions SDK tool that rotates MIDI notes in a selected clip."
- "Review this `.ablx` extension project for SDK/API hallucinations."
- "Package my Live 12.4.5 Extension and tell me what still needs manual Live testing."
- "Turn this idea into an Extensions SDK project, not Max for Live and not Python Remote Script."

The skill should push the agent to inspect your local official SDK docs/types first. Public docs are still beta-gated; this repo does **not** vendor Ableton's SDK tarballs.

## User-provided beta files

For real setup or runtime validation, the user must provide these Ableton beta files locally:

- Ableton Extensions SDK zip, for example `extensions-sdk-1.0.0-beta.0.zip`
- Ableton Live 12.4.5+ Suite beta installer, for example a macOS DMG or Windows installer from Ableton's beta/Centercode flow

An agent can help with mechanical setup after the files exist: unpack the SDK into ignored local storage, install dependencies, build/package an extension, install Live beta on the test machine, and attempt Developer Mode smoke tests. The agent should not download, commit, push, or redistribute Ableton SDK zips/tarballs/docs/examples/API dumps, Live installers, account material, authorization files, or generated `.ablx` packages.

Tart is optional. It is useful when you need to keep a production macOS music setup isolated from Ableton beta software. Most users can test directly on their own macOS or Windows machine if they are comfortable installing the Live beta there. Windows support should be reported as a separate claim: build/package passing on Windows does not prove Live Developer Mode or Extension Host behavior until `npm start` connects to a Windows Live beta instance.

## Important caveat

The official SDK package and full documentation are distributed through Ableton's beta/Centercode flow. This repo is a skill and research scaffold, not a redistribution of the SDK. For API-specific work, provide your agent with the local SDK folder or an existing extension project so it can read the real `@ableton-extensions/sdk` type declarations and project scripts.

## Iteration loop

When using this skill on a real extension:

1. Capture what was actually tested: typecheck, build, package, `npm start`, packaged install, and Live behavior are separate claims.
2. Add durable notes for new SDK/API facts only after grounding them in local SDK docs/types, the project itself, official pages, or clearly labeled public examples.
3. Keep beta-specific claims narrow. Live 12.4.5+ Suite beta and the SDK can change quickly.
4. Do not commit SDK tarballs, proprietary docs, Ableton account material, or generated extension packages unless redistribution is explicitly allowed.

See `skills/ableton-extensions-sdk/references/lab-validation.md` for a local VM/dev-mode validation pattern.

For local ABM development, update this repo first, then sync the skill into `~/the3asic-agentkit`:

```bash
scripts/sync-to-agentkit.sh
```

This copies the skill into the agentkit tracked `skills/` tree and then refreshes Codex skill symlinks. It avoids committing an absolute symlink that would break on other machines.

## Sources

See `skills/ableton-extensions-sdk/references/sdk-overview.md` and `source-policy.md`.

## License

MIT for this skill/repo content. Ableton, Live, Max for Live, and the Ableton Extensions SDK are trademarks/products of Ableton; the SDK itself is not included here.
