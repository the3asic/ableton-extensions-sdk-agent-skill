# Lab validation workflow

Use this page when you need to distinguish repo validation from actual Ableton Live validation.

## Claim levels

- **Skill format validated**: `validate-skill.py` passes and the references/templates exist.
- **Toolchain prepared**: Node/npm and Python are available in the test environment.
- **Extension build validated**: the target extension project typechecks/builds/packages with its own scripts.
- **Dev connection validated**: `npm start` or the SDK's dev command connects to Live Developer Mode.
- **Live behavior validated**: the extension appears in Live, runs from the expected context menu, and the observed Set mutation/UI behavior matches the claim.

Do not collapse these levels into "works". A TypeScript build does not prove Live behavior.

## Direct host path

Most users do not need a VM. If they can install the Live beta on their normal macOS or Windows machine, direct host testing is the shortest path:

1. User provides the SDK zip/folder and Live 12.4.5+ Suite beta installer.
2. Agent imports the SDK into ignored local storage.
3. Agent builds/packages the extension with the project scripts.
4. User/agent starts Live beta and verifies Developer Mode / Extension Host.

Use explicit evidence labels: macOS build, Windows build, Tart VM build, Live dev connection, and Live behavior are separate claims.

## Tart macOS VM pattern

Tart can provide an isolated macOS lab for Ableton beta work:

```bash
tart clone macos14-clean ableton-live-beta-dev
tart set ableton-live-beta-dev --cpu 6 --memory 16384 --display 1440x900 --disk-size 80
tart run --dir="ableton-skill:/path/to/ableton-extensions-sdk-agent-skill" ableton-live-beta-dev
```

Inside the VM:

1. Install Live 12.4.5+ Suite beta from Ableton's beta/Centercode flow.
2. Install the Extensions SDK and documentation from the same release activity.
3. Install Node version required by the current Ableton page or bundled SDK docs.
4. Build from a real extension project using that project's `package.json` scripts.
5. Use Live Settings -> Extensions and the SDK dev command to verify Developer Mode.

If the VM only has Node and the skill repo mounted, report it as toolchain/skill validation only.

Observed local boundary from ABM's lab:

- Tart can manage VM lifecycle, shared folders, IP lookup, SSH access, screenshots, and VNC/Screen Sharing access.
- `tart exec` requires Tart Guest Agent; it failed in the current VM when the agent RPC path was unavailable.
- Full computer-use style GUI control from Codex was not proven. App launch and screenshots worked; simulated GUI input hit macOS automation limits.

## Windows lab options

For Windows isolation, prefer a persistent Hyper-V VM when available. Hyper-V plus PowerShell Direct is closer to an agent-controllable Tart equivalent than Windows Sandbox because it supports a long-lived VM and command execution from the host.

Windows Sandbox is lighter and disposable. It is useful for one-shot smoke checks with mapped folders and logon commands, but it is a poor fit for repeated Ableton Live beta installs or authorization-dependent GUI workflows.

VirtualBox/Vagrant can work when Hyper-V is not the right fit, but they add more setup surface. Treat them as fallback lab infrastructure, not proof of Live runtime compatibility.

## Feedback capture

Ableton's beta activity asks for feedback across bugs, setup issues, documentation gaps, missing APIs, and feature wishes. Capture findings in the same categories so they can be turned into Live 12 feedback:

- **Praise**: expected behavior that worked cleanly.
- **Suggestion**: docs, workflow, API, or UX improvements.
- **Bug**: broken behavior with exact Live version, SDK version, command, logs, and reproduction steps.
