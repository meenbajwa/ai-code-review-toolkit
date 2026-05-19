---
name: changelog
description: Generate a formatted changelog or release notes between two git tags or commits. Groups commits by type (feat, fix, chore, etc.) and writes a clean CHANGELOG.md entry. Use when cutting a release, writing release notes, or summarizing changes between versions.
arguments: [from, to]
argument-hint: [from-tag] [to-tag]
disable-model-invocation: true
allowed-tools: Bash(git *) Read
---

# Changelog Generator

## Git Range

Generating changelog from **$from** → **$to**

## Live Commit Data

**Commits in range:**
!`git log $0..$1 --pretty=format:"%H|%s|%an|%ad" --date=short 2>/dev/null || git log --pretty=format:"%H|%s|%an|%ad" --date=short -30 2>/dev/null || echo "Could not read git log. Ensure you are in a git repository."`

**Tags available (for reference):**
!`git tag --sort=-version:refname 2>/dev/null | head -20 || echo "No tags found"`

**Files changed in range:**
!`git diff $0..$1 --name-only 2>/dev/null | head -40 || git diff --name-only HEAD~10 2>/dev/null | head -40 || echo "Could not determine changed files"`

---

## Your Task

Parse the commits above and generate a polished changelog entry.

### Commit Classification Rules

Group commits using conventional commit prefixes. If commits don't follow conventional format, infer the category from the message:

| Prefix | Section Header | Emoji |
|--------|---------------|-------|
| `feat:` / `feature:` | New Features | ✨ |
| `fix:` / `bugfix:` | Bug Fixes | 🐛 |
| `perf:` | Performance | ⚡ |
| `security:` | Security | 🔐 |
| `breaking:` / `BREAKING CHANGE` | ⚠️ Breaking Changes | ⚠️ |
| `docs:` | Documentation | 📚 |
| `refactor:` | Refactoring | ♻️ |
| `test:` | Tests | 🧪 |
| `chore:` / `ci:` / `build:` | Maintenance | 🔧 |
| `deps:` / `dep:` | Dependencies | 📦 |

### Writing Rules

- **Rewrite commit messages** to be human-readable. Don't just copy the raw git message.
  - Raw: `fix: null ptr in UserService.getById when id missing`
  - Clean: `Fixed a crash when looking up a user with a missing ID`
- **Group by category**, most impactful first (Breaking → Features → Fixes → Perf → rest)
- **Skip noise**: merge commits, version bumps, typo fixes in comments — omit these
- **Add contributor credits** if multiple authors: `(by @username)`
- **Flag breaking changes** prominently at the top

### Output Format

Generate a ready-to-paste CHANGELOG.md entry:

```markdown
## [VERSION] — DATE

> One-sentence summary of what this release is about.

### ⚠️ Breaking Changes
- ...

### ✨ New Features
- ...

### 🐛 Bug Fixes
- ...

### ⚡ Performance
- ...

### 🔐 Security
- ...

### 📦 Dependencies
- ...

### 🔧 Maintenance
- ...

---
**Full diff:** `git diff FROM..TO`
**Contributors:** @name1, @name2
```

Then run this script to write it to CHANGELOG.md:

```bash
python3 .claude/skills/changelog/scripts/write_changelog.py
```

Omit any sections that have no commits. Replace VERSION with `$1` and DATE with today's date.
