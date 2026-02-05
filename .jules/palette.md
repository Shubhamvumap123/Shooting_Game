## 2024-01-01 - Canvas Accessibility & Test Stability
**Learning:** Canvas elements in game interfaces are completely invisible to screen readers without `role="img"` and a descriptive `aria-label`. Also, when testing React components that access DOM measurements (like `getBoundingClientRect`), strictly guarding against null/undefined returns is crucial for test stability in JSDOM environments, even if the element exists.
**Action:** Always add ARIA roles/labels to canvas elements and defensive checks for DOM rects in `useEffect` logic.

## 2024-05-24 - Visual Keyboard Shortcuts
**Learning:** Using visual representations (like `<kbd>` style keycaps) for keyboard shortcuts instead of plain text significantly improves scannability and adds a polished feel to the UI.
**Action:** Use the `<Key>` component for any future keyboard instruction text.
