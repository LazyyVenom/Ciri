# iPhone: how fast can a third-party voice app really be?

Researched 24 Dec 2026. iOS 27.2.x shipping, 27.3 notes published. Nothing here was tested on a device.

Labels
- **[Apple]** = we read it in Apple docs, release notes, support pages, review rules or a session transcript.
- **[Dev]** = reported by developers, shipping apps' help pages, or press.
- **[Dev, extract]** = same, but we only saw the search extract; the Apple forum page refused to load (HTTP 429).
- **[Ours]** = our inference.

## Short version

1. Best trigger: **Action button** (or a Lock Screen / Control Center control) running an app intent that starts the mic **without opening the app**. Documented by Apple, shipped by Wispr Flow, but fiddly.
2. **New in Nov 2026:** keyboards can now record in place, through a hidden web view. It is a loophole, not a feature. The old "keyboards can't use the mic" advice is out of date in practice, but still Apple's written position.
3. **New in iOS 27:** using the Neural Engine in the background needs a new entitlement. This directly affects running our own model from an intent.
4. An app cannot run another app's actions or a user's Shortcut quietly. The way round is to flip it: make the **Shortcut** the thing the button runs, and have our app be one step inside it.

## 1. Triggers

### The mechanism behind most of them
- `AudioRecordingIntent` (iOS 18+, watchOS 11+) starts/stops recording. You must start a Live Activity when recording begins and keep it up, or recording stops. [Apple] https://developer.apple.com/documentation/appintents/audiorecordingintent
- `LiveActivityIntent`: "the system launches your app process without opening the app", and Apple names a Control Center control as the example. [Apple] https://developer.apple.com/documentation/appintents/liveactivityintent
- Default authentication policy lets an intent run while locked. [Apple] https://developer.apple.com/documentation/appintents/appintent/authenticationpolicy
- Proof it ships: Wispr Flow's Action button, Back Tap, Control Center and Lock Screen starts "run without opening Flow"; Control Center control works "while your iPhone is locked"; Lock Screen widget works "without unlocking". Needs Live Activities on. [Dev] https://docs.wisprflow.ai/articles/1986921789-how-to-set-up-flow-shortcuts-for-iphone
- Counter-claim: a forum member (not Apple staff) says recording can never start from the background. Contradicted by Apple's docs and by Wispr. https://developer.apple.com/forums/thread/815725

### Traps developers hit (all [Dev])
- An intent run by a control goes to the widget extension unless it is also a `LiveActivityIntent`. After a force-quit, one app's recording intent ran in the extension, where there was no recorder. https://github.com/irtazahashmi/ironpet/issues/977
- App crashes if `perform()` returns with no Live Activity running (iOS 27.2.1 crash logs). https://github.com/irtazahashmi/ironpet/issues/964
- Background mic start: `.playAndRecord` + `.mixWithOthers` reported to work; plain `.record` can be refused (560557684), mixable can also be refused (561145187). https://github.com/expo/exact/issues/710 , https://github.com/avibe-bot/avibe/pull/3982 (candidate fix, not device-confirmed)
- On iOS 27.2, any tap **while recording on a locked phone** reportedly asks for Face ID, so stop on silence or a time cap, not a tap. One developer's report. https://github.com/expo/exact/issues/710
- iOS will not show the mic permission prompt from a control. Ask in the app first. (same issue)
- Keep a fallback: if the background start is refused, bring the app forward already recording (`continueInForeground`). https://github.com/TinyCloudLabs/tinychat/pull/1192

### Table (steps = actions before you can speak)

