# Embedded C/C++ preservation rules

Treat low-level constraints as intentional until evidence establishes otherwise. Consult the relevant call sites, headers, datasheets or project documentation when available; do not fabricate hardware facts.

- Preserve register access order, volatile/atomic semantics, memory barriers, alignment, endianness, bit masks, integer widths, signedness, overflow behavior and ABI/layout contracts.
- Preserve ISR safety, DMA ownership and cache coherency, critical sections, lock ordering, watchdog handling, interrupt masking, and real-time deadlines. Do not fold accesses or move operations across synchronization or hardware boundaries.
- Preserve delays, polling, retries, timeout and recovery paths, reset sequences, power states, sensor calibration, and documented silicon errata. A check that seems redundant in software may handle hardware faults.
- Preserve MISRA and static-analysis suppressions, Doxygen contracts, unit/range annotations, conditional-compilation directives, macro continuations, compiler attributes, linker placement, and build variants.
- Do not remove a cast or replace a fixed-width integer solely for aesthetics. Establish target-specific semantics before changing expressions.
- Keep concise technical comments explaining register requirements, protocol timing, ownership, concurrency or safety. Do not infer a reason from a delay value alone.
- Prefer the existing target build and relevant tests. If hardware-in-loop, cross-compilation, or timing verification is unavailable, report that limitation and leave uncertain changes untouched.

## Examples

Remove `// Increment retry count` above `++retry_count;` if it adds no contract. Keep a verified comment such as `// Read clears the interrupt flag; do not cache.` next to an MMIO read. Do not delete a retry or a delay merely because the happy path works in a host test.
