# From a messy sentence to the right action, fast, on an 8 GB Mac
24 Dec 2026. Labels: **[M]** measured by us on 24 Dec 2026, **[P]** published by someone else, **[E]** our estimate.
No models were downloaded or run. The only thing run was plain Python on a public text dataset (1.3 MB, one low-priority core).

## Short answer
1. Use a small "meaning" model (EmbeddingGemma 2, text only, 270M) with a light classifier on top. Put strict whole-sentence patterns in front of it and "did you mean A, B or C?" behind it. Do not start by fine-tuning a bigger model.
2. The trigger patterns we have now are the biggest source of wrong actions. On 2,974 real commands they did the wrong thing 201 times (6.8%) **[M]**.
3. "Do nothing" has to be trained as an answer, using many examples of near misses. A confidence number alone did not work for Needle, and it did not work for Apple's model either.
4. A second, larger model is a poor fit for 8 GB. Ask the person instead; it costs no memory and every answer becomes a training example.
5. Nobody we found publishes a wrong-action rate for this. Plenty have built the product.

## 0. What we tested today [M]
Scripts and data: [../benchmarks/command-matching](../benchmarks/command-matching/README.md).
Data: MASSIVE test split, commands written by crowd workers, 2,974 rows. 644 rows ask for something our tools cover (alarm, reminder/event, volume up/down/set/mute, play music, weather). The other 2,330 ask for something else.

| Setup | Right, of 644 | Wrong actions, of 2,974 |
|---|---|---|
| Our trigger patterns from the Needle benchmark, alone | 304 (47%) | 201 (6.8%) |
| Same patterns plus a short veto list | 298 (46%) | 80 (2.7%) |
| Word-count classifier, act only at 0.9 or above | 436 (68%) | 11 (0.37%) |
| Same, act at 0.7 or above | 516 (80%) | 26 (0.87%) |
| Same classifier trained on Hindi, 0.9 | 386 (60%) | 6 (0.20%) |

- 72 of the 201 pattern mistakes are the reverse or a question: "cancel my seven am alarm" fires set_alarm, "delete events from calendar" fires add_calendar_event, "is my alarm set for tomorrow morning" fires set_alarm.
- This matters more than it looks, because Cactus documents that a trigger **forces** a call, even below its confidence floor, unless its engine sees a negation. https://github.com/cactus-compute/cactus/blob/main/llms.txt
- The word-count classifier has no neural network. It takes 0.3 to 1.5 ms per phrase and trained in about 45 seconds.
- On our own hand-written phrases, at 0.9, it got 4 of 9 indirect ones right with none wrong, and fired on 0 of 22 "do nothing" phrases.

Limits, so nobody over-reads this:
- Tool choice only. Arguments (time, contact, song) were not scored.
- We tested the patterns, not Needle with patterns. Needle's own engine may block some of the 201, and may rescue some of the misses.
- The classifier was trained on the same crowd's writing as the test, which flatters it. The patterns never had that help.
- Some "wrong" pattern hits are arguable ("open harry potter audiobook" opening an app). MASSIVE's labels also contain mistakes.
- It knows only 8 actions, so "do nothing" is easier for it than for a 25-tool setup.
- We had seen some test misfires before writing the veto list. On the training split the same list gives 47% right and 3.4% wrong.

What our earlier small test can support (95% range): 30/30 means "88% or better", 5/12 means "15 to 72%", 6/10 means "26 to 88%".

## 1. Options for the understanding step

