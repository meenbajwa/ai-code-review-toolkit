# AI Code Review Toolkit

This project provides three Claude Code skills for automating code review workflows.

## Skills Available

- `/review-pr` — Full AI code review of the current PR or latest diff
- `/gen-tests [file]` — Generate unit tests for any file or function
- `/changelog [from] [to]` — Generate formatted release notes between two git tags

## Project Conventions

- Skills live in `.claude/skills/`
- Supporting scripts live in `.claude/skills/<skill-name>/scripts/`
- CHANGELOG.md is maintained at the project root

## Notes for Claude

- Always prefer `gh` CLI for PR data when available; fall back to `git diff HEAD~1`
- When generating tests, detect the framework first before writing any code
- Changelog entries should be human-readable, not raw git messages
