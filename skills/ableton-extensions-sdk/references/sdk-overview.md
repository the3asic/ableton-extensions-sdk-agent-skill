# Ableton Extensions SDK public overview — June 2026

## Confirmed official facts

From Ableton's public Extensions page and blog:

- Extensions were introduced with **Live 12.4.5**.
- They require **Live 12 Suite Beta, version 12.4.5 or later**.
- They are **not available in Live Standard, Intro, or Lite**.
- The SDK is an open JavaScript toolkit for custom tools inside Live.
- Extensions can interact with tracks, clips, MIDI, devices, tempo, automation/parameters, and Set structure.
- Extensions are installed in **Settings → Extensions**.
- They are generally triggered from right-click context menus on relevant Live objects.
- Triggering an extension runs it once, applies changes or returns a result, then stops.
- Development requirements publicly listed: Ableton Extensions SDK and **Node JS v24.16.0 (LTS)** on macOS or Windows.
- Ableton explicitly says the SDK uses web technologies that AI coding assistants handle well.

Official SDK landing page:

- `https://ableton.github.io/extensions-sdk/`
- Says the SDK is available exclusively in Live 12.4.5 public beta and does not work with earlier Live versions.
- Download links route through Ableton beta/Centercode.

## Official video tutorial notes

Official tutorial: `How to build your first Extension for Ableton Live` (`LiXtOHsJZ6k`).

Verified transcript points:

- Extensions are custom scripts installed in Live settings and activated when Live starts.
- They can remotely control Live from other software/hardware, stage/studio/network contexts.
- They can create custom context-menu actions run by right-clicking objects in Live.
- Context-menu actions can automate complex processes or run offline audio/MIDI transformations.
- Tutorial setup: install Node.js, use a code editor, install Live 12.4.5 beta, download SDK.
- Project scaffolding is shown via `npx file:<path to Ableton create extension file>` from the SDK folder.
- Live Settings → Extensions → enable Developer Mode, then run `npm start` to connect the working filesystem project to Live.
- Required code shape includes an `activate` function and `initialize(activationContext, apiVersion)` call.
- Example reads `context.application.song.tempo`, then sets the tempo.
- Context menu example registers a MIDI clip action, resolves the clicked handle into `MidiClip`, reads/writes `clip.notes`, and rotates note start times.
- Export/package is shown with `npm run package`, producing an `.ablx` file, then dragging it into Live Settings → Extensions and restarting Live.
- Full docs are described as bundled with the SDK: open `docs/index.html`; an API folder documents the Live objects/settings the extension can interact with.

Official intro video: `Introducing Extensions SDK` (`kzJFVI5CfzM`).

Verified transcript points:

- Extensions are add-on tools that make Live Suite do things it normally would not.
- Anyone can build them with the open JavaScript SDK.
- They integrate deeply with Live, trigger from context menus, run, make a change, and return a result.
- Use cases: organize projects, spark/scramble ideas, automate repetitive work, connect Live to other tools and web services.

## Current uncertainty

The public `ableton.github.io/extensions-sdk` page is a landing page, not the full docs. Full SDK docs/download are beta-gated through Ableton/Centercode. For exact API work, use the user's local SDK docs/type declarations.
