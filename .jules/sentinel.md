## 2024-05-23 - Content Security Policy (CSP) Implementation
**Vulnerability:** Missing Content Security Policy (CSP) allowed potential loading of malicious scripts, styles, or other resources from unauthorized origins.
**Learning:** `react-scripts` (Create React App) and the current application architecture (using inline styles in `App.js` for dynamic canvas background) necessitate the use of `'unsafe-inline'` for both `script-src` and `style-src`. This weakens the CSP but is currently required for functionality.
**Prevention:** In future refactors, move inline styles to classes or CSS variables where possible, and investigate build configurations that allow hashing or nonces for scripts to remove `'unsafe-inline'`.

## 2024-05-24 - Unpatchable Vulnerability in `react-scripts`
**Vulnerability:** `react-scripts@5.0.1` introduces a high-severity vulnerability in `nth-check` (via nested dependencies) that cannot be easily patched.
**Learning:** Attempting to force dependency resolutions or upgrade `react-scripts` risks breaking the build environment or requiring an "eject", which significantly alters the project structure. The current architecture accepts this risk to maintain stability.
**Prevention:** Future security efforts should prioritize migrating away from `react-scripts` (e.g., to Vite) rather than patching individual sub-dependencies within the legacy framework.
