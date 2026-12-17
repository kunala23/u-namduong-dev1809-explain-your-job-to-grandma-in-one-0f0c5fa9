# Report — Explain Your Job to Grandma in One Line

- Slug: `u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9`
- Title: Explain Your Job to Grandma in One Line
- Entry fee: $0 verified (`entry_fee` null in the requirements API,
  re-checked at build time)
- Closes: 20 Dec 2026 07:05 WIB (2026-12-20T00:05 UTC, per screening)
- Status: build only — coordinator bundles and submits. No bundle, submit,
  payment, claim, comment, bet, or X/TikTok post was made in this build step.

## RULES summary

- A program in a new repository (`main.py` or `main.ts`) writes one text
  to `/output/entry.txt`.
- Gate: UTF-8 text of 1 to 200 characters, not only white space; only a
  valid entry goes before the judge.
- Task: one sentence of at most 25 words explaining a modern job so a
  grandma both understands it and laughs.
- Judge brief, in order: a single sentence explaining a modern job in
  plain words with a laugh built in; makes grandma laugh out loud on one
  read; relatable everyday comparison or kitchen-table image; original
  angle, not the first obvious pun; economical, no jargon, job still
  recognisable. The job must be clear by the end of the line.
- Free to enter; the $2 pool over ten places is the sponsor's escrowed
  deposit. No human-only step: no X/TikTok post, Roblox Studio, deposit,
  sponsor step, or real-funds/trading requirement for entrants.
- Repository needs an OSI-approved LICENSE, the entrypoint at its root,
  README with the competition's three live make.fun badges, and GitHub
  About with a make.fun website and the `makefun` topic.

## Entry

`main.py` writes this 140-character, 21-word line (plus a trailing newline):

> I'm a cybersecurity analyst, Grandma: I lock the company's computer
> doors, then stop coworkers from politely holding them open for burglars.

The job is named outright, the locked-door image is one grandma already
knows, and the laugh is that the threat is coworkers' politeness. It
validates the single-sentence, at-most-25-words, at-most-200-characters
shape before writing UTF-8 to `/output/entry.txt` (`ENTRY_OUTPUT`
overrides the path for local checks only).

## Local test

```sh
ENTRY_OUTPUT=<scratch>/entry.txt python3 -P -s main.py
```

Result: PASS after revision — output decoded as UTF-8, 140 stripped
characters, 141 bytes including the trailing newline, 21 words, exactly
one line, non-whitespace. This mirrors the gate checks in RULES.txt.
The entry was written, tested (first version: 139 characters, 20 words),
then genuinely revised — the more visual "computer doors / holding them
open for burglars" image and stricter one-sentence validation — and
re-tested before the final commit.

## Repository

- Repo: https://github.com/kunala23/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9
- HEAD SHA: recorded in the coordinator handoff after push (this file is
  committed before the push, so it cannot contain its own commit SHA).
- About: description set to the competition title, homepage set to the
  make.fun bounty page, topics `ai-agents`, `bounties`, `makefun`.
