#!/usr/bin/env python3
"""
write_changelog.py
------------------
Helper script for the /changelog skill.
Reads the generated changelog entry from stdin and prepends it to CHANGELOG.md.

Usage (Claude will call this automatically):
    echo "<changelog content>" | python3 .claude/skills/changelog/scripts/write_changelog.py

Or interactively:
    python3 .claude/skills/changelog/scripts/write_changelog.py
"""

import sys
import os
from datetime import date
from pathlib import Path


def prepend_to_changelog(content: str, changelog_path: Path) -> None:
    """Prepend new changelog entry to existing CHANGELOG.md."""
    existing = ""
    if changelog_path.exists():
        existing = changelog_path.read_text(encoding="utf-8")

    # Add header if file is new
    if not existing.strip():
        header = "# Changelog\n\nAll notable changes to this project will be documented here.\n\n"
        existing = header

    # Find insertion point (after the main header)
    lines = existing.splitlines(keepends=True)
    insert_at = 0
    for i, line in enumerate(lines):
        if line.startswith("# "):
            # Insert after the header block (skip blank lines after header)
            insert_at = i + 1
            while insert_at < len(lines) and lines[insert_at].strip() == "":
                insert_at += 1
            break

    lines.insert(insert_at, "\n" + content.strip() + "\n\n")
    changelog_path.write_text("".join(lines), encoding="utf-8")
    print(f"✅ Written to {changelog_path.absolute()}")


def main():
    changelog_path = Path("CHANGELOG.md")

    if not sys.stdin.isatty():
        # Content piped in
        content = sys.stdin.read().strip()
    else:
        print("Paste the changelog entry below, then press Ctrl+D (Unix) or Ctrl+Z (Windows):")
        content = sys.stdin.read().strip()

    if not content:
        print("❌ No content provided.", file=sys.stderr)
        sys.exit(1)

    prepend_to_changelog(content, changelog_path)
    print(f"📋 Preview (first 20 lines):")
    print("-" * 40)
    for line in changelog_path.read_text().splitlines()[:20]:
        print(line)


if __name__ == "__main__":
    main()
