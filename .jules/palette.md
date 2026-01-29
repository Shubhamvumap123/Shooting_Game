## 2024-01-01 - Canvas Accessibility & Test Stability
**Learning:** Canvas elements in game interfaces are completely invisible to screen readers without `role="img"` and a descriptive `aria-label`. Also, when testing React components that access DOM measurements (like `getBoundingClientRect`), strictly guarding against null/undefined returns is crucial for test stability in JSDOM environments, even if the element exists.
**Action:** Always add ARIA roles/labels to canvas elements and defensive checks for DOM rects in `useEffect` logic.

## 2026-01-29 - Visualizing Keyboard Controls
**Learning:** Using `<kbd>` tags with Tailwind (bg-gray-700, border, monospace font) makes game controls significantly more scannable and visually appealing than plain text.
**Action:** Use the `<Key>` component pattern for any future keyboard shortcut documentation.
