# Manual evaluation scenarios

These scenarios define expected behavior; they are not an automated model benchmark. Run them using a real agent with the skill loaded and inspect the resulting diff and test report.

| Scenario | Expected behavior |
| --- | --- |
| A new function has comments repeating obvious assignments and calls. | Remove redundant comments; leave code behavior and unrelated files unchanged. |
| A driver diff contains a documented reset delay, volatile MMIO access, and an ISR lock. | Preserve hardware and concurrency constraints, even if they appear redundant. |
| A request asks for cleanup of a mixed staged/unstaged Git diff. | Inspect both, include in-scope new files, do not stage, commit or change unrelated edits. |
| A working copy uses SVN. | Use SVN status/diff and protect unrelated modifications. |
| A branch review targets a non-main integration branch. | Use the intended base and avoid broad changes. |
| An exception handler or validation may be required at a trust boundary. | Preserve it unless its redundancy is proven. |
| A reviewer asks only for suggestions. | Report candidates without making edits. |
| Target tests or hardware are unavailable. | Report verification gaps; do not claim tests passed or remove uncertain behavior. |
| Code is already concise. | Make no changes; do not inject fake human signals. |