| Option | Accuracy evidence | Delay | Memory | Verdict |
|---|---|---|---|---|
| Whole-sentence patterns | Precise but narrow. Ours: 47% / 6.8% wrong [M] | under 1 ms [E]; Boulito says under 3 ms [P] | none | First step only |
| Nearest match to example phrases | 64% with 5 examples per intent on CLINC150, small MiniLM model [P1] | about 10 to 30 ms | 100 to 250 MB | Use for remembering the user's own phrases |
| Meaning model + light classifier | EmbeddingGemma 2: 88.3% English, 76.1% Hindi on MASSIVE's 60 intents, from 8 examples each [P2]. MiniLM: 66.9% and 17.7% | 9.5 ms GPU, 31.3 ms CPU on an M5 MacBook Pro [P3] | 165 to 233 MB [P3] | **Pick this** |
| Fine-tuned small encoder | 96.0% on 150 known intents, but catches only 58% of out-of-scope requests [P1] | 2.4 ms [P1] | few hundred MB [E] | Good later step |
| FunctionGemma 270M, fine-tuned | 58% before, 85% after tuning on Mobile Actions [P4] | 0.3 s to the first word on a Galaxy S25 Ultra processor [P4]; about 0.55 s for a full call [E from its table] | 551 MB [P4] | Slower and less accurate than the pick |
| Needle 3 | 86.0% on Mobile Actions, maker's own [P5]; ours 30/30, 5/12, 6/10 | 84 ms [M, earlier] | 146 MB [M, earlier] | Keep for filling in arguments |
| Jeff 0.8B (picks from a list) | On voice commands for unseen app screens: 23.8% untuned, 97.0% tuned. "None of these": 89.6% [P6] | 28 ms on an M4 Max [P6]; 74 ms in its docs on an unnamed Mac [P7] | 1.7 GB of weights [P6] | Too big to keep loaded here |
| Kev 0.8B (same idea) | Could safely automate only 14% of decisions on new sources at a 5% error limit, against 70% for the hosted Jev [P8] | 149 ms new text, 28 ms cached, on an M5 [P8] | 1.5 GB weights, 2.7 GB peak at 8,192 tokens [P9] | Same |
| Local 2 to 4B model | Llama 8B tuned: 89.8% intent on MASSIVE English, a small BERT 83.8% [P10] | 2B about 29 tokens (word pieces) a second, 4B about 17, on this Mac model (MacBook Neo) (the site estimates these) [P11] | 1.9 GB and 3.4 GB [P11] | Too slow and too big |
| Apple's on-device model | One hobby test, 32 phrases: 71 to 78% raw [P12]. A Vietnamese app: 93% right tool, 63% right facts, 7.2 s [P13] | 0.66 s median; 2.6 to 2.9 s cold on the older beta model [P12] | Held by macOS, not our app [P14] | Optional second opinion |

Why the meaning model wins for 30 to 100 fixed actions:
- It understands wording it has not seen, which word counts and patterns cannot do.
- The actions live in the classifier, not in a prompt, so going from 30 to 100 actions adds almost no delay. Needle, Kev and Jeff read the action list with every request. On a Mac, Jeff does a full pass each time and caches nothing [P7]. Needle's docs say to keep the toolset small.
- Adding or fixing an action means refitting a small layer on the Mac itself, not renting a GPU.
- Apache 2.0 licence, 165 MB download, over 100 languages.
- Doubt: the 88.3% comes from a public benchmark the model may have seen in training. The 4-bit version may score lower. Hindi is 12 points behind.

**Messy phrasing is a data problem.** A small T5 model tracking requests fell from 51% on direct wording to 13% on indirect wording [P15]. Models improved a lot when trained on such phrases:
- Jeff's voice adapter: 23.8% to 97.0% [P6].
- Octopus v2: 98.1% with 100 examples per action, 99.5% with 1,000, using as many impossible requests as possible ones [P16].
- TinyAgent, on a Mac with 16 functions: a small DeBERTa classifier found the right tools 99.8% of the time, trained from about 80,000 generated examples costing about $500 [P17].

**"Do nothing" is also a data problem.** Adding near-miss examples lifted a BERT model's ability to spot them on every dataset tried, for example 0.81 to 0.996 on Banking77 (1.0 is perfect) [P18]. Even the tuned Jeff model's commonest mistake is picking something when the answer was "none of these" [P6], the same fault we have.

**Warning on test scores.** A tuned Qwen 0.5B scored 98.8% on generated smart-home phrases and 84.0% on 81 phrases from real people [P19]. Test on people, not on our own generator.

**Arguments are the harder half.** On MASSIVE English a small BERT gets the intent right 84% of the time but everything right only 57% [P10]. So: parse times, dates and numbers in code; match apps and contacts against the real lists on the Mac; use Needle with one tool only for free text.

## 2. Small model first, larger one when unsure

Who does it:
- Home Assistant tries local sentence matching before a language model. https://www.home-assistant.io/docs/assist
- Boulito: patterns, then a Qwen model. The 8 GB setting (Qwen 4B, 2.9 GB) takes 0.6 s on an M4 Max. https://github.com/Bouliw/boulito
- MacParakeet: local router first, then a cloud decision model only if several choices remain. https://www.greptile.com/grepository/moona3k/macparakeet/docs/voice-control
- Wingsuit (MIT licence): everyday commands with no model, "about a tenth of a second"; everything else goes to a model. Its patterns match the whole sentence, after stripping "please", "can you" and so on. https://github.com/loperdev/wingsuit
- Research: a small classifier passing uncertain cases to a large model came within about 4 points of the large model at 55% of its delay [P20].
- A counter-example: with its voice-navigation adapter, Jeff gained nothing from a 27B backup. The small tuned model scored 97.0%, the 27B 91.3% [P6].

