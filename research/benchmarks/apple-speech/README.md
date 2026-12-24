# Apple speech speed test

Times Apple's on-device SpeechTranscriber on short WAV clips, fed in at real speed. It reports when the first words appear and how long after the clip ends the final text arrives. Needs macOS 26 or later.

Results from 24 Dec 2026 are in [speech engines](../../speech/speech-engines.md).

```sh
swiftc -O stt.swift -o stt
./stt en_IN fast clip.wav
```
Modes: `fast` (quickest first words), `vol` (live text), `dict` (short dictation preset), or anything else for final text only. Clips must be 16 kHz mono WAV.

No clips are included. The speed clips were made with Apple's built-in voices. The accuracy clips came from the public [Monsoon en-IN set](https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN) (CC BY 4.0).
