# Extension patterns

These are compact, source-grounded patterns. Always verify against the local SDK version.

## Minimal activation

```ts
import { type ActivationContext, initialize } from "@ableton-extensions/sdk";

export function activate(activation: ActivationContext) {
  const context = initialize(activation, "1.0.0");
  console.log(`Hello from my extension. Tempo: ${context.application.song.tempo} BPM`);
}
```

This mirrors the official tutorial's first working example.

## Context-menu command

```ts
import { type ActivationContext, type Handle, initialize, MidiClip } from "@ableton-extensions/sdk";

const COMMAND_ID = "com.example.rotate-midi-note-start-times";

export function activate(activation: ActivationContext) {
  const context = initialize(activation, "1.0.0");

  context.ui.registerContextMenuAction("MidiClip", "Rotate MIDI note starts", COMMAND_ID);

  context.commands.registerCommand(COMMAND_ID, async (arg: unknown) => {
    const clip = context.getObjectFromHandle(arg as Handle, MidiClip);
    const notes = [...clip.notes];

    if (notes.length < 2) {
      console.warn("Not enough notes to rotate");
      return;
    }

    const starts = notes.map((note) => note.startTime);
    clip.notes = notes.map((note, index) => ({
      ...note,
      startTime: starts[(index + 1) % starts.length]
    }));
  });
}
```

The official tutorial does this with a selected MIDI clip and `clip.notes`.

## Handle resolution

Command callbacks receive either a `Handle` or a selection context depending on scope. For a simple object scope:

```ts
const clip = context.getObjectFromHandle(arg as Handle, MidiClip);
```

For unknown object handles, the SDK type docs allow resolving as `DataModelObject` and branching with `instanceof`, but only use classes present in local types.

## Undo transaction

```ts
await context.withinTransaction(() =>
  Promise.all([
    song.createAudioTrack(),
    song.createMidiTrack()
  ])
);
```

The SDK type docs say the transaction callback must be synchronous; do not `await` inside it.

## Modal dialog bridge

Public examples import HTML as text and show it as a data URL:

```ts
import dialogHtml from "./dialog.html";

const result = await context.ui.showModalDialog(
  `data:text/html,${encodeURIComponent(dialogHtml)}`,
  380,
  310
);
```

Observed webview message bridge in HTML examples:

```js
const message = { method: "close_and_send", params: [JSON.stringify(result)] };

if (window.webkit?.messageHandlers?.live) {
  window.webkit.messageHandlers.live.postMessage(message);
} else if (window.chrome?.webview) {
  window.chrome.webview.postMessage(message);
}
```

Localhost or file URLs may be better for complex UIs; verify allowed URL schemes in local docs/types. Public type declarations mention `file:`, `data:`, `https:`, and `http://localhost` in comments/examples.

## MIDI safety

Before writing `MidiClip.notes`:

- Preserve properties you do not intend to change.
- Clamp MIDI pitch to `0..127`.
- Use beat units consistently for `startTime` and `duration`.
- Avoid zero/negative durations.
- Handle empty clips and one-note clips.

## Audio render/import

Observed in public examples:

```ts
const renderedPath = await context.resources.renderPreFxAudio(track, startBeat, endBeat);
const projectPath = await context.resources.importIntoProject(renderedPath);

await track.createAudioClip({
  filePath: projectPath,
  startTime,
  duration,
  isWarped: true,
  loopSettings
});
```

Use `context.environment.tempDirectory` for intermediate files when available. Do not assume audio file formats or sample-rate behavior without docs or tests.

## Device parameters

Observed type surface:

```ts
const value = await parameter.getValue();
await parameter.setValue(nextValue);
```

Check `parameter.min`, `parameter.max`, and `parameter.isQuantized()`/`valueItems` before writing. Public examples skip unsafe parameters such as device on/off or chain selectors; copy that caution.

## Built-in devices only

Observed type docs for `insertDevice(deviceName, index)` say only built-in Live devices are supported and third-party plug-ins cannot be loaded this way. Always search/verify exact built-in device names; do not invent preset/plugin names.
