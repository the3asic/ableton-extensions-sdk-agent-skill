# Related Ableton APIs this skill should not confuse

## Extensions SDK

- New JavaScript/TypeScript SDK for Live 12.4.5+ Suite beta.
- Packages `.ablx` extensions.
- Installed via Live Settings → Extensions.
- Triggered mainly through context menus and can mutate Set structure/data.

## Max for Live

- Max patching environment for instruments, effects, MIDI/audio devices, custom signal processing, and UI.
- Files are usually `.amxd`.
- Excellent for real-time audio/MIDI/synthesis and device patching.
- Not the same API as Extensions SDK.

## Python Remote Scripts / LOM

- Python control surface scripts and Live Object Model access.
- Used by many Ableton MCP/CLI bridges.
- Useful for external control and agent tooling, but method names and object model are not Extensions SDK names.

## Ableton MCP / Producer Pal / CLI bridges

- Agent-to-Live control surfaces.
- Useful when the task is "control Live now" from an AI assistant.
- Not the same as building an `.ablx` extension inside Live.

## Ableton Link SDK

- Tempo/sync protocol for apps and devices.
- Not for editing Live Sets, clips, devices, or `.ablx` packages.

## Audio plug-in SDKs

- VST/AU/CLAP/etc. create plug-ins hosted by DAWs.
- Not Ableton Extensions SDK.
