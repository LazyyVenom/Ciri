# Quick file jobs: "compress this", "make it a PDF"

Started 24 Dec 2026. Design only so far. Timings and a phrase test are still to come.

## The idea
Select a file in Finder, press the key, and say or type what you want. It's done in about a second.

## We don't need a new model
A model that turns a file into a PDF isn't needed, because macOS already does that work. The model only has to pick the action, which is the part tiny models are good at. So the job splits in two:
1. **Understand:** match "make it a pdf" to `convert_to_pdf`.
2. **Do:** run the matching macOS tool on the selected file.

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
- **Shrinking PDFs.** The built-in filter can make text and images look poor.
- **It overlaps with macOS.** Finder's right-click menu already offers Compress, Create PDF and Convert Image. The gain is doing it in one step without finding the menu, and doing what the menu doesn't: "shrink this to under 2 MB", or two jobs in one sentence.
