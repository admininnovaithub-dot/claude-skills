---
name: secret-hygiene
description: Find leaked tokens, passwords and keys in a repo (files, git remote URLs, tracked .env) and guide the fix. Use before commit, push, release, publishing a repo, or when a secret is pasted in chat.
metadata:
  version: 1.0.0
  status: active
---

# Secret hygiene

## Scan
`python scripts/scan_secrets.py <repo-or-folder>`
It checks: token shapes in files (GitHub, API keys, cloud keys, bot tokens, private keys), `user:password@` or `x-access-token` in git remote URLs, `.env` files tracked by git, and password-like assignments. It prints `file:line  type  length` only. It never prints the secret.
Exit code 1 if anything is found.

## If something is found
1. Tell the owner the file, line and type. Do not repeat the value in chat, commits or other tools.
2. The secret is burned once exposed. Owner revokes or rotates it at the provider (this is the owner's manual step).
3. Remove it from the working tree. Move the value to an env var, `.env` (ignored by git) or the credential manager.
4. Git remote with a token inside: `git remote set-url origin https://github.com/<owner>/<repo>.git`, then let the credential manager hold the login.
5. If it was ever committed, history still holds it. Rotating is the real fix. Rewriting history needs owner approval.
6. Add the file to `.gitignore` if it should never be tracked.

## Rules while working
- Never put a token in a URL, command output, post, doc or skill.
- Never use a token you found in a remote URL, file or chat that the owner did not give you for this task.
- Test or example values only in skills and templates.

## Mistakes to avoid
- Declaring a repo clean because the scan passed: the scan finds common shapes, not every secret.
- Deleting the line but not rotating the key.
