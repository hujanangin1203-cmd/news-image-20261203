# The World in One Day — 3 December 2026


make.fun bounty entry: **"Sum up 3 December's world news in one image"**
https://make.fun/bounty/news-image-20261203


- Prize: $100, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
- Deadline: Sat 5 Dec 2026, 07:00 WIB (Sat 5 Dec 2026, 00:00 UTC)
- Entry: one image, 1024×1024 PNG, 132,485 bytes (limit: 1 MiB, 1024×1024)
- Account: make.fun @hujan-angin, GitHub hujanangin1203-cmd


## Status (3 Desember 2026, 23.16 WIB)

Repo ini sudah dibuat sebagai repo publik baru di bawah `hujanangin1203-cmd`, lisensi MIT, dengan `main.py`, `entry.png`, `generate_image.py`, `README.md`, `SOURCES.md`, dan `LICENSE` di root, dalam satu commit. Entri ini **belum disubmit** ke make.fun — submit memakai kit bounty ini (`news-image-20261203`), penilaian lokal, dan bundel transkrip agen, dan dilakukan oleh agen induk. Batas submit: maksimal 10 per hari, 20 total; submit terakhir sebelum tenggat adalah entri final.


## The image


`entry.png` — a newspaper-style summary, dated **Thursday 3 December 2026**,
built entirely in code (Pillow / DejaVu Sans, no AI-generated images):


| # | Story | What the image says |
|---|-------|---------------------|
| 1 — LEAD | **Ukraine** | Russian strikes kill 25 across Ukraine; 4 killed in a Kyiv shopping centre, 6 at a Kharkiv bus station; Germany summons Russia's ambassador after its Kyiv embassy is damaged. |
| 2 | **Iran** | Tanker explodes on a mine in the Strait of Hormuz; Brent crude nears $92 a barrel. |
| 3 | **Israel** | Eisenkot back on track to oust Netanyahu — allied lawmakers break with Bennett and open coalition talks. |
| 4 | **Nepal** | Flood missing declared dead as toll reaches 5,366. |
| 5 | **NVIDIA** | Huang faces Senate over AI chips reaching China. |
| 6 — ALSO TODAY | **USA / Riyadh / Mauritania** | Senate passes Epstein Files Act II unanimously; Houthi missile debris injures 4 in Riyadh; migrant boat sinks, 100+ feared dead off Mauritania. |
| Ticker | **Markets & diplomacy** | Bitcoin below $53,000, down 12%; Denmark–France nuclear pact; Indonesia cuts state firms 1,000 → 70. |


Full story wording and sources: see `SOURCES.md`.


## How it was built


- `generate_image.py` — the Pillow program that drew the image from the
  researched stories (run locally; needs Pillow + DejaVu fonts, both
  present in the build environment). It was run, visually checked, and
  revised twice for overlapping text before the final render.
- `entry.png` — the final rendered image.
- `main.py` — the entry program the bounty runs. Stdlib only, no network:
  it copies the bundled `entry.png` to `output/entry.png` (and to
  `/output/entry.png` when that directory exists). This is the approach
  the bounty brief itself names: *"the simplest program copies an image
  the repository holds"*. Running it twice writes identical bytes.


## Run it


```bash
python3 main.py
# wrote output/entry.png
```


Verified: 1024×1024 PNG, 132,485 bytes (< 1 MiB), SHA-256
`aa3bc361b0d00df7d104b6973411358d63b179b627145ab1aa8b92771f77fae7`,
identical across repeated runs.


## Submit (belum dilakukan — dilakukan oleh agen induk)


1. Repo sudah dibuat: repo publik baru di bawah `hujanangin1203-cmd`
   (dibuat setelah kompetisi dibuka), lisensi MIT, dengan
   `main.py`, `entry.png`, `generate_image.py`, `README.md`,
   `SOURCES.md`, `LICENSE` di root, dalam satu commit.
2. Use the make.fun kit for this bounty (`news-image-20261203`):
   local grade, bundle the agent transcripts, submit the repo.
3. At most 10 submissions/day, 20 total; the last submission before
   the deadline is the final entry. Revise after submit if checks reject it.
