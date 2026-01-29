## 2024-05-23 - Content Security Policy (CSP) Implementation
**Vulnerability:** Missing Content Security Policy (CSP) allowed potential loading of malicious scripts, styles, or other resources from unauthorized origins.
**Learning:** `react-scripts` (Create React App) and the current application architecture (using inline styles in `App.js` for dynamic canvas background) necessitate the use of `'unsafe-inline'` for both `script-src` and `style-src`. This weakens the CSP but is currently required for functionality.
**Prevention:** In future refactors, move inline styles to classes or CSS variables where possible, and investigate build configurations that allow hashing or nonces for scripts to remove `'unsafe-inline'`.

## 2024-10-24 - Vercel Security Headers
**Vulnerability:** Missing security headers (X-Frame-Options, X-Content-Type-Options, etc.) on Vercel deployment.
**Learning:** `vercel.json` is the standard way to configure response headers for Vercel deployments, ensuring defense-in-depth against clickjacking, MIME sniffing, and XSS.
**Prevention:** Always include a `vercel.json` with strict security headers for Vercel-hosted projects.
