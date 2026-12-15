# Skill standards and governance

## Layout
```
skills/global/<group>/<skill>/     always installed
skills/domain/<domain>/<skill>/    installed only with -Domains <domain>
skills/project/<project>/<skill>/  installed into one project with -Project
```
A skill folder holds `SKILL.md` and optional `references/`, `scripts/`, `assets/`.
Folder name = skill name = `name:` in frontmatter. Lowercase, digits, dashes.
Claude Code finds skills only one level deep, so the installer links each skill flat.

## Frontmatter
```
---
name: my-skill
description: <what + when, <=300 chars>
metadata:
  version: 1.0.0
  status: active        # active | draft | deprecated
  requires: other-skill # optional, comma list
---
```

## Token rules
- Description is always loaded: keep it short and trigger-precise (use verbs and situations).
- SKILL.md body loads on use: target 100 lines or less, hard limit 200.
- `references/*.md` load only when the body tells Claude to read them.
- Scripts are run, not read. Prefer a script for any mechanical or repeated step.
- No duplicate rules across skills. Link by name instead.
- No decorative examples. One tiny example only if the format is easy to get wrong.

## Required sections (short)
Purpose and trigger, steps, inputs and outputs, checks, mistakes. Fold into a few lines each.

## Versioning
Git is the history. `metadata.version` is semver: patch wording, minor new step, major changed behavior. Deprecate before deleting (status: deprecated for one cycle).

## Safety
- No secrets, tokens, client data or private code. The validator blocks common token shapes.
- Skills that act outward (post, send, deploy, spend) must say "draft only" or "ask owner first".
- Destructive steps need explicit owner approval.

## Audit checklist
Duplicate or overlapping skills, skills never used, scripts that fail, text older than the tools it names, bodies over 100 lines, descriptions over 300 chars.
