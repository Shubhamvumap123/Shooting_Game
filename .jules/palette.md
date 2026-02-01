## 2024-01-01 - Canvas Accessibility & Test Stability
**Learning:** Canvas elements in game interfaces are completely invisible to screen readers without `role="img"` and a descriptive `aria-label`. Also, when testing React components that access DOM measurements (like `getBoundingClientRect`), strictly guarding against null/undefined returns is crucial for test stability in JSDOM environments, even if the element exists.
**Action:** Always add ARIA roles/labels to canvas elements and defensive checks for DOM rects in `useEffect` logic.

## 2024-05-24 - Semantic Keyboard Shortcuts
**Learning:** Using the semantic `<kbd>` element for keyboard shortcuts provides better structural meaning than plain `<span>` tags. Styling them with a "keycap" visual (borders, shadows, monospaced font) significantly improves scannability in instructions.
**Action:** Use a reusable `<Key>` component wrapping `<kbd>` for all keyboard instructions in the UI.
