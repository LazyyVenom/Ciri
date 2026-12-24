# Research

Gathered on 24 December 2026. Most of it comes from public sources and reading code. Only the benchmarks and a few macOS timings were measured by us, on one Mac (A18 Pro, 8 GB, macOS 27.0).

## What we're building
The fastest free way to get a small thing done, with nothing leaving the device. Press one key, then talk or type. If it's a command, it happens. If not, the words are typed where the cursor is.

## What we know so far
1. **The tiny model exists.** Needle 3 is 29 MB, free and local. Set up properly, it got all 46 plain requests right in our own test, at about 84 ms each.
2. **That score won't hold with real people.** On 2,974 commands written by others, our trigger patterns alone were right on 47% of the requests we cover, and would have done the wrong thing on 6.8% of all commands. A simple trained classifier got 68% with 0.37% wrong. It had an advantage, because it was trained on phrases from the same crowd.
3. **Messy speech is the hard part.** Needle got 4 or 5 of 12 indirect requests right, depending on the run, and acted on 4 of 10 sentences where it should have done nothing. Some of its answers also change with the time of day. The best fix looks like a small meaning model in front, and asking the person when unsure.
4. **Others already do parts of this for free.** FluidVoice (about 13,800 stars) has local dictation and an early command mode. Homie (11 stars) is very close to our design. Being fast, free and local is not enough to stand out.
5. **Dictation can feel instant.** Raymarch keeps its models loaded and the microphone warm. By our sum from its author's timings, text appears about 120 to 370 ms after you let go.
6. **Apple's built-in speech recognition is good enough to start with.** In our tests the final text landed about 0.16 to 0.19 s after the speech ended, at worst 0.55 s. It got 5.0% of words wrong on 160 clips of real Indian English. On our Mac it was already installed. Hindi is still unsolved.
7. **Starting a script is slow, calling macOS directly isn't.** About 0.04 ms for a direct call, against 63 ms to start an empty AppleScript.
8. **iPhone is possible but limited.** The Action button can start listening without opening the app. Reminders, calendar and our own timers can run silently. Messages and calls need a tap. Wi-Fi and Bluetooth can't be switched directly.
9. **File jobs are fast enough.** Zipping, converting, merging and shrinking normal files took 0.05 to 0.27 seconds with macOS's own tools. Needle picked the right job for 15 of 16 plain phrases, but only 4 of 10 casual ones.
10. **Timers and music are the most used tasks, but a weak reason to switch.** Changing selected text, saving what's on screen and quick capture look stronger. That ranking is our judgement.

## Pages

| Topic | Page | Basis |
|---|---|---|
| Market | [Rivals](market/rivals.md) | Public sources; no app was installed |
| Market | [What people want done fast](market/what-people-want.md) | Surveys, install counts, forum posts |
| Platforms | [What an iPhone app can do](platforms/iphone.md) | Apple docs and developer reports; not tried on a phone |
| Platforms | [Mac launcher speed and system controls](platforms/raymarch-launcher.md) | Read from Raymarch's code; some timings ours |
| Speech | [How Raymarch does fast dictation](speech/raymarch-dictation.md) | Read from code; timings are its author's |
| Speech | [Speech engines compared](speech/speech-engines.md) | Apple's engine measured by us; the rest published or claimed |
| Models | [Tiny tool-calling models](models/tiny-tool-models.md) | Vendor and user reports |
| Models | [Understanding messy commands](models/understanding-messy-commands.md) | Published results, plus a check we ran |
| Models | [How a 56B model runs on a watch](models/pack-of-pups.md) | Public model files and vendor figures |
| Benchmarks | [Needle 3 on Siri-style requests](benchmarks/needle-3/README.md) | Measured by us, scripts included |
| Benchmarks | [Command matching on other people's phrases](benchmarks/command-matching/README.md) | Measured by us, scripts and data included |
| Benchmarks | [Apple speech speed test](benchmarks/apple-speech/README.md) | Test code; results are in the speech engines page |
| Ideas | [Proposed first version](ideas/first-version.md) | Proposal; times mostly estimated |
| Benchmarks | [File job timings](benchmarks/file-jobs/README.md) | Measured by us, script included |
| Ideas | [Quick file jobs](ideas/file-jobs.md) | Timings and phrase test by us |

## Not decided yet
- **Build our own app, or add instant commands to FluidVoice?** Its command mode works by having an AI write Terminal commands. We saw no instant route for simple ones, but haven't read all of its code.
- **What goes in the first version?** The strongest candidates are changing selected text, saving what's on screen, and quick capture.
- **What happens when it's unsure?** Showing the top three choices costs no memory. A larger local model is a tight fit on 8 GB.

## Next steps
1. Use FluidVoice and Homie for a day each. Note where they feel slow or get things wrong.
2. Collect about 200 real phrases from other people, worded the way they'd say them.
3. Run the pass-or-kill test in [understanding messy commands](models/understanding-messy-commands.md) on those phrases.
