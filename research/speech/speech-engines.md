# Local speech engines for a voice tool (24 Dec 2026)

Target: 8 GB A18 Pro Mac on macOS 27.0, plus recent iPhones.

How to read the labels
- **[Here]** measured by us on the target Mac.
- **[Independent]** measured by someone who does not make that model.
- **[Maker]** claimed by the model maker or by the team that converted it (FluidAudio counts as this).
- "Error" is word error rate, lower is better. Scores from different tables or scorers cannot be compared.

## Short answer

1. **Build v1 on Apple SpeechTranscriber, locale en-IN, for both commands and dictation.** Nothing to download, it ran here, and one engine covers both jobs.
2. **If about 0.17 s after you stop feels slow, use Phonon-2 through FluidAudio for commands.** Its text arrives about 0.02 s after the end on an M3.
3. **If dictation accuracy matters more than size, use Parakeet Ultra.** It is the most accurate of the Parakeet family that FluidAudio recommends, but we have not measured it.
4. **Hindi is not solved by Apple or Parakeet.** Nemotron 3.5 streaming is the best permissive small choice found.
5. **Speech output: Apple's built-in voice first, Phonon 31M later for a nicer voice.** Keep replies on screen by default.

Name clash: **Phonon-2** (Fermion Research) turns speech into text. **Phonon 31M** (Gradium) turns text into speech. They are unrelated.

## Raymarch has no text-to-speech

Full notes: [how Raymarch does fast dictation](raymarch-dictation.md).

Raymarch's fast voice feature is push-to-talk speech-to-text. A search of its source found no text-to-speech code.
- Tool: https://github.com/SylvanFranklin/raymarch-transcribe
- Up to 15 s it uses Phonon-2. Longer recordings use Parakeet TDT v3, which transcribes complete 15 s windows while you talk.
- Why it is fast: models stay loaded, it warms them on silence, short clips use a short 5 s encoder, and it runs on the Neural Engine.
- Its author's timings on an M3, from end of recording to text:

| Clip | Parakeet v3 only | Current (Phonon-2 up to 15 s) |
|---|---:|---:|
| 2.5 s | 65 ms | 17 ms |
| 4 s | 52 ms | 22 ms |
| 9 s | 91 ms | 45 to 60 ms |
| 30 s | 145 to 400 ms | 90 ms |

The author did not make the models, so this is close to independent, but it is one developer's own app on one M3.

## Our tests [Here]

A18 Pro, 8 GB, macOS 27.0, other apps open, 22 to 27% memory free. No model was downloaded.

### Apple SpeechTranscriber, en-IN
- `supportedLocales` lists 45 locales, including **en-IN, hi-IN and mul-IN**. We found no Apple document explaining mul-IN.
- en-IN is already installed. hi-IN and mul-IN are not, so we did not test them.
- `AssetInventory.status` returned "supported", not "installed", for en-IN, yet transcription still worked.

Speed: 10 command clips, 1.5 to 3.3 s, made with Apple's Rishi and Aman voices, fed in real time in 100 ms pieces. Three passes per mode, 30 runs each.

| Mode | First words appear | Final result after clip end (medians by batch) | Full range |
|---|---:|---:|---:|
| `volatileResults` | around the end of the clip | 169 and 194 ms | 91 to 318 ms |
| `volatileResults` + `fastResults` | about 1.15 s after start | 192 and 164 ms | 118 to 546 ms |

- The displayed text already matched the final text about 68 ms after the end in `volatileResults` mode. A later single run was slower: 512 ms to final.
- `fastResults` adds words in steps of about 1 s. Its text matched the final between 0.27 s before and 0.22 s after the clip end.
- A 21 s dictation clip was final 262 ms after the end, with one wrong word ("idea" became "IDR").
- `fastResults` once heard "groceries" as "gross eyes". The slower mode got that clip right.
- First run after idle: 0.4 to 0.8 s of extra preparation. Keep the model loaded.
- Memory: about 6 MB in the app, plus about 84 MB resident in Apple's speech service. Neural Engine memory may not be counted.
- Limits: synthetic voices, no microphone delay, one machine.
- Test code: [../benchmarks/apple-speech](../benchmarks/apple-speech/README.md).

Accuracy: 160 clips (26 min, 3,872 words) of real Indian English from the public Monsoon en-IN set, scored with the Open ASR Leaderboard's English text normaliser.

