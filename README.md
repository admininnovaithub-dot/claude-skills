# claude-skills

My own Claude Code skills. Independent from APBE and from every product repo.

- **Skill list:** [INVENTORY.md](INVENTORY.md)
- **Standards and rules for writing skills:** [skills/global/meta/skill-engineering/references/standards.md](skills/global/meta/skill-engineering/references/standards.md)
- **Universal instructions for other AI tools:** [docs/UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md](docs/UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md)
- **New laptop:** [docs/BOOTSTRAP.md](docs/BOOTSTRAP.md)

## Layout
```
skills/global/<group>/<skill>/     installed everywhere in Claude Code
skills/domain/<domain>/<skill>/    opt-in:  install.ps1 -Domains laravel
skills/project/<project>/<skill>/  one project: install.ps1 -Project <path> -ProjectName <project>
scripts/   install, sync, skillctl (validate + inventory)
templates/ SKILL.template.md
docs/      setup and cross-tool operating instructions
```

## Daily use
| Task | Windows | macOS / Linux |
|---|---|---|
| Pull latest + relink + verify | `scripts\\sync.ps1` | `scripts/sync.sh` |
| Relink only | `scripts\\install.ps1` | `scripts/install.sh` |
| Check skills | `python scripts/skillctl.py validate` | same |
| Rebuild inventory | `python scripts/skillctl.py inventory` | same |

Each skill is linked (junction or symlink) into `~/.claude/skills/<name>`. Edit in this repo, and Claude Code sees the change at once. Nothing is copied.
The installer never overwrites folders it did not create (for example the `seo-*` and `trader-*` skills).

## Rules
No secrets in this repo. Keep descriptions short. Create a skill only for a workflow that repeats. Details in the standards file above.
