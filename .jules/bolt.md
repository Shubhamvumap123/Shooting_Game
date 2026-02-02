## 2024-05-22 - [Double Splice Anti-Pattern]
**Learning:** Calling `splice` twice on the same index in a loop (e.g. for logging then removing) is a critical correctness and performance bug. It removes two elements and causes index misalignment.
**Action:** Always verify `splice` usage. Iterate backwards when removing elements from an array in a loop.

## 2024-05-24 - [Canvas Context Optimization]
**Learning:** In high-frequency render loops (like particle systems), constructing color strings (e.g., `rgba(255, 255, 255, ${opacity})`) generates significant garbage and requires string parsing by the canvas engine.
**Action:** Use `ctx.globalAlpha` with a static `ctx.fillStyle` to control opacity. This avoids string allocation and parsing. Remember to reset `globalAlpha` to 1.0 afterwards.
