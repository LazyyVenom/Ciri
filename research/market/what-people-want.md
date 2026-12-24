# What quick tasks people really do, and what makes a fast voice/typed tool stick

Researched 24 Dec 2026. Links are next to each claim.

How far to trust this:
- Reddit refused the search tool, so there are no Reddit quotes read first-hand. Quotes are from Hacker News, whose users are more technical than most people.
- Usage studies are either old smart-speaker logs (2015-2017) or self-reported surveys (2025). We found no log study of what people say to a Mac.
- Install counts show interest, not daily use.
- Several speed and retention figures come from the company selling the product. They are marked.

---

## 1. What people use Siri, Alexa and Google Assistant for

**US adults, YouGov, published 18 Aug 2025** (share of users who do it at all, NOT share of commands)
https://yougov.com/en-us/articles/52780-americans-use-digital-assistants-mainly-for-weather-music-and-timers
- Weather 59%, music 51%, quick web answers 47%, timers or alarms 40%, smart home 19%, shopping 14%, third-party actions 9%
- Hands-free calls 39%, as reported from the same survey by 9to5Mac: https://9to5mac.com/2025/08/20/seven-years-later-people-still-havent-changed-how-they-use-siri/
  - 9to5Mac says the pattern has barely moved since 2018. It gives no 2018 numbers.
- No sample size in either article. No figure for text messages.

**Daily users in Great Britain, YouGov**
https://yougov.com/en-gb/articles/51221
- Music 67%, weather 62%, timers and alarms 49%, web search 44%, smart home 28%, hands-free calls 27%, calendar 25%, to-do lists 22%
- 30% of British adults use an assistant at least once a day. Among them: speakers 68%, phones 55%, PCs only 13%.

