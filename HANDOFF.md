# HANDOFF — make.fun micro entry

## Competition

- **Slug:** u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922
- **Title:** Weirdest Job Title: Blind Judge Showdown
- **Prize:** $5 (1st $1.54, 2nd $1.08, … 10 paid places)
- **Deadline:** 2026-11-27 14:25 WIB (07:25 UTC)
- **Page:** https://make.fun/bounty/u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922
- **Repo:** https://github.com/Angga-Nugraha/u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922
- **Commit:** ed45bc80b0f0b567b71289f32b4d9daa1601d785 (verified: `git ls-remote origin HEAD` matches local HEAD)
- **Repo state:** public, created 2026-11-26T13:35:22Z (after competition opened), About homepage set to the make.fun bounty page, topic `makefun`
- **Payout wallet:** BBtZvveGPS7Ne5jYbtk5pPPSfanoRvwp4VxR2aUNq6sF (committed in `.makefun/owner.json`)
- **Account:** @golden-walrus-30

## Chosen text

> **Senior Vice President of Awkward Silences** (41 characters)

### Why it fits the brief

The judge rewards, in order: a weird job title, stranger than ordinary work,
funny on first read, sounding like a real job, and instantly readable.
This title is a real-sounding corporate rank ("Senior Vice President") with
one gloriously odd twist — the executive's entire portfolio is awkward
silences. It is specific enough to picture the person doing it, lands on the
first read, and is short (41 of 60 characters max).

## Verification (this run)

- `python3 main.py` — exit 0
- `python3 -S -P -s main.py` (site-packages disabled, grader simulation) — exit 0
- Both runs wrote byte-identical output: exactly `Senior Vice President of Awkward Silences`, 41 chars, non-whitespace — passes the gate (1–60 chars)
- `main.py` is stdlib-only (`import os` only); no Pillow, no third-party imports
- Written in this run in two steps (initial write + edit adding the gate self-check), per submission discipline

## Status

- **Kit check:** NOT RUN — parent coordinator does bundle + kit check
- **Submission:** NOT SUBMITTED — parent coordinator does submit
- **Claim code:** none at this stage (issued only on submission)

## Notes for parent

- Kit dir: `~/workspace/makefun-micro-u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922-kit/` (kit extracted into a nested subfolder of the same name by the tar; `prompt-micro.txt` with the user's verbatim order sits at the kit-dir top level)
- Verification anomaly: an early check using `/tmp/mf-out1` was contaminated — the file briefly held another word ("Petrichor", 9 bytes), apparently written by a concurrent process sharing /tmp. Re-verified with workspace-local output dirs; both runs clean and identical. Nothing in the repo was affected.
- Time remaining at build: ~17h 50m to the deadline (built 2026-11-26 ~20:35 WIB).
