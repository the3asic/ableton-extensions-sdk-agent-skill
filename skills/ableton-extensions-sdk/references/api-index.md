# Observed SDK API index — beta snapshot

This is a compact index derived from public example packages that vendor `@ableton-extensions/sdk` **1.0.0-beta.0**. It is not a substitute for the official SDK docs bundled with the user's SDK download.

Use it as a quick map, then verify against local type declarations.

## Package

Observed package:

- `@ableton-extensions/sdk` version `1.0.0-beta.0`
- Node engine in package metadata: `>=22.11.0`
- Exported types/classes include `ActivationContext`, `ExtensionContext`, `Application`, `Song`, `Track`, `AudioTrack`, `MidiTrack`, `Clip`, `AudioClip`, `MidiClip`, `ClipSlot`, `Scene`, `Device`, `DeviceParameter`, `RackDevice`, `DrumRack`, `Simpler`, `Sample`, `Resources`, `Ui`, `Commands`, `Environment`, `Handle`, `ContextMenuScope`, `NoteDescription`, `initialize`.

## Lifecycle/context

```ts
export function activate(activation: ActivationContext) {
  const context = initialize(activation, "1.0.0");
}
```

`ExtensionContext` exposes:

- `application`
- `commands`
- `environment`
- `resources`
- `ui`
- `getObjectFromHandle(handle, type)`
- `withinTransaction(fn)`

`withinTransaction` groups mutations into a single undo step. The SDK type docs say the callback must be synchronous; returning `Promise.all([...])` can group multiple async operations.

## Context-menu scopes

Observed `ContextMenuScope<"1.0.0">` values:

```text
AudioClip
AudioTrack
ClipSlot
DrumRack
MidiClip
MidiTrack
Sample
Scene
Simpler
ClipSlotSelection
AudioTrack.ArrangementSelection
MidiTrack.ArrangementSelection
```

Simple object scopes pass a `Handle` as the command argument. Selection scopes pass selection objects.

## Data shapes

`ArrangementSelection`:

```ts
{
  time_selection_start: number;
  time_selection_end: number;
  selected_lanes: Handle[];
}
```

`ClipSlotSelection`:

```ts
{ selected_clip_slots: Handle[] }
```

`NoteDescription`:

```ts
{
  pitch: number;
  startTime: number;
  duration: number;
  velocity?: number;
  muted?: boolean;
  probability?: number;
  velocityDeviation?: number;
  releaseVelocity?: number;
  selected?: boolean;
}
```

## Objects and selected members

### Application / Song

- `context.application.song`
- `song.tracks`, `song.returnTracks`, `song.mainTrack`, `song.scenes`, `song.cuePoints`
- `song.tempo` get/set
- `song.gridQuantization`, `song.gridIsTriplet`, `song.rootNote`, `song.scaleName`, `song.scaleMode`, `song.scaleIntervals`
- `song.createAudioTrack()`, `song.createMidiTrack()`, `song.createScene(index)`
- `song.deleteTrack(track)`, `song.deleteScene(scene)`
- `song.duplicateTrack(track)`, `song.duplicateScene(scene)`
- `song.createCuePoint(time)`, `song.deleteCuePoint(cuePoint)`

### Track / AudioTrack / MidiTrack

- Track common: `name`, `mute`, `solo`, `mutedViaSolo`, `arm`, `clipSlots`, `takeLanes`, `arrangementClips`, `groupTrack`, `devices`, `mixer`
- Track methods: `createTakeLane()`, `insertDevice(deviceName, index)`, `deleteDevice(device)`, `duplicateDevice(device)`, `deleteClip(clip)`, `clearClipsInRange(startTime, endTime)`
- `AudioTrack.createAudioClip({ filePath, startTime, duration?, isWarped?, loopSettings? })`
- `MidiTrack.createMidiClip(startTime, duration)`

### Clip / MidiClip / AudioClip / ClipSlot

- Clip common: `name`, `startTime`, `endTime`, `duration`, `startMarker`, `endMarker`, `looping`, `loopStart`, `loopEnd`, `color`, `muted`
- `MidiClip.notes` get/set
- `AudioClip.filePath`, `warping`, `warpMode`, `warpMarkers`
- `ClipSlot.clip`, `ClipSlot.deleteClip()`, `ClipSlot.createMidiClip(length)`, `ClipSlot.createAudioClip(args)`

### Devices

- `Track.devices`
- `Track.insertDevice(deviceName, index)` supports built-in Live devices only in observed type docs.
- `Device.name`, `Device.parameters`
- `DeviceParameter.name`, `min`, `max`, `isQuantized`, `defaultValue`, `valueItems`, `getValue()`, `setValue(value)`
- Rack/chain surfaces include `RackDevice.chains`, `insertChain(index)`, `Chain.devices`, `Chain.mixer`, `DrumRack`, `DrumChain.receivingNote`.
- `Simpler.sample`, `Simpler.replaceSample(filePath)`

### UI, commands, resources, environment

- `context.commands.registerCommand(commandId, callback)`
- `context.commands.executeCommand(commandId, ...args)`
- `context.ui.registerContextMenuAction(scope, title, commandId)`
- `context.ui.showModalDialog(url, width, height)`
- `context.ui.withinProgressDialog` or lower-level progress dialog support may exist; verify in local types.
- `context.resources.renderPreFxAudio(audioTrack, startTime, endTime)`
- `context.resources.importIntoProject(filePath)`
- `context.environment.storageDirectory`, `tempDirectory`, `language`

## Enums observed

- `GridQuantization`: no grid through thirty-second grid values.
- `WarpMode`: `Beats`, `Tones`, `Texture`, `Repitch`, `Complex`, `ComplexPro`.

## Generate a fresh index

Use:

```bash
python3 skills/ableton-extensions-sdk/scripts/extract-sdk-api.py /path/to/ableton-extensions-sdk-*.tgz > /tmp/api-index.md
```

Then compare with this file before trusting beta API details.
