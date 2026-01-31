## 2024-05-22 - [Double Splice Anti-Pattern]
**Learning:** Calling `splice` twice on the same index in a loop (e.g. for logging then removing) is a critical correctness and performance bug. It removes two elements and causes index misalignment.
**Action:** Always verify `splice` usage. Iterate backwards when removing elements from an array in a loop.

## 2026-01-31 - [Canvas Optimization: GlobalAlpha & Caching]
**Learning:** Constructing dynamic `fillStyle` strings (e.g., `rgba(255, 255, 255, ${opacity})`) in a tight loop forces expensive color parsing and string allocation. Using `ctx.globalAlpha` with a static fillStyle is significantly faster.
**Action:** When rendering many particles with varying opacity, cache `Date.now()` outside the loop and use `ctx.globalAlpha`.
