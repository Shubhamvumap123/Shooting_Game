## 2024-05-22 - [Double Splice Anti-Pattern]
**Learning:** Calling `splice` twice on the same index in a loop (e.g. for logging then removing) is a critical correctness and performance bug. It removes two elements and causes index misalignment.
**Action:** Always verify `splice` usage. Iterate backwards when removing elements from an array in a loop.

## 2024-05-23 - [Canvas Particle Optimization]
**Learning:** Constructing color strings (e.g., `rgba(...)`) inside a high-frequency loop (50+ iterations per frame) creates significant garbage collection overhead and parsing costs.
**Action:** Use `ctx.globalAlpha` combined with a static `ctx.fillStyle` outside the loop to achieve opacity effects without string manipulation.
