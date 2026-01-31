## 2024-01-01 - Canvas Accessibility & Test Stability
**Learning:** Canvas elements in game interfaces are completely invisible to screen readers without `role="img"` and a descriptive `aria-label`. Also, when testing React components that access DOM measurements (like `getBoundingClientRect`), strictly guarding against null/undefined returns is crucial for test stability in JSDOM environments, even if the element exists.
**Action:** Always add ARIA roles/labels to canvas elements and defensive checks for DOM rects in `useEffect` logic.

## 2025-02-17 - Keyboard Instruction Patterns
**Learning:** Replacing plain text key descriptions (e.g., "W / Up") with visually distinct `<kbd>` style components significantly reduces cognitive load and improves scanability for game instructions.
**Action:** Use a standardized `<Key>` component for all keyboard shortcuts in help/instruction modals to ensure consistency and readability.
