# Raymarch: how the launcher is fast, how it matches words, what it can control

Read from source on 24 Dec 2026 at commit 25755c2 (23 Dec 2026), v0.1.356. MIT licence, 47 stars, first commit 3 Dec 2026.
Speed numbers come from the full commit log (356 commits).
Nothing from the repo was built or run. Dictation is covered in ../speech/raymarch-dictation.md.
Paths: `R/` = Sources/Raymarch, `C/` = Sources/RaymarchCore.
**[measured]** = timed on our test Mac (A18 Pro, 8 GB, macOS 27.0). **[untested]** = general knowledge, not from the repo and not tested.

## Short version
- The speed comes from doing the work before the key press. The hidden window is already searched, laid out and drawn.
- Author's figures (4 Dec, 111 apps, Apple silicon): open 0.42 ms, keystroke to drawn frame 0.5 ms, one search 5 µs. Stated bar: well inside one 120 Hz frame, 8.3 ms. These are Raymarch's own work only, not the full key-to-screen time.
- Default matching is plain fuzzy text over names. Meaning search and AI chat are optional, off by default, and need a separate local model server.
- It does NOT toggle Wi-Fi, Bluetooth or dark mode, and has no reminders, timers, calendar, volume or brightness.
- Outside programs cannot trigger its commands. There is no URL scheme, socket, message port or CLI "run" option.

## 1. Speed techniques

### Before the key press
| Trick | Where |
| --- | --- |
| Window is created once and kept. Each close schedules a "prewarm" that searches, lays out and draws the empty list into the hidden window. Opening only has to show it. | R/LauncherPanel+Hotkeys.swift:7-26; R/AppDelegate.swift:93-101; R/AppDelegate+Bench.swift:177-183 |
| If the window is already the right size and place it is not moved, so its drawn pixels are kept | R/LauncherPanel+Showing.swift:39-46 |
| Carbon global hotkey: no permission needed, no event tap. Key repeat is ignored while held | R/HotKey.swift:4, 13-15, 54 |
| Opening does one file check on the config, then a check of 4 shortcut-import files. No app scan | R/AppDelegate+Actions.swift:91-98; R/AppDelegate+Hotkeys.swift:119-128 |
| Apps are rescanned only when macOS reports a folder change, or the index is over 10 minutes old, off the main thread | R/AppDelegate+Hotkeys.swift:120-174 |
| Icons are pre-rendered at row size in the screen's own colour space, kept in memory and on disk, and loaded in parallel | R/IconCache.swift:5-10, 109-115 |
| Slow start-up work (login item service) is pushed after launch | R/AppDelegate.swift:102-104 |

### On each keystroke
| Trick | Where |
| --- | --- |
| One prepared catalogue: names lowercased once into one flat byte array with offsets. A search allocates only its result | C/AppIndex.swift:235-266 |
| 64-bit letter mask per name rejects impossible matches before scoring | C/AppIndex.swift:137-141, 246-247, 309 |
| Score, length and position packed into one 64-bit number, so ranking is a plain integer sort | C/AppIndex.swift:270-281 |
| Substring scan checks 16 positions at once (SIMD), for clipboard, Unicode names and settings keywords | C/ByteSearch.swift:16-32 |
| Only the ~12 visible rows are ever built, even for 150,000 results | R/PanelItem.swift:129-168; Tests/RaymarchSecurityTests/LauncherPerformanceTests.swift:8-21 |
| Rows redraw only if their content changed. Unchanged rows are slid into place | R/RowView.swift:56-58, 276-286; R/LauncherPanel+Results.swift:112-142 |
| Moving the selection moves one highlight view and redraws no rows | R/LauncherPanel.swift:97; R/LauncherPanel+Results.swift:101-110 |
| Row pixel caches: 8 MB left side, 4 MB right side. Shaped text lines cached, up to 4,096 | R/RowView.swift:50, 163-164 |
| Rows are drawn into plain 8-bit bitmaps rather than AppKit's shared backing store | R/RowView.swift:478-482 |
| Autocomplete, spelling, Writing Tools and AutoFill are off in the search field (mainly to stop stray popups) | R/LauncherPanel.swift:64-84; R/main.swift:10-14 |

