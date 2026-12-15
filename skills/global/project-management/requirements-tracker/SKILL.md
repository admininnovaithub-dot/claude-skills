---
name: requirements-tracker
description: Keep a per-project REQUIREMENTS.md with IDs and status, and list open items at the start of every chat. Use at session start in any project, and whenever the owner gives a new requirement.
metadata:
  version: 1.0.0
  status: active
---

# Requirements tracker

Rule from the owner: every requirement is written down the same day, and open ones are reported at every new chat until finished. Claude finishes them even if the owner forgets to reply.

## File
`REQUIREMENTS.md` in the project root (if the project already has one elsewhere, use that). Table columns:

`| ID | Date | Requirement | Status | Notes |`

IDs: `REQ-001`, `REQ-002` ... Next ID: `python scripts/open_reqs.py REQUIREMENTS.md --next-id`.

## Status ladder
`TODO` -> `BUILT` -> `TESTED` -> `LIVE`. Only `LIVE` means done. Say the exact status. Never write "done" for less.

## Steps
1. **Session start:** run `python scripts/open_reqs.py REQUIREMENTS.md`. Show the open list to the owner (ID, text, status). If the file is missing, say so and offer to create it from the current conversation.
2. **New requirement from the owner:** add a row the same day, status `TODO`, before starting work.
3. **While working:** move status forward only after the proof exists (code merged = BUILT, test run passed = TESTED, deployed and checked = LIVE). Put proof in Notes (test name, build number, URL).
4. **End of work:** re-run the script. Report open items again. If any is unfinished, say it is still open.
5. Do not ship a build while any item meant for it is below `TESTED`. See `release-readiness-gate`.

## Output to owner
Short list: `REQ-007 Add refund screen - BUILT (not tested)`. Follow the owner's reply format from CLAUDE.md.

## Mistakes to avoid
- Marking BUILT items as done.
- Waiting for the owner to remind you about an open item.
- Rewriting the owner's words; keep the requirement text close to what was said.
