# Proposed first version

A proposal from the 24 Dec 2026 research. Nothing here is decided or built.

## One key, three jobs
Hold the key and talk, or tap it and type.
1. **Selected a file?** Do the file job: "compress this", "make it a pdf". See [quick file jobs](file-jobs.md).
2. **Said a command?** Do it: timer, reminder, open an app, volume, dark mode.
3. **Neither?** Type the words where the cursor is.

If it isn't sure which one, it shows the top three choices instead of guessing.

## How it stays fast
- One small app that is always running and calls macOS directly.
- Speech model loaded and microphone ready before the key is pressed. The mic indicator would stay on, so make this a setting.
- Whole-sentence patterns first, then a small meaning model, then ask. No large model kept in memory.
- Undo instead of "are you sure?", except for sending, paying and deleting.

## Time budget after letting go of the key

| Step | Time | Basis |
|---|---|---|
| Catch the last sound | 50–150 ms | Target |
| Speech to text, Apple's engine | 160–190 ms typical | Measured by us |
| Decide what was meant | 20–60 ms | Estimated |
| Do it, for simple commands | under 10 ms | Estimated |
| **Total** | **about 240–410 ms** | Estimated |

Phonon-2 could cut the speech step to about 20 ms, by timings from an M3. It is English only.

## Talking back
Off by default. A short spoken reply took about 3 seconds to play, longer than the whole command. Show the result and play a short sound. Speak only when asked to read something aloud, or when eyes are busy.

## Leave for later
- **iPhone:** start with reminders, timers and notes from the Action button. See [iPhone limits](../platforms/iphone.md).
- **Changing selected text** ("make this shorter"): needs a model that can write, which is tight on 8 GB.
- **Hindi and Hinglish:** no engine we checked is clearly good enough yet, and we tested none ourselves.

## What would stop us
The pass-or-kill numbers in [understanding messy commands](../models/understanding-messy-commands.md). The main one: 9 or more wrong actions on 300 sentences that should do nothing.
