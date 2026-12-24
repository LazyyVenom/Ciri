# "A 56B model on an Apple Watch": how it works and what to copy

Checked 24 Dec 2026. Subject: [Loyal Pack of Pups](https://huggingface.co/LoyalAI/Pack-of-Pups) and [this post](https://x.com/0xSigil/status/2134169202420523330). We read the public model files; Loyal's own page and X blocked us, so those parts come from search extracts and [a third-party write-up](https://xerj.org/science/loyal-pack-of-pups).

## Short version
It looks real, but the post leaves out the speed: **about 0.47 tokens a second on the watch**, by Loyal's own figure. A 100-word answer (about 130 tokens) would take over 4 minutes. We found no independent test.

## How it fits
1. **Most of the model sits idle.** Each of 40 layers has 256 small experts. Each token uses 8 of them plus one shared one, about 3B of 35B parameters.
2. **The weights are crushed.** Expert weights are stored as -1, 0 or +1 plus scaling. From the file sizes that is about 2.2 bits per weight, so 64.4 GB of experts becomes 8.7 GB.
3. **Storage stands in for memory.** About 2.9 GB is always needed. Each token also needs about 270 MB of experts, read from storage. Together that is 3.2 GB, close to the advertised 3.4 GB.
4. **The "56B" includes a lookup table.** 20.5B of it is Engram, which can stay on storage.

## Speed depends on how much is in memory

| Where | Memory | Writing speed | Source |
|---|---|---|---|
| M5 Max, everything loaded | 15.7 GB | 108 tokens/s | Loyal, via write-up |
| M5 Max, experts read from storage | 3.4 GB | 14 tokens/s | Loyal, via write-up |
| MacBook Air M5 16 GB, low-memory mode | about 3 GB | 4–8 tokens/s | [Independent port](https://huggingface.co/mehmetmilly/Pack-of-Pups-Mac-GGUF) |
| Apple Watch Ultra 4 | [4 GB in the whole watch](https://www.macrumors.com/2026/09/10/apple-watch-series-12-ultra-4-increased-ram/) (reported) | 0.47 tokens/s | Loyal, via search extract and write-up |

On the watch, Loyal says most of the shared weights are read from storage too, so the 3.4 GB mode and the watch demo are not the same setup.

"96% of performance kept" covers three agent tests. Across all seven published tests it is 92%, and 77% on following new instructions.

## What it means for us
- **Don't copy the technique.** It trades speed for size. A 25-token command would take about 53 seconds on the watch; Needle takes about 0.08 seconds on a Mac.
- **Copy the principle.** Only wake the big model when it is needed: a tiny model for clear commands, a larger local one for unsure ones.
- **Copy the demo.** One surprising sentence plus something you can hold up to a camera. Publish the speed with it.
