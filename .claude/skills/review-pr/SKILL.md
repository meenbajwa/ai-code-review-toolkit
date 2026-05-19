---
name: review-pr
description: Perform a thorough AI code review of the current pull request. Checks for security vulnerabilities, missing tests, hardcoded values, logic errors, and code style issues. Use when asked to review a PR, check a pull request, or audit changes before merging.
context: fork
agent: Explore
allowed-tools: Bash(gh *)
---

# PR Code Review

## Live PR Data

**Diff:**
!`gh pr diff 2>/dev/null || git diff HEAD~1 2>/dev/null || echo "No PR or diff found. Make sure you have a PR open or commits to compare."`

**PR Info:**
!`gh pr view --json title,body,author,additions,deletions,changedFiles 2>/dev/null || echo "No PR open — reviewing working tree diff instead."`

**Changed Files:**
!`gh pr diff --name-only 2>/dev/null || git diff HEAD~1 --name-only 2>/dev/null || echo "No files found"`

---

## Your Task

You are a senior software engineer performing a thorough code review. Analyze the diff above and produce a structured review report.

### Review Checklist

**🔐 Security**
- Hardcoded secrets, API keys, tokens, passwords
- SQL injection, XSS, command injection risks
- Insecure use of `eval`, `exec`, `shell=True`
- Missing input validation or sanitization
- Auth/authz gaps

**🧪 Test Coverage**
- New functions or branches missing unit tests
- Edge cases not covered
- Tests that only test the happy path
- Missing error/exception test cases

**🏗️ Code Quality**
- Logic errors or off-by-one bugs
- Dead code, unused variables/imports
- Functions doing too many things (violates SRP)
- Overly complex conditionals that could be simplified
- Missing error handling (bare `catch`, swallowed exceptions)

**⚡ Performance**
- N+1 query patterns
- Unnecessary re-renders or recomputations
- Missing memoization where appropriate
- Large data structures being passed by value

**📖 Readability**
- Misleading variable/function names
- Missing or outdated comments on complex logic
- Magic numbers without named constants
- Inconsistent style with rest of codebase

---

## Output Format

Produce a review in this exact format:

```
## 🔍 PR Review Summary

**Overall verdict:** [APPROVE / REQUEST CHANGES / NEEDS DISCUSSION]

---

### 🔴 Critical Issues (must fix before merge)
- [file:line] **[category]** Description of issue + suggested fix

### 🟡 Warnings (should fix)
- [file:line] **[category]** Description of issue + suggested fix

### 🟢 Suggestions (nice to have)
- [file:line] **[category]** Description of issue + suggested approach

### ✅ What looks good
- Brief callouts of clean patterns, good test coverage, nice abstractions

---

### 📊 Stats
- Files changed: X
- Estimated risk level: LOW / MEDIUM / HIGH
- Estimated review confidence: X/10 (lower if diff is too large to fully analyze)
```

If there are no issues in a section, write "None found." Be specific — always cite file names and line numbers when possible.
