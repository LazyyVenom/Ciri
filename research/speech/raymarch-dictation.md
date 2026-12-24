# How Raymarch does fast dictation

Read on 24 Dec 2026. Code only: nothing was built, run or timed.

- App: `SylvanFranklin/raymarch` at `25755c2` (23 Dec 2026).
- Speech engine: `SylvanFranklin/raymarch-transcribe` at `eabe08e` (7 Dec 2026, tagged v0.2.0 and v0.3.0).
- Speech library: FluidAudio 0.18.5, the version the engine pins (`Package.resolved:9-10`).

Short names used below:
- **TE** = `Sources/Raymarch/TranscribeExtension.swift` (app)
- **main**, **Capture**, **Transcriber**, **Models**, **Vocabulary**, **History** = files in `Sources/RaymarchTranscribe/` (engine)

`HotKey.swift`, `AudioOutput.swift` and `SelectedText.swift` are in `Sources/Raymarch/`, not `Sources/RaymarchCore/`.

## Two things to know first

1. **It is speech to text, not TTS.** Nothing in Raymarch speaks (section 6).
2. **Parakeet v3 is no longer the main model.** Since 7 Dec, recordings up to 15 s use Phonon-2, an English-only retraining of Parakeet v3. Parakeet v3 handles only longer ones (`Transcriber:27-36`, commit `eabe08e`). The app's comments and docs still say Parakeet.

## 1. From key press to text

**Before any key press**
1. Turning the extension on starts a second program, `raymarch-transcribe serve --warm`, and leaves it running (TE:84-110, 301-340).
2. That program loads both speech models at once and runs each on silence, because the first real run is 140 to 220 ms slower (`Transcriber:73-77, 87-95`).
3. The microphone is opened and kept on. The newest 0.3 s of sound is held in memory all the time (`Capture:22-24, 47, 121-125`). Default setting: `warm_mic = true` (`Config+DefaultTOML.swift:610`).
4. The app loads its sounds and compiles the pointer effect early (TE:91, 105).

**Key down**
5. Default key: F5, held (`Config+DefaultTOML.swift:151`). It uses the old Carbon hotkey call, which reports press and release and needs no Accessibility permission (`HotKey.swift:4-6, 30, 38-55`).
   Started from the launcher instead, it is a toggle: Enter starts, Enter stops (TE:153-160, 524-529).
6. The app writes `start` to the engine's input pipe (TE:357-366).
7. The recording begins with the 0.3 s already held, so a word said with the key press is kept (`Capture:58-70`).
8. The engine answers `live`; the app plays "Tink" (TE:439-442). The hexagon round the pointer is shown at once, without waiting for `live` (TE:44-46, 493-501).

**While holding**
9. Audio goes to memory as 16 kHz mono floats through AVCaptureSession (`Capture:36-46, 115-135`).
10. It records the Mac's own microphone by default, so AirPods stay in full-quality mode (`InputDevice.swift:4-5, 27-34`).
11. Escape throws the recording away. C transcribes and only copies (TE:197-234).
12. Holding all four modifiers ("Hyper") switches to "send" mode, which presses Return after the paste. The app checks for this every 30 ms (TE:170-195).
13. Past 15 s, finished 15 s windows are decoded while you are still talking, checked at most every 3 s of new audio (`Transcriber:117-154`, `main:215-217`). The partial text is never shown.

**Key up**
14. The app sends `stop` first, then copies the clipboard while the engine works (TE:368-379).
15. The engine waits at least 50 ms, then until the last 150 ms are quiet, 300 ms at most (`Capture:89-99`). "Quiet" means the peak is under a tenth of the recording's peak, or near silence (`Capture:101-113`).
16. Under 0.25 s of audio returns nothing (`Transcriber:107`).
17. Quiet speech is made louder, up to 20 times. 0.25 s of silence is added at each end because the model drops words at the very edge (`Capture:138-147`, `Transcriber:102-109`).
18. **The decode is a batch run at the end**, not live streaming. Up to 15 s including the padding goes to Phonon-2, longer to v3 (`Transcriber:35, 106-114`).
19. Two text clean-ups: your word list, then removal of um and uh (`Transcriber:112-113`, `Fillers.swift`).
20. The engine sends `done` with the text **before** writing the history and WAV to disk (`main:223-226`).

**Text into the app**
21. The text goes on the clipboard, marked as temporary and private so clipboard managers skip it (TE:258-271).
22. 50 ms later the app fakes Cmd+V. This needs Accessibility permission (`AppDelegate+Actions.swift:66-81`).
    It does not type characters and does not write through the accessibility API.
23. In send mode, Return follows at 150 ms (TE:289-299).
24. At 500 ms the old clipboard is put back, unless something else changed it meanwhile (TE:272-277).

**Silence.** There is no speech detector and no automatic stop. You decide the end by letting go. The quiet check only trims the wait after that. Empty text is dropped without a message (TE:448-452).

