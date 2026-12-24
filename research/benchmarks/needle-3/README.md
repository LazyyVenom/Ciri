# Needle 3 on Siri-style requests

Measured 24 Dec 2026 on a Mac with an A18 Pro and 8 GB, macOS 27.0. Model: Needle 3 as shipped, `cactus-compute` 4.4.1, no fine-tuning. Input was typed text, not speech.

## Results

| Type of request | First setup (14 broad tools) | Recommended setup (25 narrow tools + patterns) |
|---|---|---|
| Plain, first set ("set a timer for 10 minutes") | 11/16 | **16/16** |
| Plain, 30 new phrases | 28/30 | **30/30** |
| Casual, first set ("crank it up") | 10/16 | 10/16 |
| Indirect, first set ("this screen is burning my eyes") | 2/12 | not run |
| Indirect, 12 new phrases ("it's too quiet") | 2/12 | 5/12 |
| Should do nothing, first set ("order me a pizza") | 8/12 | not run |
| Should do nothing, 10 new phrases | 7/10 | 6/10 |

| | First setup | Recommended setup |
|---|---|---|
| Median time per request | 75 ms | 84 ms |
| Peak memory reported by the engine | 191 MB | 146 MB |

## Read this first
These phrases were written by the same person who wrote the patterns. When we checked the same patterns against 2,974 commands written by other people, they were right on only 47% of the requests our tools cover, and would have fired wrongly on 6.8% of all commands. That check covers the patterns alone, not Needle with them. Details: [command matching](../command-matching/README.md).

## What we learned
- **Setup matters a lot.** The first setup broke [Cactus's own guide](https://cactuscompute.com/blog/designing-tools-for-needle) by lumping actions together, such as one tool for Wi-Fi, Bluetooth and dark mode.
- **The patterns finish the job on plain requests.** Narrow tools alone got 41 of 46. Adding patterns got 46 of 46.
- **Messy speech is still weak.** "Crank it up" turned the volume down.
- **It acts when it shouldn't.** With the recommended setup it did the wrong thing on 9 of the 52 new phrases. "I think I left the stove on" turned Bluetooth on.
- **Its confidence score helps.** 8 of those 9 wrong actions scored below 0.7. Some correct ones do too, so a cut-off alone costs you good answers.
- **Fewer tools helped a little.** The first setup cut to 8 tools got 27 of 41, with indirect requests still at 2 of 8.

## How far to trust this
- One person wrote the phrases, the tools and the patterns. Real users will score lower.
- The sets are small. One phrase moves a score by 3 to 10 points.
- The patterns were written after seeing the first set's mistakes. The 52 new phrases were written before running the recommended setup, but by the same person.
- **Scores move between runs.** We ran the first setup again two hours later, with the same phrases and code. The Mac was busier.

| First setup | First run | Second run |
|---|---|---|
| Plain | 11/16 | 12/16 |
| Casual | 10/16 | 8/16 |
| Indirect | 2/12 | 2/12 |
| Should do nothing | 8/12 | 8/12 |
| Cut to 8 tools, all types | 27/41 | 24/41 |

  One likely reason is that Needle adds the current time to every request. "Get me up at quarter to seven" became 18:45 when asked at 6 pm. We haven't confirmed that this explains every change.
- The recommended setup has not been run a second time yet.

## Run it
```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export CACTUS_TELEMETRY=0
.venv/bin/python run_first_setup.py
.venv/bin/python run_eight_tools.py
.venv/bin/python run_recommended_setup.py guide+rules   # or: old, guide
.venv/bin/python run_recommended_on_first_phrases.py
.venv/bin/python run_file_actions.py   # file jobs, see ../../ideas/file-jobs.md
```
The first run downloads about 35 MB.

`apple-model/` holds the same first-set test for Apple's on-device model. It has never produced a score: the model wasn't ready on our Mac. To try it, run `dump_phrases.py`, build with `swiftc -O -parse-as-library apple.swift -o apple`, run `./apple`, then run `grade.py`, all from inside that folder. The Python scripts need `cactus-compute` installed.
