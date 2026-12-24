# File job timings

Measured 24 Dec 2026 on a Mac with an A18 Pro and 8 GB, macOS 27.0. Uses only what macOS ships with. Seven runs each, with the Mac fairly quiet but not idle.

| Job | First run | Typical (median) | Slowest | Result |
|---|---|---|---|---|
| Zip a folder of 3 photos | 257 ms | 264 ms | 266 ms | 12,791 KB |
| Unzip it | 66 ms | 66 ms | 69 ms | 3 files |
| Photo to JPEG | 83 ms | 53 ms | 83 ms | 4,263 KB to 2,441 KB |
| Photo to under 500 KB | 217 ms | 229 ms | 231 ms | 472 KB, full size kept |
| Photo to PDF | 193 ms | 186 ms | 193 ms | 1 page |
| Merge 3 one-page PDFs | 246 ms | 249 ms | 251 ms | 3 pages |
| Shrink a one-page photo PDF | 63 ms | 61 ms | 63 ms | 3,451 KB to 113 KB |
| Copy the text from an image | 420 ms | 167 ms | 420 ms | 30 of 30 lines exactly right |

Timed separately, with a different script that isn't included here:

| Job | Typical (median) | Slowest |
|---|---|---|
| Word to plain text, 33 pages (7 runs) | 61 ms | 111 ms |
| Word to PDF, 33 pages, simple layout (5 runs) | 268 ms | 641 ms |

## Limits
- One Mac and one photo, 4,032 x 4,032 pixels, made from a macOS desktop picture. A detailed camera photo may take longer.
- The text image was clean, printed English. Photos of paper will do worse.
- Times cover the job only, not hearing the request or picking the job.
- On a very busy Mac everything was slower. Zipping took 1.4 seconds, and the very first text recognition took 124 seconds.
- The built-in PDF filter cut the photo from 4,032 to 892 pixels wide. That's too much for printing.
- Video wasn't tested.

## Run it
```sh
swiftc -O filejobs.swift -o filejobs
./filejobs "/System/Library/Desktop Pictures/iMac Blue.heic"
```
It works in a temporary folder and removes it at the end.
