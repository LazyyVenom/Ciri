# Quick file jobs: "compress this", "make it a PDF"

Started 24 Dec 2026. Nothing is built. We timed the jobs themselves, and tested whether Needle 3 picks the right one.

## The idea
Select a file in Finder, press the key, and say or type what you want.

**It can be done in under a second.** Every job we timed on normal-sized files took about 0.05 to 0.27 seconds. Picking the job with Needle took about 0.08. The hard part is picking the right one.

| Job | Typical time |
|---|---|
| Photo to JPEG | 53 ms |
| Shrink a one-page PDF | 61 ms |
| Word to plain text, 33 pages | 61 ms |
| Unzip three photos | 66 ms |
| Copy the text from an image | 167 ms |
| Photo to PDF | 186 ms |
| Get a photo under 500 KB | 229 ms |
| Merge three PDFs | 249 ms |
| Zip a folder of three photos | 264 ms |
| Word to PDF, 33 pages, simple layout | 268 ms |

Full table and limits: [file job timings](../benchmarks/file-jobs/README.md).

## The model only picks the job
macOS already knows how to make a PDF or a zip, so no model has to do that. The model only has to work out which job was meant:
1. **Understand:** match "make it a pdf" to `convert_to_pdf`.
2. **Do:** run the matching macOS tool on the selected file.

## Can Needle 3 pick the right job?
On plain wording, yes. On anything else, not as it ships. We gave it 8 file tools with patterns and 34 typed phrases, all written by us.

| Type of phrase | Right |
|---|---|
| Plain ("make it a pdf", "zip this folder") | 15/16 |
| Casual ("pdf this", "squash this down a bit") | 4/10 |
| Should do nothing ("print this", "what is in this file") | 3/8 |

It picked the wrong job on 11 of the 34, and on 12 when we ran it again; the scores were the same both times. "Delete this file" picked unzip, and "this file is nice" picked zip. No file was touched, because the test only checks the choice. All the wrong picks scored below 0.7 confidence. We haven't counted how many right answers a 0.7 cut-off would also block.

What to do about it:
- **Use the selected file as a clue.** If one photo is selected, merging PDFs and unzipping are impossible, so don't offer them. This needs no model.
- **Train a small classifier on real phrases**, including many that should do nothing. See [understanding messy commands](../models/understanding-messy-commands.md).
- **Ask when unsure**, with the top three jobs as buttons.

The script is [run_file_actions.py](../benchmarks/needle-3/run_file_actions.py).

## First set of jobs

| Say | macOS tool |
|---|---|
| "compress this folder" | `ditto` |
| "make this photo smaller", "convert to jpg" | `sips` or Image I/O |
| "make it a pdf" (photos) | PDFKit |
| "merge these pdfs" | PDFKit |
| "shrink this pdf" | Quartz filter |
| "copy the text from this image" | Vision |
| "rename this to invoice march" | Finder / FileManager |
| "make this video smaller" | AVFoundation. Slower: depends on length |

## Rules
- Always write a new file next to the original. Never overwrite it.
- Show the new file and its size, with Undo.
- "Compress" is ambiguous: zip for folders and mixed files, a smaller copy for one photo, PDF or video.

## Hard parts
- **Word, Pages and web files to PDF.** A quick built-in conversion can change the layout. A faithful copy needs the original app, which is slower.
- **Shrinking PDFs.** The built-in filter took a photo PDF from 3,451 KB to 113 KB. It did that by cutting the photo from 4,032 to 892 pixels wide. That's fine on screen but poor for printing, so we need our own gentler setting.
- **First use of text recognition.** The very first run took 124 seconds on a very busy Mac. Later runs took 0.4 seconds, then 0.17. Load it before it's needed.
- **It overlaps with macOS.** Finder's right-click menu already offers Compress, Create PDF and Convert Image. The gain is doing it in one step without finding the menu, and doing what the menu doesn't: "shrink this to under 2 MB", or two jobs in one sentence.