### Anything slow is shown later
- Files: Spotlight query on a background queue; the previous query is cancelled. The old answer stays on screen, narrowed, until the new one lands (R/FilesExtension.swift:7-9, 60-98, 137-195).
- Meaning search: last rows stay until the new ones arrive (R/SemanticExtension.swift:26-27, 63-71).
- AI answers: streamed; redraw at most every 50 ms (R/AskExtension.swift:142-151).
- Script "search" mode waits for a 150 ms typing pause and runs one query at a time (R/ScriptCommands.swift:164-187).
- Disk writes go to one low-priority queue (R/AppDelegate.swift:24-25).
- Slow apps get a 0.5 s limit when focus is handed back; the macOS default is 6 s (R/LauncherPanel+Showing.swift:117-119).

### Numbers that exist (all the author's; we did not run the benchmark)
Target, from the README at commit 883026b (4 Dec 2026): "every keystroke is searched and drawn well inside a single 120 Hz frame (8.3 ms)". The section is no longer in the README.

| Operation (README 883026b, 111 apps) | Median | p95 |
| --- | --- | --- |
| Search one query | 5 µs | 8 µs |
| Keystroke to drawn frame | 0.5 ms | 0.7 ms |
| Move selection to drawn frame | 0.08 ms | 0.4 ms |
| Page down, every row new | 0.45 ms | 0.76 ms |
| Open the panel | 0.42 ms | 0.57 ms |
| Idle memory | about 23 MB | |

