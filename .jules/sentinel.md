## 2024-05-23 - Content Security Policy (CSP) Implementation
**Vulnerability:** Missing Content Security Policy (CSP) allowed potential loading of malicious scripts, styles, or other resources from unauthorized origins.
**Learning:** `react-scripts` (Create React App) and the current application architecture (using inline styles in `App.js` for dynamic canvas background) necessitate the use of `'unsafe-inline'` for both `script-src` and `style-src`. This weakens the CSP but is currently required for functionality.
**Prevention:** In future refactors, move inline styles to classes or CSS variables where possible, and investigate build configurations that allow hashing or nonces for scripts to remove `'unsafe-inline'`.

## 2024-05-24 - Deployment Configuration Security Gap
**Vulnerability:** Missing `vercel.json` configuration meant the application was deployed without critical security headers (e.g., `X-Frame-Options`, `X-Content-Type-Options`) despite the README indicating Vercel deployment.
**Learning:** React Single Page Applications (SPAs) handled by static hosting providers (like Vercel) require explicit configuration for server-side security headers; client-side `<meta>` tags are insufficient for headers like `X-Frame-Options` (frame-ancestors).
**Prevention:** Always verify deployment configuration files (e.g., `vercel.json`, `netlify.toml`, `firebase.json`) exist and enforce security headers, as they are the only way to apply these protections at the infrastructure level.