| Mode | Error | 95% range |
|---|---:|---:|
| Default | **5.0%** | 4.1 to 6.0% |
| `fastResults` | 5.5% | 4.6 to 6.5% |

This is a sample of 160 of 2,102 clips. The leaderboard numbers below use the full set, so compare only roughly. The two modes are not clearly different.
The audio was deleted after scoring.

### Apple built-in voices (AVSpeechSynthesizer, written to memory, silent)

| Voice | First audio, first call | First audio, later calls | Length of the spoken reply |
|---|---:|---:|---:|
| Rishi, en-IN | 2,768 ms | 10 to 15 ms | 3.2 s |
| Samantha, en-US | 1,092 ms | 24 to 158 ms | 2.6 s |
| Lekha, hi-IN | 448 ms | 13 to 34 ms | 2.7 s |

English reply: "Done. Your timer is set for ten minutes." No enhanced or premium voices are installed, so quality is the basic level.

## Indian English and Hindi accuracy [Independent]

Open ASR Leaderboard, read live on 24 Dec 2026: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
Monsoon background (thousands of Indian speakers, own phones, unscripted): https://huggingface.co/blog/open-asr-leaderboard-global-south
These runs use the original models on servers, not the Core ML versions.

| Model | Indian English error | Hindi error (spelling-tolerant) |
|---|---:|---:|
| Cohere Transcribe 2.0 Nano | 2.85% | not supported |
| Parakeet Ultra | 3.87% | not supported |
| Parakeet TDT v2 (English) | 3.89% | not supported |
| Whisper large-v3 | 3.95% | 29.86% |
| Parakeet TDT v3 | 4.14% | not supported |
| Phonon-2.5 English | 4.47% | not supported |
| Nemotron streaming, English | 4.44% | not supported |
| Whisper large-v3 turbo | 4.77% | 41.55% |
| Nemotron 3.5 streaming, multilingual | 7.30% | 14.18% |
| TinyASR | 12.0% | 13.3% |

Phonon-2 itself is not in this table; only 2.5 is.
Apple is not on the leaderboard. TinyASR's author measured Apple Speech at 26.1% error on Hindi FLEURS against 10.4% for TinyASR. That author has a competing model. https://huggingface.co/TelegramMessenger/TinyASR

## Speech-to-text comparison

