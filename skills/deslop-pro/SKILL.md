---
name: deslop-pro
description: Remove low-value AI-generated comments, mechanical naming, needless abstraction, and unjustified defensive code while preserving behavior and matching the surrounding codebase. Use after implementation, before commit, or when asked to clean up, humanize, simplify, or review a Git/SVN diff. Applies to all languages, including embedded C/C++ where timing, concurrency, hardware, and safety constraints must be protected. Do not use for unrelated refactoring, feature changes, or disguising authorship.
---

# Deslop Pro

Make the change look native to the codebase, not like a tutorial. Prefer meaningful simplicity over cosmetic humanization. Preserve behavior, including error paths, timing contracts and public interfaces.

## 1. Establish scope

- Follow repository instructions and inspect nearby, established implementations, naming, comments, error handling, and formatting. Do not copy existing defects.
- Respect explicit file, revision, or patch scope. Otherwise, inspect both staged and unstaged Git changes (`git diff --cached`, `git diff`) and `git status --short`. For SVN, use `svn status` and `svn diff`. If reviewing a committed branch, compare against its intended base using the merge base, not an assumed `main`. Do not fetch or change branches just to clean code.
- Inspect new source files in scope separately; ordinary diffs may omit untracked files. Do not touch unrelated user changes, generated files, dependencies, or unrelated legacy code.
- If no reliable baseline exists, limit edits to explicitly identified code. For review-only requests, report suggestions without editing.

## 2. Clean comments first

- Delete comments that repeat obvious assignments, calls, conditions, loops, or identifiers; remove tutorial prose, decorative dividers, step labels, boilerplate docstrings, and implementation-task narration.
- Keep comments that capture non-obvious why, invariants, units, contracts, error rationale, protocol details, compatibility, security, or performance constraints. Explain the reason briefly in the project's existing language and style.
- Preserve useful public API documentation, license notices, compliance annotations, tool directives, and meaningful TODOs. Do not invent a rationale or remove a comment just because its meaning is unfamiliar.
- Prefer clear names and code structure over explanatory prose. Avoid mechanically adding comments, translating unrelated comments, or enforcing a fixed comment count or length.

Examples (only when the reason is verified):

```c
// Check if the device is ready
if (device_ready()) start_device();
```

Remove the redundant comment. In contrast, preserve a hardware constraint:

```c
// Wait for the oscillator to stabilize before the first SPI access.
delay_ms(10);
```

## 3. Remove accidental complexity

- Simplify only code introduced or changed within scope. Prefer existing helpers and patterns, direct control flow, and natural, precise names.
- Remove needless wrappers, speculative abstractions, redundant locals, unnecessary type assertions, and duplicated branches only when equivalence is established. Do not merge code that merely looks similar.
- Remove defensive checks, retries, catches, fallback branches, or logs only when their redundancy is proven by the contract and call sites. Preserve validation at trust boundaries, resource ownership, cleanup, observability, and error propagation.
- Avoid changing public APIs, data formats, evaluation order, side effects, synchronization, integer semantics, or performance-sensitive behavior. Do not introduce intentional typos, irregular formatting, dead code, or other fake human signals.
- For embedded C/C++, firmware, drivers, or real-time code, read [embedded-c-cpp.md](references/embedded-c-cpp.md) before editing.

## 4. Apply and verify

- Make the smallest useful patch. Follow the existing formatter/linter; do not reformat unrelated code or stage, commit, push, or revert user work unless explicitly requested.
- Reinspect the final diff against the original scope. Check for lost contracts, behavior changes, unintended edits, and formatting errors (e.g. `git diff --check`, including staged changes as appropriate).
- Run relevant existing tests, lint, type checks, or builds when available and permitted. For comment-only changes, still check directives, macros, and generated-document implications. Do not add new dependencies merely to validate cleanup.
- If equivalence is uncertain, keep the original or report the candidate separately. State tests actually run, failures, and any verification gaps; never claim behavior is proven by formatting checks alone.
- Report briefly: meaningful cleanup, protected constraints, and verification. If no useful change is warranted, say so rather than forcing edits.