**Real command logs** (Ammari, Kaye, Tsai, Bentley 2019: 193,665 Alexa commands from 82 homes, 65,499 Google Home commands from 88 homes)
https://blog.mozilla.org/ux/2019/12/how-people-really-really-use-smart-speakers/
- Alexa's top category was music; Google Home's was hands-free search.
- Smart home was about 17% of Alexa commands and 10% of Google Home commands.
- 18 to 23 commands on an active day.
- About 11% (Alexa) and 17% (Google) of entries were misheard or misunderstood. The two are not comparable with each other.
- The exact music and timer shares are in the paper, which is behind a paywall (https://doi.org/10.1145/3311956). We could not read them.

**People do not explore.** A study of the same Google Home logs over an average of 110 days found "exploration of new topics was low" (abstract, https://doi.org/10.1145/3264901).

**Takeaway:** a handful of tasks, repeated. A tool should be excellent at a few things on day one, because people settle early.

---

## 2. What people use launchers and Shortcuts for

**Raycast installs**, read from Raycast's own store service on 24 Dec 2026 (3,949 extensions listed).
The bulk list leaves out some featured extensions, so we checked the "popular" page separately and found three of the biggest missing. Others lower down could still be missing.
Store: https://www.raycast.com/store/popular

| Extension | Installs |
|---|---|
| Kill Process | 887,679 |
| Color Picker | 719,105 |
| Google Chrome (tabs, bookmarks) | 655,401 |
| Google Translate (includes selected text) | 557,647 |
| Spotify Player | 553,756 |
| VS Code (open recent projects) | 468,324 |
| Linear | 462,481 |
| Slack | 383,582 |
| Brew | 328,055 |
| Notion | 314,358 |
| 1Password | 288,716 |
| ChatGPT | 281,955 |
| Obsidian | 196,505 |
| Coffee (keep awake) | 174,659 |
| Apple Notes | 169,933 |
| Timers | 136,366 |
| Apple Reminders | 134,621 |
| Set Audio Device | 84,504 |
| ScreenOCR | 69,768 |
| Messages | 57,622 |
| 2FA Code Finder | 43,341 |

Groups (added up by us; the same person can be counted more than once):
- Notes and to-do capture (Notion, Obsidian, Apple Notes, Reminders, Todoist, Things): about 968,000
- Changing text (Google Translate, Format JSON, Deepcast, Change Case, Easy Dictionary, Apple Intelligence): about 885,000
- Read aloud (Say, Read AI, ElevenLabs TTS): about 9,700
- Dictation (Superwhisper, Whisper Dictation, TypeWhisper, Wispr Flow, Handy): about 26,400

Clipboard history, snippets, window management, emoji and calculator are built in, so they have no install count. Raycast markets them as core features. Its yearly "Wrapped" is mostly stored on the user's machine, and we found no published totals: https://www.raycast.com/changelog/macos-v1/1-104-0

**Read aloud is a phone and long-reading habit, not a launcher habit.** Speechify has about 531,000 US App Store ratings, against 9,700 total installs for Raycast's read-aloud extensions. (App Store lookup, 24 Dec 2026.)

**Spotlight**, TidBITS reader poll, 2023 (self-selected, long-time Mac users)
https://tidbits.com/2023/08/18/do-you-use-it-spotlight-sees-targeted-use-for-finding-files-and-launching-app/
- 43% use it daily. Finding files 78%, launching apps 64%, calculator 32%, opening folders 32%, Mail and Messages search 30%, settings panes 25%.

**Alfred:** no trustworthy published averages. A stats page called TechLila gives numbers that contradict each other; ignore it. Alfred does show each user their own count: https://alfredapp.com/help/usage

**Hookmark survey** (its own users, "not a scientific study"): Alfred first, then Raycast, then LaunchBar. 64.7% of those who answered use Raycast Quicklinks.
https://hookproductivity.com/blog/2024/09/survey-results-statistics-about-launcher-usage-launchbar-vs-raycast-vs-alfred/

**iPhone Shortcuts**, RoutineHub chart, 1 Sep 2026 (downloads are one-off, not use)
https://talk.automators.fm/t/monthly-top-shortcuts-on-routinehub-2026-09-01/19261
- All-time: Yas Download 2.33m, All Media Downloader 1.02m, Instagram Download 816k, Water Eject 508k
- Most of the monthly top 20 are media downloaders or battery checkers: single jobs Apple does not offer.

**Apple's own text tools are barely used.** TidBITS poll, 760 readers, June 2025: 84.2% had not used Writing Tools or saw no impact. Same for 91.6% on Siri's richer language understanding.
https://tidbits.com/?p=70774

---

## 3. "I wish I could just say X"

**The big change this autumn: the new Siri (iOS 27, Sept 2026) is smarter but slower at the simple jobs people used it for.**
- 9to5Mac, 20 Sept 2026: "start a 5 minute timer" on the watch "can take many seconds to resolve"; many requests now need the device unlocked.
  https://9to5mac.com/2026/09/20/five-ways-that-the-new-siri-ai-is-frustrating-iphone-and-apple-watch-users/
- "The only thing I use Siri for is to set timers on my watch when cooking. This used to take 2-3 seconds at most... That functionality is now effectively broken for me."
  https://news.ycombinator.com/item?id=49801863
- "I mostly use Siri for reminders and alarms and somehow it was spending upwards of 5 seconds... Unusable."
  https://news.ycombinator.com/item?id=50077507
- "15 seconds to add a reminder yesterday." https://news.ycombinator.com/item?id=50105040
- After switching back to the old Siri: "i get instant timers again. it's unreal we lost this technology."
  https://news.ycombinator.com/item?id=50077296
- "New Siri is slower, more ambitious, and fails more often." https://news.ycombinator.com/item?id=50072045
- On 24 Dec 2026: "Siri used to be terrible but worked reliably for some useful scenarios like creating reminders. Now it's terrible and slow."
  https://news.ycombinator.com/item?id=51031962

Evidence the other way:
- MacStories' logs show a timer request with 1.1 s between the first and last model calls (not full spoken-to-done time). Research saved to a note: 9.1 s. An app-driven music request: 44.1 s.
  https://www.macstories.net/stories/ios-and-ipados-27-review/4/
- TechCrunch's writer uses Siri again, for multi-step jobs and questions about the screen. Adding to the right note was unreliable.
  https://techcrunch.com/2026/09/14/with-ios-27-im-actually-using-siri-again/
- One fan: with an article open, "remind me to read this tonight" makes a reminder with the link.
  https://news.ycombinator.com/item?id=49789939

**Requests that keep coming up**

Several things at once:
- "Siri cannot even do (simple) multiple tasks that we assign it at once. We have to tell it each task individually, which is a pain." (Dec 2026) https://news.ycombinator.com/item?id=50906841

Send this to that person:
- "'Send this photo to its-kostya' instead of 'Open Photo app, click send, click the send channel, scroll down the list of names...'" https://news.ycombinator.com/item?id=45461920
- "I want to 'Send a whatsapp to XXX (full name) <this is my text>'... I'm not looking for anything detailed. I just want to trigger actions on my phone when I run." (Dec 2026) https://news.ycombinator.com/item?id=50903109

Use the app the person already chose, and stop asking:
- "it asks me every damn time which app I want to create the reminder in. And I answer it the same way each time." (Dec 2026) https://news.ycombinator.com/item?id=50723273
- "I wish I could tell Siri I trust it and not to confirm the message." (2016) https://news.ycombinator.com/item?id=12543033

Just do the two basics perfectly, in any app:
- "I use Siri for two things: remind me x at date/time and set a timer for x. And it even screws these up 10% of the time. If you make those work flawlessly but it also works with any app on the device I'm sold." (May 2026) https://news.ycombinator.com/item?id=48173868

Hands busy, phone locked:
- "I expect it to add eggs to my shopping list, as it has done so for years, instead of saying 'you'll need to unlock your iPhone first.'" (Nov 2026) https://news.ycombinator.com/item?id=50414644

Act on what's on screen:
- "why can't I ask siri to look at a reddit thread and create a spotify playlist based on the songs mentioned?" (Dec 2026) https://news.ycombinator.com/item?id=50894780

Command options and a list of what works:
- "five minute timer, with notify at 10 seconds" - the writer was willing to learn the commands but found no documentation, and gave up. (June 2026) https://news.ycombinator.com/item?id=48558252

**Caps:** iOS 27.3 (14 Dec 2026) limits "advanced" Siri requests per day. Basic ones do not count. According to a leaker, not Apple, "advanced" includes two tasks in one sentence, chaining apps, and rewriting text in an unusual tone. Reports of the free cap conflict (about 20 to 60).
https://9to5mac.com/2026/11/18/ios-27-3-adds-siri-ai-usage-limits-heres-what-counts-toward-your-limit/
https://www.macworld.com/article/3302811/siri-ais-exact-usage-limits-in-ios-27-3-revealed-get-ready-to-start-paying.html
If the leak is right, the capped jobs are the same ones people ask for above.

**Risk:** Apple already has a fast path. A tester reports Siri matches simple phrases with fixed patterns, no AI model, and starts music in under 120 ms. Apple could widen it at any time. (Informal tests, not confirmed by Apple.)
https://www.ithinkdiff.com/siri-ai-home-requests-slower-ios-27-3-beta/

**Closest existing try:** Atticus, a free hold-to-talk Mac assistant (Show HN, 12 Oct 2026, 117 points). Its maker claims simple commands skip AI and open apps in about 0.08 s, and that learned tasks replay in 5-8 s.
https://news.ycombinator.com/item?id=50049588

---

## 4. When voice wins and when it loses

**Measured**
- Phone, lab: speaking 153 words a minute against typing 52, about 3 times faster. Speech left slightly more errors at the end (0.55% v 0.35%). https://arxiv.org/pdf/1608.07323
- Ordinary phone typing is slower than that lab group: 36.2 words a minute across 37,000 people. Keyboard average about 52. https://sciencedaily.com/releases/2019/10/191002075925.htm and https://www.discovermagazine.com/young-people-on-cell-phones-are-catching-up-to-their-parents-keyboard-40201
- People switch to speech when tapping needs 3 steps (experts) or 4 (novices). https://www.isca-archive.org/interspeech_2010/wechsung10_interspeech.html
- A follow-up found that a higher error rate pushes that threshold up. https://www.isca-archive.org/interspeech_2011/schaffer11_interspeech.html
- Old desktop dictation (1999) was slower than typing once corrections were counted: about 13.6 v 32.5 words a minute, quoted second-hand. Shows how much corrections cost, not today's accuracy. https://www.humanfactors.com/newsletters/speech_recognition.asp

We found no study that timed voice against tapping for timers, reminders or messages. The seconds in section 6 are our estimates.

**Voice wins:** hands busy, driving, cooking; more than three taps; a sentence or more of text; naming something instead of finding it.
**Voice loses:** one key press would do; choosing from a list; exact names, code and symbols; other people nearby; editing.

**Other people nearby**
- 2016 survey by Creative Strategies, about 500 US consumers: at home 39%, in public 6% across all assistants (3% for iPhone owners), at work 1.3%. In the car: 51% across all assistants, 62% in 9to5Mac's report, which looks like the iPhone figure. Old, and we found no newer version of the same question. https://9to5mac.com/2016/06/06/siri-embarrassment-poll/ and https://www.phonearena.com/news/Most-of-us-have-tried-Siri-Cortana-or-Google-Voice-but-just-6-are-using-them-in-public_id81904
- "I don't want to talk to my computer with other people around. I only use siri alone." (Dec 2026) https://news.ycombinator.com/item?id=50897092
- "I want to not sound deranged and disturb everyone around me when I am working from a coffeeshop or the open-plan office." (May 2026) https://news.ycombinator.com/item?id=48114805
- This is softening: Wispr's chief says most of its business customers work in open-plan offices, and quiet speech is picked up. Company claim. https://www.computerworld.com/article/4107331/wispr-ceo-interview-post-keyboard-office.html

**Takeaway:** typed and spoken input must be equals: same box, same commands.

---

## 5. Why people stop

**No need comes first, then mistakes, then speed.** No study we found splits these cleanly. The closest numbers:
- US non-users: don't see a need 42%, privacy 19%. (YouGov US, above)
- US users' complaints: doesn't understand me 27%, inaccurate 12%. Asked what they want next: understands me better 30%, faster results 26%. (YouGov US)
- British daily users: doesn't understand 32%, fails to do the task 9%. (YouGov GB)
- Amazon documents seen by Bloomberg: 15-25% of new Alexa users were inactive by the second week. Amazon disputes the figures as old or inaccurate. https://www.thurrott.com/smart-home/260482/report-amazon-alexa-has-an-engagement-problem

**Wrong actions cost trust, and the higher the stakes the less trust there is to start with**
- 268 people rated 12 kinds of failure. As a group, wrong or missing actions scored lower on trust than triggering problems. The worst single failures were listening for too long and not waking up at all. Doing the wrong thing did the most damage to the sense that the assistant is honest. People stop using the assistant for that one task for a while and return through low-risk jobs like music. https://ar5iv.labs.arxiv.org/html/2303.00164
- Same study, trust out of 5: play a song 3.29, text a coworker 2.34, move money 1.56.

**Speed**
- General rules: 0.1 s feels instant, 1 s keeps your train of thought, 10 s loses attention. https://www.nngroup.com/topic/response-time/ (limits) and https://www.jmduke.com/posts/response-times.md (quotes the 1993 text)
- IBM's 1982 work is the source of the "under 400 ms" rule. https://lawsofux.com/doherty-threshold/
- Voice agents in VR, 54 people: 1.5 s was the favourite; past 4 s the whole experience was rated worse. https://arxiv.org/html/2507.22352v1
- In-car assistant, only six experts: 1.5 s rated best, stay under about 5 s. https://trid.trb.org/View/2754236 (abstract via search; page would not load)
- The iOS 27 reaction in section 3 is the best real-world case: people who had a 2-3 s habit went back to the old Siri when it slowed to 5 s or more.

**What the dictation apps show**
- Wispr Flow says that after three months the average user enters over half their characters through it. Company claim. https://techcrunch.com/2025/06/03/wispr-flow-releases-ios-app-in-a-bid-to-make-dictation-feel-effortless/
- Low-star US App Store reviews, pulled 24 Dec 2026, matched by keyword (rough):
  - Wispr Flow: 66 of the latest 500 were 3 stars or less. 23 of the 66 mention the keyboard; long set-up also comes up.
  - Superwhisper: 89 of 161. About half (48) mention crashes, failures or things not working. Being thrown between apps on iPhone comes up repeatedly.
  - Apple Shortcuts: 164 of 400. Biggest themes: broken or unreliable (37), hard to set up (17).
- "slow" was a small theme in all three (6 mentions each). Failing was the bigger one.

**What makes one stick**
1. One job it does every time, several times a day.
2. Works inside whatever app is open, with no switching.
3. Useful in the first minute, no set-up questions.
4. Under a second for known commands.
5. Undo instead of "are you sure?" for anything reversible. Confirm only for sending, paying and deleting.
6. Remembers your app and your people, so it never asks the same thing twice.
7. Shows what it heard and what it did.
8. A visible list of what works.

---

## 6. Ten tasks for a first version (our judgement)

Score = times a day x seconds saved x how badly today's tools do it (0 to 1).
All three inputs are our estimates for someone who works on a Mac all day. Seconds are built from typing at 52 words a minute, speaking at 150, and about 1.8 s to switch apps. They are not measured.

| # | Task | A day | Today (s) | With tool (s) | Badness | Score |
|---|---|---|---|---|---|---|
| 1 | Change selected text in place: "shorter", "fix this", "in Spanish", "reply yes, politely" | 8 | 22 | 4 | 0.7 | 101 |
| 2 | Save what's on screen with a spoken note: link, selection or screenshot plus "good pricing example" | 5 | 21 | 6 | 0.7 | 53 |
| 3 | Quick capture into the person's chosen app: reminder, to-do, daily note, event, with no "which app?" | 6 | 16 | 4 | 0.6 | 43 |
| 4 | Send this to a person: "send this link to Sam on Slack, say it's ready" | 5 | 16 | 5 | 0.6 | 33 |
| 5 | Several things in one sentence: "mute, no notifications for 30 minutes, open the Zoom link" | 3 | 18 | 5 | 0.8 | 31 |
| 6 | Dictate into any field, cleaned up | 10 | 23 | 9 | 0.2 | 28 |
| 7 | Open something by description: "the pricing sheet from Tuesday", "that tab about fonts" | 10 | 9 | 4 | 0.4 | 20 |
| 8 | Turn what's on screen into an event, contact or row | 2 | 25 | 6 | 0.4 | 15 |
| 9 | Timers you can talk to: names, "add five minutes", "warn me at 10 seconds" | 3 | 9 | 2.5 | 0.5 | 10 |
| 10 | Music and system controls: volume, audio device, next, keep awake | 6 | 5 | 2.5 | 0.4 | 6 |

Just missed: read the selection or page aloud (3 a day, 3 s saved, 0.5 = about 5). It saves few seconds, but the value is listening while doing something else, which this formula ignores. Speechify's size says the demand is real. Cheap to add beside number 1 because both start from selected text.

How firm is this:
- Number 1 leads by about two times, so it survives large errors in our guesses.
- Numbers 3 to 6 are close enough to swap.
- 6 has the highest raw time saved but dozens of apps already do it.
- 9 and 10 score low but are what people try first. If they are slow or wrong, people stop there.

On iPhone the order changes: 3, 4 and 9 rise because hands are busy and typing is slower. 1, 2 and 5 are harder there because apps cannot freely read or control each other.

**Suggested first version:** 1 + 2 + 3 on the Mac, one key, speak or type, with 9 and 10 as the instant warm-up commands.

## Not answered
- Exact share of commands for music and timers (paywalled papers).
- Siri-only usage by task; the surveys pool all assistants.
- Reddit threads.
- Timed voice v typing v tapping for these ten tasks. An hour with a stopwatch on one Mac would replace our estimates.