## 2. Why it feels fast

### What the code and commits show

| Choice | Effect stated by the author | Where |
|---|---|---|
| Engine stays running, models loaded | Live in about 40 ms, 200 ms the first time, instead of after a program start | commit `5ef0c73`, README:53 |
| Microphone kept on | No start delay, plus 0.3 s from before the key | commit `cf3161f`, `Capture:7-9` |
| Tail ends on quiet | 50 to 300 ms; it was a fixed 300 ms | commit `608e1a1`, `Capture:89-91` |
| Phonon-2 with 5, 10 and 15 s sizes | Short clips do not pay for a 15 s run | commit `eabe08e`, README:27-29 |
| Long recordings decoded as you talk | 90 ms at the end for 30 or 60 s; it was 150 to 400 ms | commit `eabe08e` |
| Practice run on silence at load | Removes a 140 to 220 ms penalty on first use | `Transcriber:73` |
| Text sent before disk writes | Writing never delays the paste | `main:226` |
| Clipboard saved during the decode | A large clipboard does not add to the wait | TE:376-378, commit `5b00622` |
| Instant feedback | Hexagon in over 0.08 s, sounds preloaded, no "starting" spinner | commit `e0c003d` |

### The author's timings (M3, end of recording to text, README:33-42)

| Recording | v3 only | Now |
|---|---:|---:|
| 2.5 s | 65 ms | 17 ms |
| 4 s | 52 ms | 22 ms |
| 9 s | 91 ms | 45 to 60 ms |
| 14 s | 103 ms | 65 ms |
| 30 s | 145 to 400 ms | 90 ms |
| 60 s | 290 to 310 ms | 90 ms |

These leave out the 50 to 300 ms tail and the 50 ms paste delay.
**Our sum** for a 4 s command: 50 + 22 + 50 = about 120 ms at best, and about 370 ms if the tail runs its full length.
The app logs the real stop-to-text time (TE:470-471), but no logged results are published.

The word list adds "under 50 ms" per recording (README:73).

### Accuracy (LibriSpeech test-clean word errors, README:44-45)
v3 2.27 %, Phonon-2 2.47 %. These match FluidAudio's own benchmark; the repo has no accuracy test of its own.

### Memory
**Neither Raymarch repo gives a memory figure.** The nearest numbers are FluidAudio's:
- v3: about 47 MB peak while transcribing, on the M5 Pro page (`Documentation/ASR/Phonon25.md:32-33`)
- Speech model alone about 66 MB, with the word-list model about 130 MB, on iPhone 17 Pro (`Documentation/ASR/CustomVocabulary.md:234-240`)
- We found no figure for Phonon-2, or for both models loaded together
- These may not count everything the Neural Engine holds. FluidAudio's Cohere page shows a 26 MB footprint beside a 7.4 GB max RSS for a different model (`Cohere.md:180-182`)

### Our chip
Our test Mac is an A18 Pro with 8 GB. No decode timing for the A18 Pro turned up.
FluidAudio lists v3's load time on an iPhone 16 Pro Max, which has the same chip family: encoder 3.4 s the first time, 0.16 s after (`Documentation/Benchmarks.md:98-103`).
Phonon-2's first load is much slower: about 4 minutes on the author's Mac (README:18), about 55 s for each of three sizes on an M5 Pro (`Phonon2.md:45-46`). It happens once and is then cached.

### Our guesses (not shown by the code)
- The 0.3 s held before the key probably matters more to the feel than the decode time, because people start talking as they press.
- The instant hexagon and sound probably hide much of what delay is left.
- On our test Mac the decode should also be well under 200 ms for short commands. This needs a test.

## 3. The two programs, models and memory

- The app starts the engine as a child process and talks over pipes: plain text lines in, JSON lines out (TE:301-355, `main:174-241`).
- In: `start`, `stop`, `cancel`, `vocabulary <json>`, `fillers remove|keep`.
- Out: `models`, `ready`, `live`, `done`, `error`.
- Word list changes are sent to the running engine, so models stay loaded (TE:107).
- If the engine stops, the app notices (TE:319-330) and starts it again at the next recording (TE:359). It does not restart by itself straight away.
- The engine exits when the input pipe closes (`main:180, 240`), so quitting the app also ends it.
- Models come from Hugging Face on first use: Phonon-2 360 MB, v3 460 MB, word-list model 100 MB, only if you have words (README:15-18). Recording is refused until they are ready (TE:360, 381-388).
- **Models are never unloaded while the extension is on.** We searched the engine for unload, idle and memory-pressure handling and found none.
- Audio stays in memory: 64 KB per second, about 3.8 MB per minute (our arithmetic: 16,000 samples x 4 bytes). There is no length limit.
- Encoders run on the Neural Engine by default; GPU is an option (`Transcriber:57-64`).

## 4. What it does not do, and weaknesses

