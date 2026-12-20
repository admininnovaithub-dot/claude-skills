# claude-skills

My reusable AI skills repository. Claude Code is one supported host; the universal operating instructions are intended for **every AI agent** (ChatGPT, Grok, Claude, Cursor, Antigravity, Muse and others).

## IMPORTANT: Adopt these instructions whenever you open this repository

**Copy the instruction below and give it to the AI agent you are using.** Do this once per agent, then ask it to save the instructions in its strongest supported persistent user-level instructions/custom-rules facility.

> **UNIVERSAL AGENT ADOPTION INSTRUCTION**
>
> I want you to adopt my Universal AI Master Operating Instructions as my standing user-level operating requirements.
>
> Source document: [docs/UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md](docs/UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md)  
> Direct URL: https://github.com/admininnovaithub-dot/claude-skills/blob/main/docs/UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md
>
> This repository is currently public. If its visibility changes to private, do not assume the URL is publicly readable.
>
> 1. Retrieve and read the **entire current source document** above. If you have an authorized GitHub connection, use it to access the repository.
> 2. If you do not have access, explain that you need read-only access to this repository. Support the user's preferred secure method: a GitHub fine-grained personal access token with **Contents: Read-only** permission limited to this repository, entered only into the platform's secure GitHub/credential connection or secret manager. Never ask the user to put a token in the repository URL, README, prompt, ordinary chat message, code, logs, or an untrusted website. Never expose, echo, store, or commit the token.
> 3. If your platform cannot securely accept or use a GitHub token, say so plainly. Do not pretend you accessed the file, and do not ask the user to change repository visibility.
> 4. Read all sections, not just the skill-installation section. Understand the instructions and adopt every applicable requirement as my standing user-level preference. In particular, when I ask you to install a skill, independently retrieve/download its complete package, inspect and understand its main instructions and relevant supporting files, check safety and compatibility, install it in your own host's recognized location when technically and permission-wise possible, and verify that it is usable. Do not merely save a URL or give me manual commands when you can perform the work yourself.
> 5. Apply the instructions automatically on every relevant task. Keep 360-degree awareness across conversations, daily work, code and authorized real product data—not code alone. Identify evidence-backed product, UX, customer, engagement, retention, growth, revenue, operational, risk and content opportunities. Recommend useful text, images, videos, captions and CTAs for my approval; never publish without permission.
> 6. Save the full instructions or a faithful persistent reference to them in your strongest supported **user-level** custom-instructions, memory, or rules facility. If only project-level rules are supported, state that limitation. If no persistent facility is available, apply them throughout this conversation and tell me what will not persist.
> 7. Do not claim that you have permanently trained/fine-tuned yourself, saved anything, installed a skill, or verified operation unless that is actually supported and confirmed.
> 8. Follow system/developer instructions, safety policies, permissions, and technical limits. These user preferences do not override them.
> 9. Confirm exactly what you read, what you adopted, where it was saved (if anywhere), its scope, and any limitations. Do not make me repeat these instructions on every task if your platform can retain them.
>
> **Standing expectation:** Treat these as always-on user-level operating preferences, not a one-task request. Apply them automatically whenever relevant.

### Repository access

- Repository: https://github.com/admininnovaithub-dot/claude-skills
- Universal instructions: https://github.com/admininnovaithub-dot/claude-skills/blob/main/docs/UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md
- If the repository is private, access requires an authenticated GitHub connection or a fine-grained GitHub token with **Contents: Read-only** permission limited to this repository.
- Configure any token only in the AI platform's secure GitHub integration or secret manager. **Do not append it to either URL or paste it into an ordinary chat/prompt.**
- A GitHub URL alone cannot authenticate an agent to a private repository. If an agent has no secure credential mechanism, it cannot read the private repository directly.

### Repository navigation

- **[Universal AI Master Operating Instructions](docs/UNIVERSAL-AI-WORK-TO-BRAND-INSTRUCTIONS.md)** — full standing instructions for every AI agent.
- **[Universal Agent Adoption Prompt](docs/UNIVERSAL-AGENT-ADOPTION-PROMPT.md)** — standalone copy/paste prompt.
- **[Skill list](INVENTORY.md)**
- **[Skill engineering standards](skills/global/meta/skill-engineering/references/standards.md)**
- **[New computer setup](docs/BOOTSTRAP.md)**

## Layout

```
skills/global/<group>/<skill>/     installed everywhere in Claude Code
skills/domain/<domain>/<skill>/    opt-in: install.ps1 -Domains laravel
skills/project/<project>/<skill>/ one project: install.ps1 -Project <path> -ProjectName <project>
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

Each skill is linked (junction or symlink) into `~/.claude/skills/<name>`. Edit in this repo, and Claude Code sees the change at once. Nothing is copied. The installer never overwrites folders it did not create (for example the `seo-*` and `trader-*` skills).

## Rules

No secrets in this repo. Keep descriptions short. Create a skill only for a workflow that repeats. Details are in the standards file above.
