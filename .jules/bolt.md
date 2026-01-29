## 2024-05-22 - [Double Splice Anti-Pattern]
**Learning:** Calling `splice` twice on the same index in a loop (e.g. for logging then removing) is a critical correctness and performance bug. It removes two elements and causes index misalignment.
**Action:** Always verify `splice` usage. Iterate backwards when removing elements from an array in a loop.

## 2024-05-23 - [Splicing in Forward Loops]
**Learning:** Using `splice` inside a forward `forEach` or `for` loop causes elements to be skipped because the array indices shift down. This is a correctness bug that also wastes performance on O(N) `indexOf` lookups if used to find the element again.
**Action:** Use a reverse `for` loop (`for (let i = len - 1; i >= 0; i--)`) when modifying the array being iterated. This avoids index shifting issues and allows direct index access (O(1)).
