# Tiny models that turn a sentence into an action

Checked 24 Dec 2026. Numbers are the maker's own unless marked otherwise. Our own test is in [../benchmarks/needle-3](../benchmarks/needle-3/README.md).

## Short version
- A tiny, fast, local tool-calling model already exists and is free: **Needle 3** (8 to 29 MB, Apache 2.0). We don't need to train one from scratch.
- Size and speed are solved. **Understanding messy or indirect speech without doing the wrong thing is not.**

## The options

| Model | Size | Speed | Accuracy | Licence |
|---|---|---|---|---|
| [Needle 3](https://cactuscompute.com/needle) (Cactus) | 8–29 MB, 29M–121M parameters | 400–4,000 tokens/s writing on a Raspberry Pi 5 | [86.0% on Mobile Actions](https://news.ycombinator.com/item?id=49748553), largest version | Apache 2.0 |
| [FunctionGemma 270M](https://ai.google.dev/gemma/docs/functiongemma/model_card) (Google) | 288 MB, 551 MB peak memory | 0.3 s to first token, 126 tokens/s, Samsung S25 Ultra CPU | 58% on Mobile Actions as shipped, 85% after fine-tuning | Gemma terms |
| Apple's on-device model | Built into macOS and iOS | Not measured by us | [57.6% on Mobile Actions](https://news.ycombinator.com/item?id=49748553), as reported by Cactus | Free to call from apps |

Needle has moved quickly: version 1 in May 2026, version 2 in August, version 3 in September. The same company also has [Whistle](https://cactuscompute.com/blog/whistle), a 16.9 MB speech-to-text model covering seven European languages.

## What users report
All from the [Needle 3 launch thread](https://news.ycombinator.com/item?id=49748553) and the [Needle 2 thread](https://news.ycombinator.com/item?id=49246804).
- Plain requests work. Indirect ones often fail: "My car crashed I need help" started music, at full confidence.
- It gets confused above about 10 tools, according to one user.
- One developer fine-tuned both on the same 230 examples: FunctionGemma got 85.2% of calls exactly right, Needle 3 got 20.4%. One person's result, but a warning that fine-tuning may not rescue the smallest models.

## Setting Needle up properly
From [Cactus's guide](https://cactuscompute.com/blog/designing-tools-for-needle). Our first test ignored these rules and scored worse for it.
1. One narrow tool per action. `skip_song()`, not `control_music(action)`.
2. Name tools and options with words people say.
3. Put the format in each argument's description, e.g. "clock time, e.g. 6:30 am".
4. Add trigger patterns for common phrasings, but make them match the whole sentence. A trigger forces a call, so loose ones cause wrong actions: "cancel my seven am alarm" matches a pattern that looks for "alarm". See [understanding messy commands](understanding-messy-commands.md).
5. General instructions ("you are a Mac assistant") do not steer it. Only facts such as the date belong there.
6. Every answer has a confidence score. Use it to decide between acting, asking and handing over to a larger model.

It sends anonymous usage counts by default. Turn that off with `CACTUS_TELEMETRY=0`.