| Trigger | Mic without app opening? | Locked? | Steps | Basis |
|---|---|---|---|---|
| Action button (15 Pro and later models that have it) | Yes, via intent, control or Shortcut | Yes by design; a crash was reported on the locked path in one app | 1 press-and-hold | [Apple] + [Dev] |
| Lock Screen control | Yes | Yes | 1 (wake + tap) | [Apple] + [Dev] |
| Control Center control | Yes | Yes | 2 (swipe, tap) | [Apple] + [Dev] |
| Lock Screen widget | Yes in Wispr | Conflict: Apple says widget buttons are inactive when locked; Wispr says theirs works | 1 | [Apple] vs [Dev] |
| Home Screen widget | Yes, via intent | No, needs unlock | 1 once on the Home Screen | [Apple] |
| Live Activity / Dynamic Island | Not a cold start; good for stop, status, "again" while a session is alive | Buttons inactive until unlock per Apple | 1–2 (expand, tap) | [Apple] |
| Back Tap (double/triple tap) | Yes, runs a Shortcut | Reports conflict; not documented | 1 | [Dev] |
| Camera Control | No. Only camera apps can be chosen; the locked camera extension is killed without a live camera view and cannot use the network or shared storage | n/a | n/a | [Apple] |
| Side button | Japan only: Japanese Apple Account + physically there + entitlement. Opens the app in the **foreground**; you then start audio | Not stated | 1 press-and-hold | [Apple] |
| Siri phrase ("Hey Siri, … in AppName") | Can start our intent, Siri is in front | Depends on policy | 1 phrase | [Apple], mic hand-off untested |
| Vocal Shortcuts (Accessibility) | Runs a Shortcut from a custom phrase, no "Hey Siri" | Reported yes; reported to stop listening at times | 0 touches | [Dev] |
| Keyboard mic | Yes since Nov 2026 (web view loophole) | No, needs a text field | 1–2 (globe key if not the active keyboard) | [Dev] |
| AirPods | Press-and-hold goes to Siri. No API found for a third-party assistant. Stem press only reaches apps for camera capture | n/a | say a Siri phrase | [Apple] / not found |
| Apple Watch | API exists (AudioRecordingIntent watchOS 11, controls watchOS 26). Action button is Ultra only and can run a Shortcut. We found **no** shipped example of a cold mic start | unknown | 1–2 | API [Apple], rest unverified |

Sources
- Controls live in Control Center, Lock Screen, Action button: https://developer.apple.com/documentation/widgetkit/creating-controls-to-perform-actions-across-the-system
- Action button is press-and-hold; can run a control or shortcut: https://support.apple.com/guide/iphone/use-and-customize-the-action-button-iphe89d61d66/ios
- Widgets/Live Activities inactive when locked: https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities
- Camera Control: https://support.apple.com/guide/iphone/iph3940f00d2/ios ; locked camera limits https://developer.apple.com/documentation/lockedcameracapture/creating-a-camera-experience-for-the-lock-screen
- Side button: https://developer.apple.com/documentation/appintents/launching-your-voice-based-conversational-app-from-the-side-button-of-iphone ; entitlement (iOS 26.2+): https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.side-button-access.allow
- **EU side button:** no developer feature found. Apple's page still says Japan only. In June 2026 Apple held Siri AI back from EU iPhones, blaming the DMA: https://www.apple.com/newsroom/2026/06/due-to-dma-siri-ai-delayed-in-eu-for-ios-27-and-ipados-27/ . We found no Commission decision that opens the side button.
- Back Tap: https://support.apple.com/en-us/111772 ; locked behaviour conflict: https://iphonelife.com/content/how-to-turn-use-iphone-back-tap
- Vocal Shortcuts: https://www.cultofmac.com/how-to/vocal-shortcuts
- AirPods: https://support.apple.com/guide/airpods/devc2c0f438a/web
- Siri "Extensions" for third-party chatbots in iOS 27 were reported before launch; we could not confirm they shipped. https://thenextweb.com/news/apple-siri-extensions-third-party-ai-missing-wwdc

## 2. What the app can do after it understands you

### Silent once permission is granted
- **Reminders and calendar** (EventKit): full create/edit/delete after one permission. Write-only calendar access exists. [Apple] https://developer.apple.com/documentation/eventkit/accessing-the-event-store . Saving while locked: not documented on the pages we read, test it. [Ours]
- **Timers and alarms** (AlarmKit, iOS 26+): break through silent mode and Focus, show on Lock Screen, Dynamic Island and Watch. They belong to our app, not the Clock app. A countdown needs a widget extension. [Apple] https://developer.apple.com/documentation/alarmkit/scheduling-an-alarm-with-alarmkit
- **Music** (MusicKit): `SystemMusicPlayer` controls the Music app; keeps playing after our app goes away. Needs permission; catalogue playback generally needs a subscription. [Apple] https://developer.apple.com/documentation/musickit/systemmusicplayer

### Works only with our app in front
- **HomeKit**: Apple support engineers say background access isn't supported; fails with HMError 80 when the intent runs in the widget process. One thread says it works from the main app process if still alive. [Dev, extract] https://developer.apple.com/forums/thread/850391 , https://developer.apple.com/forums/thread/779354

### Needs a tap
- **iMessage/SMS**: Apple's compose sheet, "present it for a person's approval". [Apple] https://developer.apple.com/documentation/messageui/mfmessagecomposeviewcontroller . The app must be on screen, so from a locked phone: unlock, then tap Send. EU-only exception for a default SMS app (SMS/MMS/RCS, not iMessage): https://developer.apple.com/documentation/telephonymessagingkit
- **Calls**: system confirmation, except a default dialer app, whose entitlement is EU-only for testing/behaviour. [Apple] https://developer.apple.com/documentation/livecommunicationkit/preparing-your-app-to-be-the-default-dialer-app

