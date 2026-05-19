---
name: gen-tests
description: Generate unit tests for a given file or function. Automatically detects the test framework in use and matches existing test style. Use when asked to write tests, add test coverage, or generate specs for a file or function.
arguments: [target]
argument-hint: [file-or-function]
allowed-tools: Read Glob Grep
---

# Test Generator

## Target

Generating tests for: **$target**

## Step 1 — Read the target file

Read the file at `$target`. If it's a function name instead of a path, use Grep to locate it first.

## Step 2 — Detect the test framework

Search the project to detect the test framework in use:

- Look for `jest.config.*`, `vitest.config.*`, `pytest.ini`, `setup.cfg`, `*.test.ts`, `*.spec.rb`, `*_test.go`, etc.
- Read one existing test file to understand the style, import patterns, describe/it/test structure, and assertion style used.

## Step 3 — Analyze the code

For each exported function or class method in the target file, identify:
- Input parameters and their types
- Return values
- Side effects (mutations, API calls, throws)
- Edge cases: empty input, null/undefined, zero, large values, concurrent calls
- Error paths: what exceptions or error states can occur

## Step 4 — Generate the test file

Write a complete test file that:

1. **Mirrors the existing project test style exactly** — same imports, same describe/it structure, same assertion library
2. **Covers all exported functions/methods**
3. **For each function includes:**
   - Happy path (normal valid input)
   - Edge cases (boundary values, empty/null inputs)
   - Error cases (invalid input, expected throws)
4. **Uses descriptive test names** that read like specs: `"returns null when input is empty"` not `"test 1"`
5. **Does NOT over-mock** — only mock external I/O (network, filesystem, DB), not internal logic
6. **Adds a comment block at the top** explaining what's being tested and any setup requirements

### Output

Print the full test file content. Then print a short summary:
```
## Generated Tests Summary
- File: [suggested output path based on project conventions]
- Framework: [detected framework]
- Functions covered: [list]
- Total test cases: [count]
- To run: [the exact command to run these tests]
```
