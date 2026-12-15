---
name: release-readiness-gate
description: Pre-release gate before building or deploying an app, site or API (APK, Play Store, Laravel, Next.js, Hostinger). Use before any build, release, deploy or "ship it" request.
metadata:
  version: 1.0.0
  status: active
  requires: requirements-tracker, secret-hygiene
---

# Release readiness gate

Owner rule: everything must be set and tested BEFORE build or release, so issues do not come back. An unfinished item must not go into a build.

## Steps
1. **Scope:** list what this release contains (requirement IDs, fixes). Run `requirements-tracker`. Every item in scope must be `TESTED` or better. If not, stop and say which.
2. **Project facts:** read the project's own CLAUDE.md and deploy notes first. Use its commands. Do not guess servers, paths or keys.
3. **Quality checks:** run the project's tests, type check and lint (names come from the project). Report counts, not just "passed".
4. **Secrets:** run `secret-hygiene` on the repo. No tokens in code, config or git remotes.
5. **Target checklist:** read `references/checklists.md` for the matching target (Android/Play Store, Laravel/PHP on shared hosting, Next.js/Node). Do only the section that applies.
6. **Backup and rollback:** confirm a backup or previous build exists and how to go back. For database changes, state the migration and whether it can be reversed.
7. **Owner approval:** deploys, store uploads and anything public need the owner's yes. State what, where, and the version.
8. **After release:** smoke test the live thing (open it, do the main action). Then move requirement status to `LIVE` with proof (URL, build number).

## Output
Gate result: PASS or BLOCKED. If blocked, a short list of what is missing. Never say PASS without having run the checks.

## Mistakes to avoid
- Building first and testing later.
- Deploying to a server that already hosts other live apps without confirming the target.
- Skipping the smoke test because the build succeeded.