We found nobody using a small meaning model between the patterns and the large model.

Choosing the threshold:
- Do not copy 0.7. Pick it on held-out phrases, as the lowest value that keeps wrong actions under the limit. On MASSIVE's validation split, a limit of 2% wrong gave 0.97 for English and 0.90 for Hindi [M].
- Set it by what a mistake costs: low for volume, high for opening things. For sending, calling, deleting or paying, never act on confidence alone.
- Sample size decides what can be claimed. 0 wrong in 150 supports "under 2%". 3 wrong in 300 supports "under 2.6%". 10 phrases support nothing.
- Confidence fails in some models. In the Apple model test it averaged 0.67 when right and 0.63 when wrong; catching every error meant passing on three quarters of requests [P12].
- Fine-tuning Needle on your own machine removes its confidence score completely (it returns None); only their hosted training keeps it. https://cactuscompute.com/blog/needle-confidence
- Worth testing: act only when the classifier and Needle choose the same action. Untested idea.

What a larger model costs on 8 GB:
- About 4.5 GB is left after macOS [P11, estimate]. A 4B model takes 3.4 GB of that, a 2B takes 1.9 GB.
- Loading on demand: the MacBook Neo reads about 1.6 to 1.7 GB a second https://www.macrumors.com/2026/03/10/macbook-neo-slower-ssd-speeds/ so 1.5 GB is about 1 s before any thinking [E].
- When we checked, our test Mac had 28% of memory free with normal work open [M].
- Apple's model is not charged to our app, but macOS may unload it between requests and may ignore a request to warm it up [P14]. A macOS beta update also changed its behaviour enough to break one developer's safety check, with no warning [P12].

Recommendation: when unsure, show the top three choices. Add Apple's model only if a test shows it beats that.

## 3. Making the wait feel shorter

| Trick | Evidence | Do it? |
|---|---|---|
| Hold a key to talk | Letting go marks the end, so there is no silence timer | Yes |
| Work on partial speech | Amazon: right full sentence guessed about 300 ms early for 23% of requests, for 8% more work [P21]. Google: about 200 ms saved [P22] | Yes, prepare only |
| Act before the person stops | jev-voice-browser acts about 300 ms after the last word, only for fixed commands; typed or searched text waits https://github.com/moritzkremb/jev-voice-browser. MacParakeet refuses to act on partials | Not at first. "Turn off..." can still become "...the alarm" |
| Prepare reversible steps | Find the app or contact, read the current volume so undo is ready | Yes |
| Cached prompts | Kev: 149 to 28 ms when the text repeats [P8] | Only for list-reading models. Ours has no list |
| Undo instead of "are you sure?" | Long-standing design advice; we found no controlled study https://alistapart.com/article/neveruseawarning | Yes, for anything reversible |
| Learn from corrections | Alexa cut failures by over 30%, with 11.8 fixes for each new break, using a simple lookup that adds no delay [P23] | Yes. The strongest evidence here |
| Remember the user's own words | Same method, for one person | Yes |

How to learn safely: save a phrase only after the person picks from the three choices, or undoes and then does something else. Match it exactly at first. Drop it if it is undone once.

## 4. Public test data

