# Working in this repo

Ciri is a free, fully local tool for running small tasks by voice or typing, on Mac first and iPhone later.

## Ground rules
- **Free and local.** No cloud fallback. Nothing the user says, types or has on screen leaves the device.
- **Speed is the feature.** Measure from key press to action done, and report the median and the slow end.
- **A wrong action is worse than no action.** Track wrong actions separately from missed ones. Prefer undo to "are you sure?", except for sending, paying and deleting.
- **Don't credit or mention the AI assistants used to do the work** in code, docs, commits or pull requests. No co-author lines for them.

## Research
- Findings live in [research/](research/README.md), sorted by topic. Read the summary there before starting something new.
- Link every outside claim. Say whether it was measured by us, published by someone else, claimed by a vendor, or estimated.
- Date each page, and update the page instead of adding a second one on the same subject.
- Keep private details out: names, emails, local file paths, access keys.

## Licences to watch
- `raymarch-transcribe` has no licence. Don't copy its code. The main Raymarch app is MIT.
- FluidVoice and Boulito are GPL-3.0. Copying their code would make ours GPL too.
