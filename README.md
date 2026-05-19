# 🤖 AI Code Review Toolkit

> A suite of [Claude Code](https://claude.ai/code) skills that automate the tedious parts of code review — built to show how AI can accelerate real engineering workflows.

[![Claude Code](https://img.shields.io/badge/Built%20with-Claude%20Code-blueviolet)](https://claude.ai/code)
[![Skills](https://img.shields.io/badge/Claude%20Skills-3-blue)](#skills)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

---

## What This Is

This project contains three custom **Claude Code Skills** — reusable AI workflows you invoke directly from your terminal while coding. Each skill automates a real engineering task that normally requires manual effort.

| Skill | Command | What it does |
|-------|---------|-------------|
| PR Reviewer | `/review-pr` | Full AI code review: security, tests, style, logic |
| Test Generator | `/gen-tests [file]` | Generates unit tests matching your project's framework |
| Changelog Writer | `/changelog [v1.0] [v1.1]` | Writes formatted release notes from git history |

---

## Skills

### `/review-pr` — AI Code Reviewer

Fetches your live PR diff using the GitHub CLI and performs a structured code review across five categories:

- 🔐 **Security** — hardcoded secrets, injection risks, auth gaps
- 🧪 **Test coverage** — missing tests, uncovered edge cases
- 🏗️ **Code quality** — logic errors, SRP violations, dead code
- ⚡ **Performance** — N+1 queries, unnecessary re-renders
- 📖 **Readability** — naming, magic numbers, missing comments

**Output:** A severity-ranked review report (`CRITICAL / WARNING / SUGGESTION`) with file + line citations.

```bash
# Inside Claude Code, with a PR open:
/review-pr
```

Runs in an isolated `Explore` subagent — no side effects on your working directory.

---

### `/gen-tests [file]` — Test Generator

Give it any file or function name. It detects your test framework (Jest, Vitest, pytest, RSpec, Go testing, etc.), reads an existing test for style reference, then generates a complete test file covering:

- Happy path
- Edge cases (null, empty, boundary values)
- Error paths and expected throws
- No over-mocking — only external I/O is mocked

```bash
/gen-tests src/auth/userService.ts
/gen-tests utils/formatDate.py
/gen-tests handlers/payment_handler.go
```

---

### `/changelog [from] [to]` — Changelog Generator

Reads `git log` between two tags or commits, classifies commits by type, rewrites them into human-readable entries, and produces a ready-to-paste `CHANGELOG.md` block.

```bash
/changelog v1.0.0 v1.1.0
/changelog main feature/new-auth
```

Skips noise (merge commits, version bumps) and groups by: Features ✨ · Fixes 🐛 · Performance ⚡ · Security 🔐 · Deps 📦 · Maintenance 🔧

---

## Installation

### Prerequisites

- [Claude Code](https://claude.ai/code) installed (`npm install -g @anthropic-ai/claude-code`)
- [GitHub CLI](https://cli.github.com/) (`gh`) for `/review-pr` (optional, falls back to `git diff`)

### Setup

**Option A — Install to your personal skills (available in all projects):**

```bash
git clone https://github.com/yourusername/ai-code-review-toolkit
mkdir -p ~/.claude/skills
cp -r ai-code-review-toolkit/.claude/skills/* ~/.claude/skills/
```

**Option B — Add to a specific project:**

```bash
cd your-project
git clone https://github.com/yourusername/ai-code-review-toolkit
cp -r ai-code-review-toolkit/.claude/skills .claude/skills
```

**Verify installation:**

```bash
claude
# Inside Claude Code:
/review-pr     # should appear in autocomplete
/gen-tests     # should appear in autocomplete
/changelog     # should appear in autocomplete
```

---

## How Claude Code Skills Work

Skills are Markdown files (`SKILL.md`) that Claude reads as instructions when you invoke a command. They support:

- **Dynamic context injection** — `` !`shell command` `` runs before Claude sees the prompt, injecting live data (git diffs, PR info, file contents)
- **Argument substitution** — `$0`, `$1`, `$ARGUMENTS` for parameterized commands
- **Subagent execution** — `context: fork` runs skills in an isolated agent with specific tools
- **Pre-approved tools** — `allowed-tools` lets skills use specific shell commands without per-use prompts
- **Invocation control** — `disable-model-invocation: true` prevents Claude from auto-triggering sensitive skills

See [Claude Code Skills docs](https://code.claude.com/docs/en/skills) for the full reference.

---

## Project Structure

```
ai-code-review-toolkit/
├── CLAUDE.md                          # Project memory for Claude
├── README.md
└── .claude/
    └── skills/
        ├── review-pr/
        │   └── SKILL.md               # PR review instructions + gh CLI injection
        ├── gen-tests/
        │   └── SKILL.md               # Test generation with framework detection
        └── changelog/
            ├── SKILL.md               # Changelog generation from git log
            └── scripts/
                └── write_changelog.py # Helper: prepends entry to CHANGELOG.md
```

---

## Why I Built This

This project demonstrates how Claude Code skills can replace repetitive manual work in engineering workflows. Rather than pasting instructions into chat each time, skills make AI-powered workflows reusable, shareable, and version-controlled — the same way you'd treat any other dev tooling.

Skills are part of the [Agent Skills open standard](https://agentskills.io), meaning they work across multiple AI tools, not just Claude Code.

---

## License

MIT — use freely, attribution appreciated.
