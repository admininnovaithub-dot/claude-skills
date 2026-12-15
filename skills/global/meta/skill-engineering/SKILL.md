---
name: skill-engineering
description: Create, improve, audit or sync Claude Code skills in the claude-skills repo. Use after a task that repeated or taught a lesson, when asked to make or fix a skill, or to sync skills to a laptop.
metadata:
  version: 1.0.0
  status: active
---

# Skill engineering (claude-skills repo)

Repo: `~/claude-skills` (GitHub: `claude-skills`). Skills live in `skills/<scope>/<group>/<name>/`, linked flat into `~/.claude/skills/`.
Never mix with APBE or product repos. Never touch skills this repo does not own (seo-*, trader-*, plugin skills).

## When to make a skill (all must be true)
1. The workflow happened 2+ times, or clearly will.
2. It needs more than one paragraph of instructions, or a script.
3. No existing skill covers it (check `INVENTORY.md` first). If one overlaps, extend it.
Otherwise do not create. One-time work and facts already in CLAUDE.md are not skills.

## Create
1. Copy `templates/SKILL.template.md` to `skills/<scope>/<group>/<name>/SKILL.md`.
2. Description: what it does + when to trigger, one or two sentences, max 300 chars. It is paid for in every chat.
3. Body: short steps, inputs, outputs, checks, mistakes. Under 100 lines. Move long detail to `references/`, repeatable mechanics to `scripts/`.
4. Name each extra file of the skill in backticks (path starting with references/, scripts/ or assets/), so the validator can check it exists.
5. Test it on a real task. Note the result in the commit message. Never write "verified" without a run.
6. `python scripts/skillctl.py validate` then `python scripts/skillctl.py inventory`.
7. Run `~/claude-skills/scripts/install.ps1` (Windows) or `install.sh`, then confirm the skill shows in the skill list.
8. Commit and push to GitHub.

## Improve (the feedback loop)
After a significant task ask: new skill? existing skill wrong or outdated? step to delete? script to add? Change only on real evidence from the task. Bump `metadata.version` (patch = wording, minor = new step, major = changed behavior). Trivial tasks change nothing.

## Audit (monthly, or when inventory passes ~15 skills)
Run validate. Look for overlap, unused skills, stale commands, long bodies. Merge or delete with a clear commit message.

## Sync to a laptop
`~/claude-skills/scripts/sync.ps1` (pull + relink + verify). New laptop: see `docs/BOOTSTRAP.md`.

## Mistakes to avoid
- Pasting secrets, tokens, client data or private code into any skill.
- Long examples, repeated rules, or text copied from CLAUDE.md.
- Nested folders inside `~/.claude/skills` (only one level is discovered).
- Overwriting a folder you did not create. The installer skips these on purpose.
Full standards: `references/standards.md`.