| Before and after the main rewrite (commit e53bb2c, main-thread CPU time) | Before | After |
| --- | --- | --- |
| Search "s" | 347 µs | 7 µs |
| Whole list | 314 µs | 4 µs |
| Keystroke to frame | 2.0 ms | 0.55 ms (0.39 is Apple's own text field) |
| Move selection | 1.36 ms | 0.09 ms |
| Open | 1.9 ms | about 0.4 ms |

How to read these: they are CPU time on the main thread, with the window off screen (R/AppDelegate+Bench.swift:10-13). They leave out hotkey delivery, the window server and the display. They date from 4 Dec, before most extensions and the 19 Dec speed work.

Other measured costs from commits:
- Looking up every running app's path on each redraw cost about 30 ms per keystroke; now tracked by notification (c836c36).
- System Settings search: 3 ms per query down to 0.2 ms with a prepared index (53a67fe).
- Large images: 70 to 100 ms on the main thread, moved off it (f503329; R/ClipboardMonitor.swift:5-6; R/DetailView.swift:162).
- Unicode index: about 130 MB down to about 10 MB, same speed (f882580).
- **Trap to avoid:** the hidden prewarm search restarted background polling after every close, which started about 14 processes a second and used 3% of a CPU all day (f503329). Prewarm must not start repeating work; the `warming` flag exists for this (R/Extension.swift:97-99).

The benchmark design is worth copying: 20 warm-up rounds, up to 400 timed rounds, median and p95, CPU and wall time side by side (R/AppDelegate+Bench.swift:20-36). Speed commits: c836c36, e53bb2c, 53a67fe, f503329, c62208e, 4ddc4a1, 9f99b3e, a18e33c.

## 2. How loose wording becomes an action

Order of layers. Only the first runs by default.

1. **Fuzzy text match (default).** Whole-start = 3000, word-start = 2000, inside = 1000, scattered letters = up to about 500, words in any order = 1 to 301 (C/AppIndex.swift:93-196). A space also matches `: - _ . /`.
2. **Usage boost.** Up to +900, fading by half every 3 days. It stays under the 1000 gap, so it reorders within a tier but does not beat a better kind of match in the top tiers (C/UsageStats.swift:14, 41-46).
3. **Your own aliases.** An exact alias always comes first (R/AppDelegate+Catalog.swift:97-101).
4. **Meaning search (off by default).** `embeddinggemma-2-bf16` through a local OpenAI-style server such as oMLX at 127.0.0.1:8000 (C/Config+DefaultTOML.swift:573-586).
   - Each command has a hand-written description packed with other words people use, e.g. caffeinate: "keep awake, prevent sleep, like coffee" (C/CommandDescriptions.swift:3-85). This list is the real synonym table.
   - Vectors are made once and cached on disk. The typed text is embedded from 3 characters, with 500 answers kept in memory (R/SemanticExtension.swift:63-71, 130-152).
   - A match shows only if it is 3 standard deviations above its group's average, so nonsense finds nothing (C/Embeddings.swift:114-135).
   - Results are only listed below name matches. They never run on their own.
5. **Fallback commands.** Chosen commands always appear last and receive the typed text (C/Config+DefaultTOML.swift:56-62; R/AppDelegate+Catalog.swift:123-126).

Not what the names suggest:
- `SynonymSearch.swift` is a thesaurus feature that copies a word. It is not used to match commands (C/SynonymSearch.swift:3-18).
- `ActionSearch.swift` only filters the ⌘K menu (C/ActionSearch.swift:1-12).

Natural-language maths (off by default) is hand-written parsing with no model: dates, units, currencies (C/NaturalCalc.swift:36-60). Rates come from open.er-api.com, at most twice a day (R/NaturalCalcExtension.swift:16-17). Plain arithmetic is separate and on by default.

LLM use:
- `ai:ask`: one question to a local chat model, default `Qwen4-35B-A3B-oQ4e-mtp`, off by default. It answers in text and cannot call tools (C/Chat.swift:8-27; C/Config+DefaultTOML.swift:554-571). That model is far too big for an 8 GB Mac.
- "Nothing leaves the Mac" holds only while the URL is local. Any http(s) address is accepted (C/Chat.swift:11-12).
- `ai:self_modify`: starts a cloud coding agent to edit Raymarch's own source (C/Config+DefaultTOML.swift:296-304).
- **Removed `spotify:ai`** (added 14 Dec in e635ac0, removed 23 Dec in 69eb897, no reason given). The best pattern here for a tiny model: show it 37 numbered moods, let it answer with one number (max 16 tokens), check the number locally, fall back to keyword matching if the server fails, and never run anything the model wrote.

## 3. Built-in tasks and the macOS mechanism

On by default: symbols, raymarch, clipboard, dictionary, files, calculator, brew, screenshot, airdrop, bluetooth. Everything else below marked (off) must be turned on.

**System**
| Task | Mechanism | Where |
| --- | --- | --- |
| Sleep, restart, shut down | Apple Event straight to loginwindow. Sleep waits for key release plus 150 ms. It replaced `pmset sleepnow`, which left the display on and let a touch wake the Mac (9170a67) | R/LuaAction.swift:31-38; plugins/macos/*.lua |
| Empty Trash | AppleScript to Finder, run in process | plugins/macos/empty_trash.lua:2 |
| Keep awake | IOKit power assertion | R/Caffeinate.swift:20-36 |
| Process and port lists, kill | `ps`, `lsof`, signals; osascript for an admin retry | R/ProcessMonitor.swift:218-252 |
| Open any System Settings pane or option (off) | Reads Apple's own settings search terms, then `x-apple.systempreferences:` URL | C/SystemSettings.swift:30-66 |
| Click any menu item of the front app (off) | Accessibility | R/MenuBarExtension.swift:118-138, 153-206 |

**Devices**
| Task | Mechanism | Where |
| --- | --- | --- |
| List and join Wi-Fi (off) | CoreWLAN, public. A scan takes a few seconds | R/WiFiExtension.swift:112-130, 318-329 |
| Turn Wi-Fi ON, only when it is off | CoreWLAN `setPower(true)` | R/WiFiExtension.swift:237-246 |
| Connect or disconnect a paired Bluetooth device | IOBluetooth, public | R/BluetoothExtension.swift:148-157 |
| Bluetooth battery levels | `system_profiler` | R/BluetoothExtension.swift:159-174 |

**Apps and files**
| Task | Mechanism | Where |
| --- | --- | --- |
| Open, quit, force quit, restart apps | NSWorkspace, NSRunningApplication | R/AppDelegate+Catalog.swift:184-188; R/AppDelegate+Actions.swift:26-53 |
| Find files; PDFs (off) | Spotlight MDQuery | R/FilesExtension.swift:162-195 |
| Last download, last picture (off) | Folder scan, then reveal in Finder | R/DownloadsExtension.swift:28-68 |
| Homebrew install, remove, upgrade | `brew` CLI | R/BrewInstaller.swift:26-60 |
| Uninstall app with its files (off) | Trash, brew, Finder for admin | R/UninstallExtension.swift |
| Steam games (off) | `steam://` URL | plugins/steam/games.lua:25 |

**Text and screen**
| Task | Mechanism | Where |
| --- | --- | --- |
| Clipboard history (200 items, encrypted) | Checks the pasteboard every 0.5 s | R/ClipboardMonitor.swift:147; C/Config+DefaultTOML.swift:314-318 |
| Paste, type out the clipboard | Synthetic key events | R/AppDelegate+Actions.swift:66-81 |
| Screenshot screen or area | `screencapture` CLI | R/ScreenshotExtension.swift:55-111 |
| Copy text from the screen | `screencapture` plus Apple Vision, on device | R/ScreenshotExtension.swift:74-84, 120-131 |
| Dictionary, thesaurus | Public call, plus hidden DictionaryServices calls for the thesaurus | R/Dictionary.swift:5-8, 63-77 |
| Colour picker | NSColorSampler | R/ColorPicker.swift:25-40 |
| Emoji, Unicode | Built-in table | C/SymbolData.swift |

**Sharing and media**
| Task | Mechanism | Where |
| --- | --- | --- |
| AirDrop send | NSSharingService | R/AirDropExtension.swift:38-48 |
| AirDrop who-can-send | `defaults write` plus restarting sharingd | R/AirDropExtension.swift:144-157 |
| Send to phone or devices (off) | `tailscale file cp` | plugins/taildrop/send.lua:25 |
| Spotify play/pause only (off) | AppleScript `playpause` | plugins/spotify/play_pause.lua:2 |
| Play a Spotify playlist (removed) | Raw Apple Event to Spotify's process; skips compiling a script and can stay hidden | git show 69eb897^:Sources/Raymarch/SpotifyPlayback.swift |

Also: passwords (closed-source vault plugin, KeePassXC), saved links, coding-agent lists (Rex, Herdr).

### Missing from Raymarch (searched the whole source)
Wi-Fi off, Bluetooth on/off, dark mode, Focus, volume, brightness, reminders, timers, alarms, calendar, notes, messages, Apple Music, next/previous track.

### What to use for those
| Task | Fastest route | Reliable fallback | Permission |
| --- | --- | --- | --- |
| Wi-Fi on/off | CoreWLAN `setPower` in process (Raymarch uses it for "on") | `networksetup -setairportpower en0 off` | None expected; Location only for network names |
| Bluetooth on/off | `IOBluetoothPreferenceSetControllerPowerState`, undocumented | Open the settings pane | Bluetooth |
| Dark mode | SkyLight `SLSSetAppearanceThemeLegacy`, private | AppleScript to System Events | None / Automation |
| Spotify, Apple Music | Apple Event to the running app | AppleScript | Automation, once per app |
| Any player | MediaRemote `MRMediaRemoteSendCommand`, private | Media key event | None / Accessibility |
| Volume | CoreAudio in process | `osascript -e 'set volume output volume 40'` | None |
| Brightness | DisplayServices `DisplayServicesSetBrightness`, private | Brightness key event | None / Accessibility |
| Reminders, calendar | EventKit in process | AppleScript to Reminders (slow) | Reminders, Calendars |

Apart from the Wi-Fi "on" and Spotify rows, this table is **[untested]**. We checked only that the private functions exist on macOS 27.0. We did not call any of the "set" ones, so each needs a quick test from a signed app before we rely on it.

### Cost of each route **[measured]**, median of 12-20 runs, read-only calls, other jobs running
| Route | Time |
| --- | --- |
| In-process call (read light/dark) | 0.04 ms |
| Start a tiny program | 2.3 ms |
| Start Lua, as a Raymarch Lua command does | 7.3 ms |
| Start a login shell, as `[scripts]` do | 7.4 ms |
| `defaults read` | 11 ms |
| `networksetup` read | 61 ms |
| `osascript` doing nothing | 63 ms |
| `osascript` reading the volume | 715 ms, very noisy (307 to 3,051) |

Lesson: call macOS from a resident app. Never start osascript for a common task.

## 4. Extending it

Three kinds, and only the first is open to us without a fork:
1. **Lua file or shell script (no fork).** Drop a `.lua` file in `~/.config/raymarch/commands/`, or add `[scripts.<id>]` (docs/reference.md:50-59, 115-150; C/ScriptCommand.swift:34-86). Live reload. A new process starts on every run (C/ScriptRunner.swift:19-93).
2. **Built-in extension (needs a fork).** A Swift class in a fixed list (R/Extension.swift:29-57; R/AppDelegate.swift:121-140).
3. **"Plugin" programs (needs a fork).** raymarch-vault and raymarch-transcribe are separate programs, but the launcher has a hand-written client for each (R/VaultClient.swift:5-36). There is no general plugin protocol.

Limits of a Lua or shell command for a voice or tool-calling layer:
- Input is one string. No typed arguments, so `{name, arguments}` must be handled inside our script (C/ScriptRunner.swift:26; C/LuaCommands.swift:80).
- A result row can only copy text or open an http(s) link (C/ScriptCommand.swift:98-118). It cannot run a Raymarch command.
- No key-release event, so no hold-to-talk (R/ScriptCommands.swift:26-37 sets none; built-ins have R/Extension.swift:16-17).
- Nothing outside can call Raymarch's own commands. We would have to rebuild every action ourselves.
- No resident process, so a model must live in our own background app anyway.

What does work today with no fork: a script set as a fallback command. The user opens Raymarch, types or dictates into the box, presses Return, and the script sends the text to our own local service, which picks a tool and does it. Overhead is about 7 ms plus the request plus the model.

Verdict: **build separately.** Ship a small Raymarch Lua command later as a free extra way in. The licence is MIT, so the search index, prewarm pattern, Wi-Fi and Bluetooth code can be reused with credit.

Why not a fork: 356 commits in three weeks, so a fork would drift quickly, and the parts we need (voice trigger, typed tools, toggles, reminders, phone) are the parts it lacks.

## 5. Permissions
| Permission | Needed for | Where |
| --- | --- | --- |
| None | Hotkey, search, opening apps, calculator, colour picker | R/HotKey.swift:4; R/ColorPicker.swift:4-5 |
| Accessibility | Paste, type out, menu search, reading selected text, returning focus reliably, listening for other apps' shortcuts | R/AppDelegate+Actions.swift:66-72; R/MenuBarExtension.swift:74-78; R/SelectedText.swift:10-14; R/ReminderWatcher.swift:18-29 |
| Screen Recording | Screenshots, text from screen | R/ScreenshotExtension.swift:32-53 |
| Automation (per app) | Finder, Spotify | scripts/bundle.sh:55 |
| Bluetooth | Device list | scripts/bundle.sh:56 |
| Location | Wi-Fi names only | R/WiFiExtension.swift:8, 59 |
| Microphone | Dictation | scripts/bundle.sh:60 |
| Notifications | Script output as a notification | R/ScriptCommands.swift:224-236 |
| Keychain, admin prompts | Clipboard key; copying a Wi-Fi password; killing system processes | R/ClipboardMonitor.swift:31-47; R/WiFiExtension.swift:208-222; R/ProcessMonitor.swift:248-252 |

Unclear from source: whether macOS asks for Automation when it sends sleep or restart to loginwindow.

Lesson: macOS ties grants to the app's signature. An ad hoc signed build loses its permissions on every install (scripts/bundle.sh:5-8). Sign with a fixed certificate from day one.

## What to copy
1. Resident app, Carbon hotkey, window drawn before it is needed.
2. Ladder: exact alias, fuzzy text, meaning search, tiny model. Stop at the first confident answer; most commands should never reach a model.
3. Hand-written descriptions with the words people actually say. Cheap, and they serve both meaning search and tool prompts.
4. Have the model choose from a numbered local list; validate; never run its text.
5. Write the benchmark on day one, with median and p95, from key press to action done. Raymarch's stops at the drawn frame and never times the action itself.