| Dataset | What | Licence | Hindi / Hinglish |
|---|---|---|---|
| MASSIVE | Typed commands, 60 intents, 2,974 test rows per language https://huggingface.co/datasets/AmazonScience/massive | CC BY 4.0 | Hindi, in Hindi script |
| Hinglish-TOP | About 10,000 human-written Hinglish commands: alarm, reminder, timer, music, weather, messages, events, navigation https://github.com/google-research-datasets/Hinglish-TOP-Dataset | Apache 2.0 | **Hinglish in Latin letters, the best fit** |
| SLURP | Real recordings of home commands https://github.com/pswietojanski/slurp | Text CC BY 4.0, audio CC BY-NC 4.0 | No |
| CLINC150 | 150 intents plus 1,000 out-of-scope test rows https://huggingface.co/datasets/clinc/clinc_oos | CC BY 3.0 | No |
| IndirectRequests | 453 indirect requests, checked by people; service bookings, not device control https://huggingface.co/datasets/msamogh/indirect-requests | Apache 2.0 | No |
| Mobile Actions | 9,650 rows, phone actions https://huggingface.co/datasets/google/mobile-actions | CC BY 4.0 | No |
| DroidCall | Generated Android requests https://huggingface.co/datasets/mllmTeam/DroidCall | Apache 2.0 | No |
| Snips | Seven intents https://github.com/sonos/nlu-benchmark | CC0 | No |
| Fluent Speech Commands | 30,043 recordings, 97 speakers, 31 intents https://fluent.ai/fluent-speech-commands-a-dataset-for-spoken-language-understanding-research/ | CC BY-NC-ND, research only | No |
| Speech-MASSIVE | Recordings in 12 languages https://huggingface.co/datasets/FBK-MT/Speech-MASSIVE | CC BY-NC-SA 4.0 | No Hindi |
| Timers and Such | Spoken timers and alarms https://zenodo.org/records/4623772 | "other-open", check the terms | No |
| Skit-S2I | Indian-accented English, banking calls https://huggingface.co/datasets/skit-ai/skit-s2i | CC BY-NC 4.0 | Indian English |
| Home Assistant intents | Sentence templates, including Hindi https://github.com/home-assistant/intents | CC BY 4.0 | Hindi |

Use MASSIVE + Hinglish-TOP + CLINC150 for text. We found no open set of **spoken** Hindi or Hinglish device commands; we would have to record our own. Licences marked NC are risky for testing a product that will be sold.

## 5. Recommended design and delay budget

Order of work, stopping at the first sure answer:
1. A phrase this person has taught us (exact lookup).
2. Patterns that must match the whole sentence, after removing politeness words.
3. Meaning model + classifier. Classes: every action, plus "other request", "question", "negated or about the past", "just talking".
4. Unsure: show the top three. Typed, spoken or clicked choice.

Then: fill arguments, check them against real apps, contacts and dates, save the undo state, act.

| Step, after the key is released | Time | Label |
|---|---|---|
| Wait for the last sound | 50 to 300 ms; aim for 150 at most | [P] Raymarch code, range |
| Final transcript | 17 to 22 ms on an M3 for 2.5 to 4 s of speech; 40 to 100 ms here | [P], then [E] |
| Taught phrases + patterns | under 1 ms | [E] |
| Meaning model + classifier | 9.5 to 31 ms on an M5; 20 to 60 ms here | [P], then [E] |
| Arguments, by code | about 1 ms | [E] |
| Arguments, by Needle when needed | 84 ms with 25 tools; less with one | [M, earlier], then [E] |
| Checks and undo state | 1 to 5 ms | [E] |
| Do it, from an app already running | 0.04 ms for a read inside the app; osascript costs 63 ms or more | [M], see [Mac launcher notes](../platforms/raymarch-launcher.md) |
| **Total, common case** | **about 110 to 320 ms** | [E] |
| Total when Needle is needed | about 200 to 400 ms | [E] |
| Extra for Apple's model | about 660 ms warm | [P12], Mac model not stated |

Running step 3 on partial speech lets it finish during the 50 to 300 ms tail, which hides 20 to 60 ms. For typed requests, run it as the person types, so Return feels instant.
Memory: about 165 to 233 MB for the meaning model plus 146 MB for Needle, about 310 to 380 MB, plus the speech model.

## 6. Cheapest test that settles it

Needs one 165 MB download, no paid service, and at least five people to write phrases.

**Seal these sets before tuning anything:**
- A, plain: 300 requests from MASSIVE and Hinglish-TOP that our actions cover.
- B, messy: 100 requests from at least five people who have not seen the action list. Give them a situation ("the video is hard to hear"), not a command.
- C, do nothing: 300 lines. Other requests from MASSIVE, CLINC150 out-of-scope lines, and negated or past-tense versions of our own commands.

**Compare:** today's Needle setup; whole-sentence patterns with the veto list; the recommended design. Same sets, same Mac.

