# Set up a new computer

Needs: Git, and access to the GitHub repo `claude-skills` (sign in once with Git Credential Manager or a token). Python 3 is only needed to validate skills, not to install.

## Windows (PowerShell)
```powershell
git clone https://github.com/suneelkumar-24/claude-skills.git $HOME\\claude-skills
& $HOME\\claude-skills\\scripts\\install.ps1
```

## macOS / Linux / Git Bash
```bash
git clone https://github.com/suneelkumar-24/claude-skills.git ~/claude-skills
~/claude-skills/scripts/install.sh
```

The installer prints `linked=N ... problems=0` when every skill is reachable.

## Check that Claude Code sees them
Start a new Claude Code session. The skills `skill-engineering`, `requirements-tracker`, `release-readiness-gate`, `secret-hygiene`, `post-package` and `work-to-brand-intelligence` should appear in the skill list. If not, run the installer again and read its output (it names anything it skipped).

## Keep up to date
`scripts\\sync.ps1` (or `scripts/sync.sh`) pulls from GitHub and relinks. Run it when you start work on a computer, or add the optional auto-sync hook below.

## Optional: auto-sync at session start
Add to `~/.claude/settings.json` (merge with existing `hooks`):
```json
{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"powershell -NoProfile -File %USERPROFILE%\\\\claude-skills\\\\scripts\\\\sync.ps1","timeout":30}]}]}}
```
On macOS/Linux use `~/claude-skills/scripts/sync.sh`. It only fast-forwards and never discards local edits.

## Domain and project skills
- Domain: `scripts\\install.ps1 -Domains laravel,seo`
- One project: `scripts\\install.ps1 -Project D:\\MyApp -ProjectName myapp`

## Cross-tool instructions
For ChatGPT, Grok, Muse, Cursor, Antigravity and other tools, use [UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md](UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md) in that tool's persistent instructions or project rules. The Claude Code skill is installed automatically with the global skills; other tools do not automatically read this repository.

## Repair
- A skill is skipped as "existing unmanaged folder": a real folder with that name already exists in `~/.claude/skills`. Rename or remove it yourself, then re-run.
- Junction problems on a network or synced drive: keep the repo on a local disk.
