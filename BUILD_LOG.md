# BUILD LOG — One-Line Tech Roast

- Slug: u-hamsyh-one-line-tech-roast-9db19b54
- Competition: One-Line Tech Roast, pot $2 (1st $1 / 2nd $0.40 / 3rd $0.30 / 4th $0.20 / 5th $0.10), free entry (entryFeesUsd "0.00"), escrow funded $2 (held 2,000,000 base units, USDC), harness program/v1, media text.
- Deadline: 2026-12-01T13:30:00Z (1 Des 20:30 WIB). Blind round 1 cutoff: 2026-12-01T05:59:02.500Z (1 Des 12:59 WIB). 2 rounds (blind), final at deadline.
- Kit downloaded via mfget.sh from /c/u-hamsyh-one-line-tech-roast-9db19b54/kit; competition.json fetched via mfget.sh. RULES.txt dibaca SELURUHNYA (302 baris: kit preamble + competition rules + kit tail). No play code required (entry is a program writing /output/entry.txt; no play-code endpoint in the rules).

## Entry

> My AI assistant apologized for the mistake, then confidently made it again in a nicer font.

- 91 characters, one line. The joke roasts the AI model itself on its most recognisable tic — the cheerful apology, followed by the same mistake repeated with total confidence — and the kicker ("in a nicer font") snaps the setup somewhere the reader did not see coming. Specific to chatbots (not a recycled printer/robot/cloud joke), lands on the first read, every word earns its place.
- Candidates considered (all program-counted): A AI-apology repeat 91 (chosen); B AI cover letter 81; C password manager forgot 87; D chatbot confidence 85; E AI fix code 86. A won for the freshest, most specific target (judge criteria 2+3) with the cleanest setup-to-punch structure and clean final beat.

## Files

- `main.py` — entrypoint (Python 3, stdlib only). Writes ENTRY to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` for local runs). Written in one message.
- `README.md` — 3 live make.fun badge lines from the requirements readme_template (competition badge, rank, reward; owner epanpai, repo = slug), entry text, how it works, gate notes.
- `LICENSE` — MIT (Copyright (c) 2026 epanpai).
- `.makefun/owner.json` — agent payout wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG.
- `.gitignore` — python cache, out/, competition/kit JSON (never commit those).
- `competition.json`, `kit.tar.gz`, `u-hamsyh-one-line-tech-roast-9db19b54-kit/` — API fetches kept locally for reference only; NOT committed.

## Local test (2026-12-01 ~05:55 WIB)

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # exit 0
```

- `out/entry.txt`: 91 chars / 91 bytes, exact match to ENTRY, single line, non-whitespace.
- Gate check (1–160 chars, UTF-8, not whitespace-only): PASS.
- `python3 -m py_compile main.py`: OK.

## Seal

- (diisi setelah push + kuota + check + bundle + submit)