### Impossible directly
- **Wi-Fi/Bluetooth on or off**: "no supported way" per Apple staff. [Dev, extract] https://developer.apple.com/forums/thread/749943 ; API overview https://developer.apple.com/documentation/technotes/tn3111-ios-wifi-api-overview
- **Tapping around in other apps**: no API. [Ours, from the sandbox model and the Q&A below]
- **Calling another app's App Intents**: put to Apple engineers at WWDC26. They did not offer an API and pointed to Siri/the system orchestrator and Transferable data. [Apple] https://developer.apple.com/videos/play/wwdc2026/8011/ (8:18)

### Running a user's Shortcut
- By URL: `shortcuts://x-callback-url/run-shortcut?name=…&input=text&text=…&x-success=…`. Passes text in, returns text out, but **opens the Shortcuts app** and bounces back. [Apple] https://support.apple.com/guide/shortcuts/use-x-callback-url-apdcd7f20a6f/ios
- `RunSystemShortcutIntent` (new in iOS 27) runs a chosen shortcut or app **only from a widget button** the user configured; "doesn't provide functionality in other contexts". Voice can't pick it. [Apple] https://developer.apple.com/documentation/appintents/runsystemshortcutintent

### The trick: put our app inside a Shortcut
Action button → user's Shortcut → our "Listen" action (records, transcribes, returns e.g. `message | Priya | I'm late`) → `If / Otherwise If` → Apple's own Send Message, Set Wi-Fi, Start Timer, etc.
- Returning a result to later steps is a shipped pattern: Wispr's "Quick Dictation to Clipboard" returns its transcript to Shortcuts. [Dev] (same Wispr link)
- iOS 27 added `Otherwise If` and group chats in Send Message. [Apple] https://support.apple.com/en-us/149045
- `Set Wi-Fi` exists as an action. [Dev] https://appleinsider.com/articles/23/03/13/how-to-save-iphone-battery-by-automatically-turning-off-wi-fi-in-ios-16
- Send Message has a "Show When Run" switch; turning it off is meant to skip the sheet, though one user reported it still showed. **Not verified on iOS 27, and unclear when locked.** https://discussions.apple.com/thread/254882796
- Cost: user installs one shared Shortcut from an iCloud link. [Ours: this is the only route we found to a no-tap iMessage and Wi-Fi toggles.]

## 3. Dictation keyboards

Apple's written rule: no mic for keyboards, even with Full Access (the full-access list keeps every limit in the basic list). An Apple engineer repeated this in Nov 2026 and said they knew of no later public API. [Apple] https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard , https://developer.apple.com/forums/thread/854736

**Old way (until Nov 2026).** Tap mic → keyboard opens its own app → app starts a background audio session → user swipes back → keyboard sends start/stop through shared storage. Apple confirmed opening your own app from a keyboard is allowed, gave sample code, and said there is no API to send the user back. Needs Full Access since iOS 26. https://developer.apple.com/forums/thread/812091
- Feel: a visible app flip on first use, then quick while the session lasts. Wispr keeps it 5 minutes by default (choices from Immediately to Never). A Dynamic Island pill stays. https://docs.wisprflow.ai/articles/3634682593-why-the-orange-dot-or-mic-indicator-stays-on-after-dictating-ios
- iOS 26.4 made it worse by hiding which app the keyboard is in. https://cultofmac.com/news/third-party-voice-typing-iphone-finally-works-way-should

**New way (since 19 Nov 2026).** The keyboard holds a 1×1 pt nearly invisible web view and asks it for the mic. WebKit records in its own process and passes audio back. Raycast shipped first (v1.5.5); Wispr Flow, Superwhisper, Aqua Voice and others followed within hours; Diction two days later.
- Open code, MIT, public APIs only, about 200 lines: https://github.com/stephancill/ios-keyboard-dictation
- KeyboardKit confirms it works, and expects Apple may disable it and reject updates: https://keyboardkit.com/blog/2026/11/20/raycast-has-solved-keyboard-dictation-without-main-app-round-trip
- We found no report of Apple blocking it as of 24 Dec. Raycast was still shipping keyboard updates on 18 Dec. https://www.raycast.com/changelog/ios
- Feel: tap, short buzz, speak, tap the tick, text appears. No app flip. Wispr falls back to the old way in Lockdown Mode or when it can't record in place.
- Limits: only where a text field is open; not in secure fields; needs Full Access and mic permission granted in the app first.

For "tools", a keyboard is the wrong main surface: it only appears in text fields, and rule 4.4.1 says it must provide typing and work without Full Access. It is a good second surface for "write this reply". [Ours]

## 4. Memory and background limits

| Where | Limit | Basis |
|---|---|---|
| Main app | No official number. 3072 MiB reported in one iOS 27.0.1 crash report (forum post seen only in a search extract, exact thread not pinned down); ~6 GB ceiling reported with the increased-memory entitlement on 12 GB phones | [Dev, extract] https://developer.apple.com/forums/thread/834805 (6 GB figure) |
| Keyboard | Apple: limited, varies by model, killed if exceeded. Reports range 30–48, 50 and 120 MB | [Apple] https://developer.apple.com/documentation/uikit/creating-a-custom-keyboard + [Dev, extract] |
| Widget extension | 30 MB in crash logs | [Dev, extract] https://developer.apple.com/forums/thread/842805 |
| App Intents extension | No number found. Old SiriKit intents extensions: 30 MB (Apple staff) | [Dev, extract] https://developer.apple.com/forums/thread/655189 |

The increased-memory entitlement does not lift extension limits, per Apple staff. [Dev, extract] https://developer.apple.com/forums/thread/779756

So a 30–600 MB model belongs in the **main app process**. Intents can run there without opening the app (`LiveActivityIntent`, or `allowedExecutionTargets = .main` on iOS 27). https://developer.apple.com/documentation/appintents/intentexecutiontargets

Time and chip limits
- An intent has **30 seconds**. `LongRunningIntent` (iOS 27) extends it but needs progress updates and shows a Live Activity. [Apple] https://developer.apple.com/documentation/appintents/longrunningintent
- **iOS 27 blocks background Neural Engine use** without the Background Inference entitlement, for Core AI, Core ML and MPSGraph, whether or not a background task is running. Neural Engine memory now counts against the app. [Apple] https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes , https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference
- GPU in the background also needs an entitlement and a supported device. [Apple] https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.gpu
- CPU in the background is not covered by those rules, so a tiny tool model on CPU is the safe default. [Ours]
- Loading cost: one crash report shows a speech model loading on the launch path during a failed Action button start. Start the mic first, load models after. https://github.com/irtazahashmi/ironpet/issues/964

Free models that dodge the memory problem
- Apple's `SpeechTranscriber` (iOS 26+) "does not increase the app's size or memory usage". [Apple] https://developer.apple.com/videos/play/wwdc2025/277/ . Background behaviour on iOS 27: not documented on what we read, test it.
- Apple's on-device language model is not loaded into the app's memory, so it can be used from extensions. [Dev, extract, Apple staff] https://developer.apple.com/forums/thread/833575 . But it needs an Apple Intelligence device and is throttled in the background under heavy load. [Apple] https://developer.apple.com/videos/play/wwdc2026/8011/ (13:26). A tiny model of our own covers older phones and avoids that throttle.

## 5. Best design [Ours, built from the above]

Press and hold the Action button (or tap a Lock Screen control on phones without one). An intent that is both `AudioRecordingIntent` and `LiveActivityIntent` runs in the main app process without opening the app; mic starts first, Live Activity shows "Listening". Apple's SpeechTranscriber streams text; recording stops itself on silence, so no second tap and no Face ID. A tiny tool model, already loaded or CPU-only, turns text into one action. Reminders, calendar, timers, alarms and music run silently and the Live Activity shows the result with Undo. Messages, calls and HomeKit open the app at a filled-in screen for one tap. Ship an optional shared Shortcut that wraps the same intent, for no-tap messages and Wi-Fi/Bluetooth. Add the keyboard later, as an extra.

Test on a real iPhone first, in this order
1. Cold start after force-quit, locked, on iOS 27.2/27.3: time from press to mic live.
2. Whether SpeechTranscriber and our model run in the background with no entitlement.
3. Saving a reminder and an alarm while locked.
4. The Shortcut route: Send Message with "Show When Run" off, unlocked and locked.

### App Store risks (rules: https://developer.apple.com/app-store/review/guidelines/)
- **2.5.14**: clear consent and visible sign when recording. The Live Activity helps.
- **2.5.4**: background audio only for its intended purpose. Don't keep the mic session open just to stay alive.
- **2.5.1**: public APIs used as intended. The keyboard web view is the exposed part.
- **4.4.1**: keyboard must type, work without Full Access, and not open other apps.
- **5.2.5**: don't look like Siri or another Apple product.
- **2.5.9**: don't change what system buttons do. Offering an intent the user assigns is Apple's own documented route.
- **Business risk, not review:** iOS 27's Siri AI already covers much of this on supported phones outside the EU.

## Not settled
- Real press-to-mic delay in milliseconds. Nobody publishes it.
- Whether Apple will close the keyboard loophole.
- Whether the Background Inference entitlement is open to every developer account.
- Apple Watch cold mic start.
- Silent iMessage through Shortcuts on iOS 27.
