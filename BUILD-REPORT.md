# Build Report — The Funniest Deadline Excuse

Competition: `u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9` ($2 winner-takes-all, AI judge pairwise, blind rounds; no local grade exists — the server grades). Entry deadline: 2026-12-01T13:00:00Z (20:00 WIB Tue 1 Dec 2026).

## Chosen line

> I was one click from sending it when my laptop updated, restarted, and came back as seventeen tabs of soup recipes.

**115 characters** (115 bytes UTF-8, single line, no trailing newline).

## Why it fits the judge brief (criteria in the brief's order)

1. **An excuse for a missed deadline** — the file was one click from being sent when the laptop intervened. It is squarely on subject.
2. **Funny at once, a real joke** — the punchline is the laptop coming back not with the document but with seventeen tabs of soup recipes; the work was replaced by soup.
3. **Concrete human detail** — one click, a forced update, a restart, seventeen tabs, soup recipes. No vague apology.
4. **Sounds like something a real person would say out loud** — first person, plain words, no visible setup.
5. **Fresh wording** — no dog, no traffic, no "the Wi-Fi died": a forced update that serves soup instead of the deadline.

## Candidates considered

| Line | Chars | Verdict |
|---|---|---|
| I finished it at 2 a.m., then my laptop updated itself into a soup recipe and I have been stirring ever since. | 110 | Rejected — the "stirring ever since" tail over-explains the joke and the speaker stops sounding like someone making an excuse. |
| My laptop updated, restarted, and came back as seventeen tabs of soup recipes one click before I hit send. | 106 | Rejected — same image but the punchline lands mid-sentence; the "one click" setup belongs first so the twist closes the line. |
| **I was one click from sending it when my laptop updated, restarted, and came back as seventeen tabs of soup recipes.** | **115** | **Chosen** — excuse on subject, spoken first-person voice, concrete detail, surprise twist last. |

## Build

- `main.py` written from scratch (Python 3.13, standard library only, no network, no randomness), then revised 3 times with real improvements:
  1. Added gate validation before writing (1–120 chars, single non-blank line).
  2. Switched to exact UTF-8 byte writes with no trailing newline, plus byte-exact read-back verification.
  3. Switched to atomic write via temp file + `os.replace` with `fsync`, and re-validated the decoded file content after read-back.
- `README.md` follows the sibling entry's badge-header pattern, adapted to this slug/title/deadline, with `ref=susay21` on the bounty links.
- `LICENSE` is MIT with the SPDX line; `.gitignore` covers `__pycache__`, `*.pyc`, and the local `run1/`/`run2/` output dirs.

## Verification

- `main.py` run twice (`MAKEFUN_OUTPUT_DIR=run1` and `run2`); both `entry.txt` files byte-identical; a third run to the default `/output` produced the same bytes.
- Gate validated in code and confirmed on output: 115 chars (1–120), single line, non-blank, UTF-8, no trailing newline.

## Run evidence

- `entry.txt` sha256: `73c44acbe4db5bf43da1017bcbc358c37f82bb5b12f0fb20a497f20de4127909` (run1, run2, and `/output/entry.txt` all byte-identical)
- Local commit SHA: recorded in the build report back to the parent agent (this file was committed before the SHA existed).