### Not there
- **Voice commands.** Text is only pasted, copied or sent with Return. Nothing reads its meaning.
  - A near miss: the launcher's own search box accepts a pasted Cmd+V (`LauncherPanel.swift:212-229`), and recording leaves the launcher open (`keep_open`, `Config+DefaultTOML.swift:607`). So speaking into the launcher, with send mode pressing Return, looks like it could run the top result. We did not test this and the author does not describe it.
- **Talking back.** See section 6.
- **iPhone.** Both packages are macOS only (`Package.swift:6` in each). FluidAudio itself supports iOS 17 and later, so the speech part could move; Phonon-2 needs iOS 18.
- **Hands-free use.** No wake word, no automatic stop.
- **Live text while speaking.**
- **Other languages by default.** Phonon-2 is English only. Setting `RAYMARCH_TRANSCRIBE_MODEL=v3` gives 25 European languages for everything (`main:41-42`). v3's list has no Hindi. There is no switch in the app's settings.
  - Side effect: with the default, a non-English clip under 15 s goes to an English model, and a longer one goes to v3.

### Weaknesses seen in the code
- **Microphone always on by default.** macOS shows the microphone indicator all the time (`Capture:9`).
- **Plain-text history, and the last recording kept as audio.** `~/.local/share/raymarch-transcribe/history.jsonl` and `last.wav` (`main:137-151`, `History.swift:12-21`). We found no setting to turn either off.
- **A failed decode or a crash loses the recording**, because audio is saved only after success (`main:222-227`).
- **Pastes into whatever is in front** when the text arrives; it does not remember where you started.
- **Private clipboard contents are put back.** The app has a safe helper that refuses to restore them (`ClipboardPrivacy.swift:10-11`), but dictation uses its own copy routine without that check (TE:281-287).
- **Engine repo has no tests.** Its README also names a command, `transcribe:toggle`, that the app does not have (README:105, TE:132-138).

### Weaknesses we infer
- An app slower than about 450 ms to read the clipboard would get the old contents (TE:272-277).
- If the record key includes modifiers and you still hold one, Cmd+V could turn into another shortcut. The author fixed this for `paste_last` (commit `61ae7aa`, TE:250-254), but `record` has no such wait.
- In a noisy room the quiet check may never pass, so the tail always takes 300 ms.
- After the Mac sleeps, the held 0.3 s could be sound from before the sleep (`Capture:58-69`).

## 5. Licences

| Part | Licence | What we can do |
|---|---|---|
| raymarch | MIT (`LICENSE`) | Copy and change the code, also in a paid product. Keep the copyright notice. |
| raymarch-transcribe | **None.** No licence file; GitHub also reports none | Do not copy its code. Rebuild the ideas ourselves, or ask the author to add a licence. |
| FluidAudio | Apache 2.0 | Use it, also in a paid product. Keep the licence and notices; see its `ThirdPartyLicenses` folder. |
| Parakeet TDT 0.6B v3 and its Core ML build | CC BY 4.0 | Commercial use allowed with credit to NVIDIA and a note of changes. |
| Phonon-2 and its Core ML build | CC BY 4.0 | Same, with credit to Fermion Research and NVIDIA. |
| Parakeet CTC 110M Core ML build (word list) | CC BY 4.0 | Same. |

Licences checked on GitHub and Hugging Face on 24 Dec 2026. This is a reading of the labels, not legal advice.

Check before selling anything with Phonon-2: its `NOTICE` says the training audio includes CHiME-6 (CC BY-SA 4.0) and SPGISpeech ("under Kensho's public terms"). We did not read those terms. Plain Parakeet v3 avoids this question.

The whole engine is about 1,100 lines of Swift, and FluidAudio does the recognition, so writing our own is realistic.

## 6. Does it speak aloud?

**No.**
- A search of the app for Apple's speech classes (`AVSpeech`, `NSSpeech`, `SpeechSynth`) found nothing. The only audio playback is short system sounds through `NSSound` (TE:503-510).
- The engine uses only FluidAudio's speech recognition parts.
- The one trace is an example in the docs of a **user-written** command that runs macOS's own `say` (`docs/reference.md:52-59`, commented out at `Config+DefaultTOML.swift:632-638`). It is not built in.

## Useful for our own tool (FluidAudio parts Raymarch does not use)

- **Talking back:** Kokoro, 79.8 ms to make 3.35 s of English speech, one run on an M5 Pro (`Documentation/TTS/Benchmarks.md`, "Live demo"). Its Core ML build is Apache 2.0. But it peaked at 881 MB on that Mac, too much for 8 GB. See [speech engines](speech-engines.md) for lighter choices.
- **Hands-free stop:** Parakeet EOU, a small streaming model that detects the end of an utterance (`Documentation/Models.md:35`). It uses NVIDIA's Open Model License, not CC BY.
- **First test to run here:** v3 and Phonon-2 decode time and memory on an A18 Pro, with 2 to 5 s commands.