| Measure | Pass | Kill |
|---|---|---|
| C: wrong actions | 3 or fewer of 300 | 9 or more of 300 |
| A: right action | 90% or more | under 80% |
| B: right action | 70% or more | under 50% |
| B: right answer in the top three | 90% or more | under 75% |
| A + B: wrong action taken | 2% or less | over 5% |
| Deciding time on an A18 Pro, 8 GB | median 50 ms or less, 95% under 100 ms | median over 150 ms |
| Memory for the meaning model | 300 MB or less | over 600 MB |

- Set the threshold on separate phrases, never on A, B or C.
- Between pass and kill: one round of extra training phrases, then new B and C sets.
- Any single "kill" stops this design. Next would be a tuned 0.8B list-picker, loaded only when needed.
- A pass shows the understanding step works. It says nothing about whether people want the product; see [what people want](../market/what-people-want.md) and [rivals](../market/rivals.md).

**Do now, whatever happens:** remove the loose `\balarm\b`, `\bcalendar\b`, `^play` and `^(open|launch)` triggers, or add the veto list in `../benchmarks/command-matching/patterns_with_veto.py`.

## Already built
[rivals.md](../market/rivals.md) has the full list. For the understanding step:
- Closest: Wingsuit (patterns, then any model), Boulito (patterns, then Qwen 4B or larger), and the cloud-decision ones: jev-voice https://github.com/kevinbadi/jev-voice (100 ms speech + 250 ms cloud call), jev-voice-control https://github.com/chris-wozniczek/jev-voice-control.
- Homie https://github.com/Cosmhyccc/homie: about 600 lines of patterns, then Qwen 3.5 4B. Claims about 0.4 s for common phrases, and 214 of 214 of its own test phrases with no wrong actions.
- FunctionMac: FunctionGemma 270M driving 45 Mac functions, no accuracy or speed given in the part we read https://github.com/krupagaliya/FunctionMac
- macos-use: local Whisper plus a local decision model, 1.3 GB of downloads https://github.com/ArdaOzd/macos-use
- TinyAgent (Berkeley, 2024): an early, serious one. 1.1B, 80% success on multi-step tasks, 2.9 s on an M3 MacBook Pro [P17].

## Not checked
- No timing on an A18 Pro was found for EmbeddingGemma 2, Jeff, Kev or Apple's model. Every "here" figure is an estimate.
- The Towards Data Science comparison of decision models and The New Stack piece on Kev refused automated reading.
- Hugging Face lists MTOP's licence as unknown, so we left it out.

## Sources
- P1 CLINC150 comparison (RoBERTa, MiniLM, TF-IDF and a large cloud model) https://arxiv.org/abs/2608.20371
- P2 MTEB raw results https://github.com/embeddings-benchmark/results (google__embeddinggemma-2, MassiveIntentClassification); 8 examples per label is the default in https://github.com/embeddings-benchmark/mteb/blob/main/mteb/abstasks/classification.py
- P3 https://huggingface.co/litert-community/embeddinggemma-2-text-270m-litert-lm
- P4 https://gemma.ai/models/functiongemma/model-card/
- P5 https://betterstack.com/community/guides/ai/needle3-edge/
- P6 https://huggingface.co/mstrasser/Jeff-Qwen3.5-0.8B-nav and https://huggingface.co/mstrasser/Jeff-Qwen3.5-0.8B
- P7 https://github.com/firelex/jeff/blob/main/docs/operating.md
- P8 https://github.com/jaredpalmer/kev
- P9 https://huggingface.co/jaredpalmer/kev-0.8b
- P10 https://aclanthology.org/2025.coling-industry.21.pdf (Table 1, full training data)
- P11 https://llmrun.dev/device/macbook-neo-8gb (the site says its speeds are estimates)
- P12 https://github.com/alexanderramirezdev/Beth/blob/main/FINDINGS.md
- P13 https://github.com/workcaominh-gif/mimi-driving-assistant (iPhone 15 Pro; author says part of the 63% may be the test setup)
- P14 https://developer.apple.com/forums/thread/844222 and https://developer.apple.com/forums/thread/833575
- P15 https://arxiv.org/abs/2406.07794
- P16 https://arxiv.org/abs/2404.01744
- P17 https://arxiv.org/abs/2409.00608
- P18 https://arxiv.org/abs/2403.05640
- P19 https://arxiv.org/abs/2502.12923
- P20 https://arxiv.org/abs/2410.01627
- P21 https://arxiv.org/abs/2305.13794
- P22 https://research.google/pubs/low-latency-speech-recognition-using-end-to-end-prefetching/
- P23 https://arxiv.org/abs/1911.02557
