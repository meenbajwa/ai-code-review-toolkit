# 🤖 AI Code Review Toolkit

> Claude Code Skills automating code review, test generation, and changelog writing.

Three reusable AI workflows that integrate directly into your development loop to accelerate engineering tasks.

## ✨ Skills

| Command | What it does |
|---------|-------------|
| `/review-pr` | AI code review: security, tests, quality, performance, readability |
| `/gen-tests [file]` | Generates unit tests matching your project's framework |
| `/changelog [v1.0] [v1.1]` | Writes formatted release notes from git history |

## 🚀 Quick Start

```bash
# Install
git clone https://github.com/meenbajwa/ai-code-review-toolkit
mkdir -p ~/.claude/skills
cp -r ai-code-review-toolkit/.claude/skills/* ~/.claude/skills/

# Use (inside Claude Code)
/review-pr
/gen-tests src/myfile.ts
/changelog v1.0.0 v1.1.0
```

## 🎯 Skills Explained

**`/review-pr`** — AI code review  
Security, tests, quality, performance, readability analysis with severity ranking

**`/gen-tests [file]`** — Generate unit tests  
Autodetects framework (Jest, pytest, RSpec, etc.), generates complete test coverage

**`/changelog [from] [to]`** — Generate changelog  
Reads git history, groups by type (Features/Fixes/Performance/etc), outputs ready-to-paste block

## 📁 Structure

```
ai-code-review-toolkit/
├── .claude/skills/
│   ├── review-pr/SKILL.md
│   ├── gen-tests/SKILL.md
│   └── changelog/SKILL.md
├── CLAUDE.md
└── README.md
```

## 🛠️ Stack

Claude Code • Python • Shell • GitHub CLI

## 📖 Docs

- [Claude Code Skills Docs](https://code.claude.com/docs/en/skills)
- [Agent Skills Standard](https://agentskills.io)

## 📄 License

MIT
