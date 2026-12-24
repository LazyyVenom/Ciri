# Who already does "press a key, say a small task, it's done" + dictation (Mac and iPhone)
Checked 24 Dec 2026. Nothing was installed or timed by us; every speed is the maker's own number.
[V] = we read it at the source (GitHub API, App Store lookup, Homebrew stats, Apple/vendor docs, merged code). [C] = vendor claim. [2] = second-hand (search summary, press, or a rival's page).

## Short answer
Taken, and taken for free. FluidVoice (free, open source, 13.8k stars) does local dictation AND commands, and since v1.6.13 (13 Nov 2026) the commands can run on Apple's on-device model.
Two tiny projects, Boulito and Homie, are almost exactly our idea, fully local, and have 2 and 11 stars.
OpenAI launched Skydive on 14 Dec, which set off a rush of free clones.

## 1. Table
### A. Does both dictation and commands
| Name | Platform | Dictation | Commands | Local/cloud | Price | Traction | Claimed speed |
|---|---|---|---|---|---|---|---|
| FluidVoice | Mac (macOS 15+); iPhone, Windows, Android, Linux beta | yes | yes: Command Mode has an AI write shell/AppleScript; labelled Alpha | local speech; commands via cloud key, local model, or Apple on-device model (macOS 27+) | free, GPL | 13,763 stars; 598,745 release downloads; Homebrew 1,945 in 30d [V] | none for commands |
| Atticus | Mac 26+ | yes (hold fn) | yes: apps/windows/maths with no AI; the rest through a cloud or local AI model | mixed | free, MIT (needs an AI plan for harder asks) | 1,009 stars; HN 117 points [V] | "instantly"; Spotify "about a second" [C] |
| Bol | Mac 13+ | yes (hold fn) | yes, through a cloud coding agent with permission checks off | cloud | free + a paid AI plan | 46 stars [V] | none |
| Homie | Mac 26+, Apple silicon | yes (fn+option) | timers, music, calendar, dark mode, open apps | fully local; paid cloud tier exists | free, MIT in README | 11 stars, 403 downloads [V] | 0.43 s median everyday command, 1.17 s model questions, M5 16 GB [C] |
| Boulito | Mac 14+, Apple silicon | yes | apps, volume, music, timers, messages, YouTube | fully local; fixed list of tools, no shell | free, GPL [V] | 2 stars [V] | common phrases matched by rules in under 3 ms [C]; whole-command time not stated |
| Spokenly | Mac, iPhone, Windows, Linux, Android | yes | Mac "Agentic Actions": open/close apps, web search, Shortcuts, keys, shell | local free or cloud | free; Local+ $39 once; Pro $12-15/mo [V vendor page] | iOS 4.43 from 112 ratings; Homebrew 1,533/30d [V] | none found |
| VoiceOS (YC) | Mac, Windows; iPhone "coming soon" | yes, unlimited free | Agent Mode across Gmail, Slack, Calendar, Notion etc. | not clearly stated | free with 50 agent sessions a week; Pro $11.99/mo billed yearly | Product Hunt 5.0 from only 3 reviews; about $500k raised [2] | none |
| HeyClicky (YC) | Mac, Windows | yes [2] | yes [2] | cloud [2] | unclear, sources conflict | open repo 8,197 stars [V] | none |
| Gemini for Mac | Mac | yes, hold fn | only summarise/rewrite/images on screen content; no app control described | cloud | "all users" of the app; price tier not stated | Google | none |

### B. Mainly commands / agents
| Name | Platform | Local/cloud | Price | Traction | Claimed speed |
|---|---|---|---|---|---|
| OpenAI Skydive (14 Dec 2026) | Mac; Windows by 18 Dec (9to5Mac) | cloud, live video of the desktop | in ChatGPT Pro/Business Premium: about 5 h/week at Pro 100, 10 at Pro 200, 25 at Pro 500. Plus gets 1 free h/week until 2 Jan | HN 1,705 points, 1,481 comments [V] | 17x faster than old computer use, 26x on fastest [C] |
| Opensky | Mac, Win, Linux | local option (1.9 GB) or ChatGPT/API | free | 8,004 stars, 219,038 downloads in 10 days; HN 615 [V] | built-in commands run locally |
| Freefall | Mac, Win/Linux preview | any model incl. local | free | 42,238 stars, 467,894 downloads [V] BUT its HN post got 9 points; stargazer list not readable, so treat stars with care | none noted |
| DeskDive | all | any model | free | 6,009 stars, 87,022 downloads [V] | <6 ms capture [C] |
| Dive Makeup | all | any model | free | 1,410 stars; HN 302 [V] | none |
| Wingsuit | Mac 26+ | everyday commands need no AI; rest any model | free | 576 stars, 79 downloads [V] | quick commands "about a tenth of a second" [C] |
| Jev Voice | Mac | local speech + 1 cloud call | free + key | 143 stars [V] | ~100 ms + ~250 ms [C] |
| Dardo | Mac 14+ | paid AI plan, API key, or own model | free | 140 stars; HN 90 [V] | "super fast" [C] |
| Memoe | Mac 15+ | paid AI plan or local | free | 28 stars [V] | none |
| LocalClicky | Mac | fully local (Whisper + Ollama) | free | 43 stars, last push July [V] | none |
| macvoice | Mac | local voice loop, bring a model | free | 6 stars [V] | ~350 ms voice pipeline, 0.6-0.8 s with Qwen3-4B on an M5 MacBook Pro [C] |
| Fazm | Mac 14+ | hosted backend | free to start | 361 stars [V] | "fastest" [C] |
| Flisk Control | Mac 14+ | speech goes to their server; "open Notes" needs no AI | free | 1 star [V] | none |
| Ida | Mac 14+ | not established | price not found | no reviews found [2] | none |
| Talon | Mac etc. | local | not checked | Homebrew 8/30d; community command set 888 stars [V] | none |
| Speech Command, Speech Utility | Mac App Store | Speech Utility on-device [2] | free [2] | not checked | none |
| Aviary, Najva, Voice Cursor, Lenma, Skyfall | Mac | seen in results only, not opened | | | |
Not found or not checked: Vox and Asistente (GitHub search returned nothing under those words; we did not look further). Raymarch has 47 stars; it is a command palette with a separate dictation plugin and no voice commands (see ../speech/raymarch-dictation.md). apfel (6,680 stars) and Yap (1,646, finnvoor) are command-line building blocks, not rivals.

### C. Dictation only, or nearly
| Name | Price | Traction | Commands? |
|---|---|---|---|
| Wispr Flow | free with weekly cap; Pro $15/mo or $12 yearly [V] | $280M at $2B (Aug 2026); iOS 4.85 from ~22,400 ratings; Homebrew 8,105/30d [V] | Command Mode: edits/writes text, or opens Perplexity. Paid, off by default, under Experimental. Docs describe no app opening or sending |
| Superwhisper | $8.49/mo, $84.99/yr, $249.99 lifetime [2] | iOS 4.38 from 876; Homebrew 1,675/30d [V] | "New Agent action, with support for command-line agents" (3.5.1, 30 Nov 2026) [V changelog]; shell after transcription [2] |
| Handy | free, MIT | 43,729 stars; Homebrew 6,504/30d; HN 247 [V] | none in README. (8.67M "downloads" is inflated by an update file) |
| VoiceInk | $25-49 once [2] | 7,451 stars; Homebrew 956/30d [V] | chat-style assistant; no app control in README |
| OpenWhispr | free; Pro $8/mo [C] | 14,072 stars [V] | hotkey to an AI assistant; no app control in README |
| Aqua Voice | Pro $10-12/mo, Max $19+ [V] | iOS 4.50 from 135; HN 140 [V] | no: 9to5Mac calls it "purely a dictation app" [2] |
| Willow | Pro $12-15/mo [V] | iOS 4.60 from 1,139 [V] | text rewriting only, as far as found |
| Typeless | not checked | iOS 4.53 from 912; Homebrew 761/30d [V] | none found |
| Monologue | not checked | iOS 4.83 from 316 [V] | none found |
| Raycast Dictation | 2,000 free words once, then Pro [V] | Homebrew 27,289/30d for the whole app [V] | "Dictate to AI" sends speech + app context to a chat model; does not run Raycast commands as far as found |
| SuperCmd | free | 3,253 stars, last push July [V] | launcher plus dictation; we found no "say a command" feature |
| TypeWhisper, FreeFlow, OpenSuperWhisper, Hex, MacParakeet, Ghost Pepper, Megaphone, SpeakoFlow | free | 2,002 / 3,244 / 3,209 / 2,886 / 856 / 3,241 / 188 / 431 stars [V] | mostly none; TypeWhisper has action plugins, SpeakoFlow an assistant |
| Google AI Edge Eloquent (iPhone) | free | iOS 4.08 from 37 [V] | no |

## 2. Do dictation apps run commands, and does it work?
- Yes, really: FluidVoice, Spokenly, Atticus. Partly: Superwhisper (hands off to a command-line agent). In name only: Wispr Flow.
- FluidVoice on-device commands: PR merged 6 Nov, released 13 Nov. The author's own test covered disk usage, make a folder, read a file, delete with confirmation. https://github.com/altic-dev/FluidVoice/pull/1300
- FluidVoice problems users filed: hidden permission dialogs freeze it https://github.com/altic-dev/FluidVoice/issues/446 ; wants approval for every command https://github.com/altic-dev/FluidVoice/issues/377 ; Gemini models fail https://github.com/altic-dev/FluidVoice/issues/1573
- Best demand signal we found: its maintainer "wasn't sure if anyone would use command mode", and a contributor is "somewhat uncertain how much I would really use command mode". https://github.com/altic-dev/FluidVoice/issues/275
- We found almost no independent user reviews of command quality in any dictation app. That is a gap in the evidence, not proof it works or fails.

## 3. What Apple gives away
- Spotlight/Siri (macOS 27): Cmd+Space then Return asks Siri; hold the mic/F5 key to speak; "Hey Siri". https://9to5mac.com/2026/09/17/macos-27-golden-gate-siri-ai-top-features-apples-assistant-finally-comes-to-life-video/
- macOS 27.3 (14 Dec) adds actions in Calendar, Finder (create, rename, move, delete), Mail, Messages, Notes, Photos, Preview, Safari. M1 or later. https://support.apple.com/guide/mac-help/g8vk8xe4xtmk/mac (not in 27.0)
- Limits: Siri AI has a daily allowance. Macworld: 20 tokens per device per day, more with iCloud+; each Private Cloud Compute request costs one. 9to5Mac: basic requests are not limited. Apple's Mac page confirms daily limits exist but gives no number. https://www.macworld.com/article/3302811/siri-ais-exact-usage-limits-in-ios-27-3-revealed-get-ready-to-start-paying.html https://9to5mac.com/2026/11/18/ios-27-3-adds-siri-ai-usage-limits-heres-what-counts-toward-your-limi
- Tested by MacPaw: reminders worked every time, simple requests "in seconds", some up to a minute; WhatsApp and Bear failed (beta). https://macpaw.com/reviews/macos-golden-gate-siri-review
- Voice Control: free, on-device, opens apps, clicks named buttons; custom phrases can paste text, press a shortcut key or run a Shortcut. Fixed phrases, always listening. https://support.apple.com/en-mt/guide/mac-help/mchl9899c8a5/27/mac/27
- Dictation: the improved on-device model needs M3+ and 12 GB+, English only. https://support.apple.com/en-am/guide/mac-help/mh40584/mac No editing commands on Mac. https://mjtsai.com/blog/2026/10/08/what-a-broken-wrist-taught-me-about-ios-27-dictation-and-macos-voice-control/

## 4. Do people pay, and for what?
- Dictation: yes. Wispr $2B valuation https://techcrunch.com/2026/08/17/wispr-raises-280m-at-2b-valuation-as-it-looks-beyond-dictation/ ; about 1 in 5 users paying in January [2, company figure]; ~$10M yearly revenue rate in Oct 2025 [2].
- Small-maker proof: Voicy $12,685 a month, 1,576 subscriptions, on a payment-verified listing. https://trustmrr.com/startup/voicy
- Commands on their own: we found no public revenue. VoiceOS charges for unlimited agent use ($11.99) but shows no numbers https://www.voiceos.com/pricing ; Skydive is bundled into plans from $100/mo.
- Free is spreading: Handy, FluidVoice, Spokenly local, Gemini for Mac, Google Eloquent.

## 5. Repeated complaints
We pulled the latest 200 US App Store reviews for Wispr Flow and 161 for Superwhisper, and read the ones with 3 stars or fewer.
Counts: Wispr 165 five-star, 7 four, 5 three, 5 two, 18 one. Superwhisper 61 five, 11 four, 24 three, 18 two, 47 one.
1. iPhone: the replacement keyboard is bad, and apps bounce you to another app to record. Wispr https://apps.apple.com/us/app/id6497229487 Superwhisper https://apps.apple.com/us/app/id6471464415
2. Lost or failed recordings ("no voice found"), mostly Superwhisper on iPhone.
3. Paying for models that run on your own machine; weekly word caps; long sign-up quizzes.
4. Privacy: Skydive streams the desktop to the cloud https://venturebeat.com/orchestration/openai-unveils-skydive-a-persistent-audio-visual-agent-that-controls-your-entire-computer-by-voice-in-near-realtime
5. Skydive cost and limits; and "I mostly don't want to talk to my computer" https://news.ycombinator.com/item?id=50896825 , "I have a whole mic setup, on a hotkey... and I never use it" https://news.ycombinator.com/item?id=50897178 . Keyword count in that thread (rough): 48 comments matched talking-aloud/office words, 75 privacy, 68 accessibility, of 1,479.
6. New Siri: slow on simple things, needs the network, "Sorry, something went wrong". https://9to5mac.com/2026/09/20/five-ways-that-the-new-siri-ai-is-frustrating-iphone-and-apple-watch-users/
7. People want local: top request under Atticus on HN. https://news.ycombinator.com/item?id=50064434

## 6. Gap, and the case against
Gap: one key for dictation and small commands, fully on the Mac, with a published speed and success rate, tested on ordinary 8 GB machines. (Homie and Boulito already offer smaller models for 8 GB, so 8 GB support alone is not new.) The well-known apps publish neither for commands. FluidVoice's Command Mode is Alpha and writes shell commands; Homie and Wingsuit publish speed but have few users.
iPhone: we found no third-party app that does small tasks across other apps by voice. Reviews blame iOS limits for the app-bouncing; Siri has the inside track. Not a gap we can easily fill.
Case against: FluidVoice shipped this free six weeks ago. Boulito and Homie built the exact idea and got 13 stars between them. Apple owns the key and the permissions and adds actions with each release. The money is in dictation, where free is already good. Speed alone can be copied: the fast ones all use the same trick, matching common phrases with no AI.

## What we could not check
- Reddit refused automated reading (403), so no Reddit thread was read directly. Trustpilot has removed Wispr's profile. The Verge, Axios and MacObserver pages were blocked; Every is paywalled.
- No app was installed or timed. Speeds are not comparable across machines.
- Stars are not users; GitHub download totals include auto-updates.
