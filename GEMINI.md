















# Engineering Rules & Guidelines

Strict engineering rules that must be followed for every task in this repository:

## 1. Tech Stack & Styling
- **Core Technologies:** Use React, TypeScript, Three.js (already installed), and Lucide React icons (already installed).
- **Styling Standards:** Write clean, modular modern CSS in `src/index.css` using dark-mode glassmorphism, smooth CSS transitions, and responsive layouts.
- **Dependency Constraint:** Do not install Tailwind CSS unless explicitly requested.

## 2. Zero Placeholder Policy
- **No Incomplete Implementations:** Never leave `TODO` comments, empty functions, or dummy lorem ipsum text.
- **Full Interactivity:** Every button, navigation tab, and 3D scene must be fully interactive and functional.

## 3. Anti-Cheat & Security Policy
- **Secret Protection:** Never hardcode API keys or secrets in frontend files. Always use environment variables or appropriate secure handling.
- **Test Integrity:** Never delete or weaken existing tests to pass checks.

## 4. Mandatory Self-Verification Loop
- **Build Verification:** After creating or editing any files, you MUST run `npm run build` in the terminal.
- **Automated Fixes:** If TypeScript or Vite reports any error, read the error and resolve it automatically before completing your response.
