import { type ActivationContext, type Handle, initialize, MidiClip } from "@ableton-extensions/sdk";

const COMMAND_ID = "com.example.minimal-extension.rotate-midi-note-start-times";

export function activate(activation: ActivationContext) {
  const context = initialize(activation, "1.0.0");

  console.log(`Minimal Extension loaded. Current tempo: ${context.application.song.tempo} BPM`);

  context.ui.registerContextMenuAction(
    "MidiClip",
    "Rotate MIDI note start times",
    COMMAND_ID
  );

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