| Engine | Download | Memory | Delay | Partial text | Languages | Licence | Swift, Mac, iPhone |
|---|---|---|---|---|---|---|---|
| Apple SpeechTranscriber | 0 here (en-IN installed) | 84 MB service [Here] | about 170 to 190 ms to final [Here] | Yes, about every 1 s in fast mode [Here] | 45 locales, incl. en-IN, hi-IN | Part of the OS | Native, macOS 26+, iOS 26+ |
| Phonon-2 | 360 MB | Not found | 17 to 22 ms for 2.5 to 4 s, M3 (Raymarch author) | Not built in | English | CC-BY-4.0 | FluidAudio, macOS 15+, iOS 18+ |
| Parakeet TDT v3 | about 480 MB | Claims conflict, see below | 52 to 65 ms for 2.5 to 4 s, M3 (Raymarch author) | Sliding window only | 25 European, no Hindi | CC-BY-4.0 | FluidAudio, macOS 14+, iOS 17+ |
| Parakeet Ultra | about 630 MB | Not found | Not measured on short clips. Throughput within 1 to 4% of v3 [Maker] | Sliding window only | Same 25 | CC-BY-4.0 | FluidAudio, macOS 14+, iOS 17+ |
| Parakeet EOU 120M | up to about 450 MB per chunk size (repo folder) | Not found | 160 or 320 ms chunks | Yes, plus end-of-speech detection | English | NVIDIA Open Model | FluidAudio |
| Nemotron streaming 0.6B, English | about 600 MB | iOS: 1.4 GB on the Neural Engine, 140 MB on CPU [Maker] | 560, 1,120 or 2,240 ms chunks | Yes | English | NVIDIA Open Model | FluidAudio |
| Nemotron 3.5 streaming 0.6B | about 565 MB encoder | Not found | 560 ms and up in FluidAudio | Yes | 40 locales incl. Hindi | OpenMDW-1.1 | FluidAudio; it has published no Hindi score |
| Cohere Transcribe 2.0 Nano | at least about 420 MB (345 encoder + 72 decoder) | about 425 MB, M5 Pro [Maker] | about 0.2 s per 35 s window, M5 Pro [Maker] | No | 14, no Hindi | Apache-2.0 | FluidAudio; slower on an iPhone 12 mini |
| Cactus Whistle | 16.9 MB | Not published | First token 5.9 ms on a 5 s clip, M4 Pro CPU [Maker] | Not described | 7 European, no Hindi | Apache-2.0 | iOS library and header, no Swift wrapper found |
| Moonshine streaming | Not found | Not found | Tiny 18, Small 38, Medium 59 ms on a MacBook Pro; Small 95 ms on an A16 iPad [Maker] | Yes | English plus 9 more, no Hindi | MIT (some older models non-commercial) | Swift, Mac, iPhone |
| Whisper large-v3 | Not checked | Not found | 11,286 ms on a MacBook Pro (Moonshine's test) | Not designed for it | about 100 | Open | Several Swift ports |
| Whisper Small | Not checked | Not found | 1,940 ms on a MacBook Pro (Moonshine's test) | Not designed for it | about 100 | Open | Several Swift ports |
| TinyASR | 30 to 38 MB per pack | about 46 MB [Maker] | about 120x real time, M5 Pro [Maker] | Yes | 75 incl. Hindi | **GPL-3.0**, a problem for a closed app | C library, no Swift wrapper found |

Clean read English (LibriSpeech test-clean)
- FluidAudio tests, M5 Pro: Ultra 2.13%, v3 2.27%, Phonon-2 2.47%. [Maker]
- FluidAudio 60-minute call test: Ultra 13.5%, v3 16.5%, Phonon-2 16.7 to 17.2%. [Maker]
- Apple 2.12% against Whisper Small 3.74%, M2 Pro (Inscribe, reported second-hand). [Independent]
- Parakeet EOU: 4.88% with 320 ms chunks, 8.23% with 160 ms chunks, M2. [Maker]
- Nemotron streaming English: 2.71% with 560 ms chunks. [Maker]

Parakeet memory claims
- About 66 MB, from a dictation app's blog, no chip or method given: https://macparakeet-website.pages.dev/blog/whisper-to-parakeet-neural-engine
- About 800 MB peak, from the FluidAudio card for the older v2 model, no device given: https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v2-coreml
- Measure this on the 8 GB Mac before shipping.

Setup cost: Phonon-2's first load takes about 4 minutes per Raymarch, about 3 minutes on an M5 Pro per FluidAudio. It happens once. Show progress.
Apple's newest AI dictation was reported to need 12 GB of memory (a Hacker News comment, not checked), so do not plan on it here. SpeechTranscriber works on 8 GB.

## Can a command be prepared before the person finishes?

Partly.
- Apple `fastResults`: first words at about 1.15 s, then updates about every second. Good for warming up the likely app or tool. For a 2 to 3 s command, the complete text usually lands around the end.
- Parakeet EOU: updates every 160 or 320 ms and detects the end of speech, but makes about twice as many errors as the larger models.
- Nemotron streaming: updates every 560 ms with better accuracy.
- **Untested idea:** rerun Phonon-2 on the whole growing clip every 250 ms. At about 20 ms per run on an M3 there is time for it, and each guess would have full accuracy. Try this first if Phonon-2 is adopted.
- Rule: use partial text only to prepare (load the tool, look up the contact). Run the action only on the final text. "Turn the volume down to thirty" can become "thirty percent" or "thirty-five".

Push-to-talk also helps: releasing the key marks the end, so no silence wait is needed.

## Text-to-speech comparison

| Engine | Download | Memory | First audio | Streams | Languages | Licence | Swift, Mac, iPhone |
|---|---|---|---|---|---|---|---|
| Apple built-in | 0 | Not measured | 10 to 34 ms warm for Rishi and Lekha; 0.4 to 2.8 s first call [Here] | Yes | Many incl. en-IN and Hindi | Part of the OS | Native |
| Phonon 31M (Gradium) | 64 MB (q8) | Not published | 6.9 ms, M5 MacBook Air CPU [Maker]; about 20 ms, M5 Pro via FluidAudio [Maker] | Yes | English (US, UK voices) | Apache-2.0 | FluidAudio, macOS 15+, iOS 18+ |
| Paradee-8M (beta) | 11 MB plus word files | Not published | 51 to 55 ms for a whole phrase, M5 Pro CPU [Maker] | No, sentence by sentence | English, **Hindi**, French, Spanish | Apache-2.0 | FluidAudio |
| Supertonic-3 | about 100 MB (int4), 398 MB full | 197 MB peak, M5 Pro [Maker] | 81 ms for a whole phrase, M5 Pro [Maker] | No | 31 incl. Hindi | OpenRAIL, with use limits | FluidAudio |
| Pocket TTS | about 550 to 770 MB | 761 MB peak, M5 Pro [Maker] | 26 ms, M5 Pro [Maker] | Yes | 6 European | CC-BY-4.0 on the model card; FluidAudio's table says "research" | FluidAudio |
| Kokoro 82M | about 330 MB | 881 MB peak, M5 Pro [Maker] | 241 ms for a whole phrase, M5 Pro [Maker]; newer v3 about 50 ms on selected inputs | No | 9 in FluidAudio's README, incl. Hindi; its model page lists only English, Japanese, Mandarin, Spanish and French | Apache-2.0 | FluidAudio |
| KittenTTS 2 Pico | 4 to 8 MB per language | 40 to 50 MB peak [Maker] | Not published | Only between chunks | 8 incl. Hindi | Apache-2.0 on the Pico card; the main page says a community licence for v2 models | No Swift package found; FluidAudio dropped Kitten |

Gradium's own test puts Kokoro at 517 ms and Phonon 31M at 6.9 ms on the same M5 MacBook Air. [Maker]
An independent CPU test (Intel server) found Supertonic-3 roughly 3 to 5 times faster than Kokoro. It did not test Phonon. https://github.com/gauravvij/kokoro-tts-vs-supertonic-3-tts

### When speaking back makes the tool slower

- A short confirmation took about 3 s to play here. The transcription took about 0.2 s. Speaking every reply would make sound the slowest step.
- People read silently at about 238 words a minute, against about 183 when reading aloud (Brysbaert, 2019). For lists, numbers, links and code, the gap is worse because you cannot skim.
- An open microphone can hear the reply, so you need echo removal or a muted microphone.
- Speak when eyes are busy: driving, cooking, phone in a pocket, timers going off, or reading selected text aloud on request.
- Otherwise show the result and play a short sound. Always let a key press or new speech stop the voice at once.

## What is still unknown

- We did not run Parakeet, Phonon-2 or Ultra, so their speed and memory here are unknown. Published memory figures disagree by about ten times.
- No iPhone was tested, and we found no independent iPhone delay for short clips.
- Apple Hindi and mul-IN were not tested. Mixed Hindi and English was not tested on anything.
- Speed tests used synthetic voices. A real microphone adds its own delay.
- Voice quality was not judged by ear.

Next test: install Phonon-2 on an 8 GB Mac, then record 30 real commands and compare it with Apple on delay, errors and memory.

## Sources

- FluidAudio benchmarks: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/Benchmarks.md
- FluidAudio model list: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/Models.md
- Phonon-2: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/ASR/Phonon2.md
- Parakeet Ultra: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/ASR/ParakeetUltra.md
- Nemotron streaming: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/ASR/Nemotron.md
- Nemotron 3.5 card (Hindi): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Cohere Nano in FluidAudio: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/ASR/Cohere.md
- Parakeet v3 card: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Whistle: https://cactuscompute.com/blog/whistle
- Moonshine speed and accuracy: https://moonshine-voice.readthedocs.io/en/latest/moonshine-vs-whisper/
- Moonshine licence and languages: https://github.com/moonshine-ai/moonshine
- Inscribe's Apple test, second-hand: https://www.gigazine.net/gsc_news/en/20260714-apple-speech-analyzer-benchmark/
- Hacker News thread on it: https://news.ycombinator.com/item?id=48894752
- FluidAudio text-to-speech benchmarks: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/TTS/Benchmarks.md
- Phonon 31M: https://gradium.ai/blog/release-phonon-open-weight
- Phonon 31M and Pocket TTS in FluidAudio: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/TTS/PocketTTS.md
- Paradee: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/TTS/Paradee.md
- KittenTTS: https://github.com/KittenML/KittenTTS and https://huggingface.co/KittenML/kitten-tts-2-pico
- Reading speed (quotes the Brysbaert paper): https://new-savanna.blogspot.com/2019/08/how-fast-do-we-read.html
- Monsoon en-IN data (CC-BY-4.0): https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN
