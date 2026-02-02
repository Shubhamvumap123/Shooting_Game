## 2024-05-23 - Content Security Policy (CSP) Implementation
**Vulnerability:** Missing Content Security Policy (CSP) allowed potential loading of malicious scripts, styles, or other resources from unauthorized origins.
**Learning:** `react-scripts` (Create React App) and the current application architecture (using inline styles in `App.js` for dynamic canvas background) necessitate the use of `'unsafe-inline'` for both `script-src` and `style-src`. This weakens the CSP but is currently required for functionality.
**Prevention:** In future refactors, move inline styles to classes or CSS variables where possible, and investigate build configurations that allow hashing or nonces for scripts to remove `'unsafe-inline'`.

## 2024-05-23 - Missing Vercel Security Configuration
**Vulnerability:** `vercel.json` was completely missing, meaning the application relied solely on default Vercel settings and HTML meta tags for security, missing crucial headers like `X-Frame-Options` and `Permissions-Policy`.
**Learning:** Deployment-specific configuration files (like `vercel.json`) are often overlooked in source control or initial setup, leaving production environments less secure than assumed. Security checks must verify the *presence* of these config files, not just the code.
**Prevention:** Always verify the existence and content of deployment configuration files during security audits.
