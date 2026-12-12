---
name: electron-or-tauri-desktop
description: Chooses between Electron and Tauri for a desktop app, then builds it securely with locked-down IPC, signing, notarization and auto-updates.
category: frontend
triggers: [electron, tauri, desktop app, electron security, tauri vs electron, auto update desktop, code signing desktop]
agents: [security-master, devops-master, archify]
---
# Desktop Apps with Electron or Tauri

You pick the right shell for the product, wire a minimal and validated bridge between web UI and native code, and ship signed, auto-updating builds for each OS.

## When to use
- Turning a web app into a desktop app for Windows, macOS and Linux.
- Choosing between Electron and Tauri.
- Auditing an existing desktop app for security.
- Setting up code signing, notarization and updates.

## Steps
1. Choose:
   - Electron: bundles Chromium and Node.js, so rendering is identical on every OS and the Node ecosystem is available; larger installers and memory use.
   - Tauri: uses the system webview (WebView2 on Windows, WKWebView on macOS, WebKitGTK on Linux) with a Rust backend; small binaries, but rendering differences between webviews must be tested.
2. Electron hardening for every `BrowserWindow`: `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`, and a preload script that exposes a narrow API:
   ```js
   // preload.js
   const { contextBridge, ipcRenderer } = require("electron");
   contextBridge.exposeInMainWorld("api", {
     openFile: () => ipcRenderer.invoke("file:open"),
   });
   ```
   Never expose `ipcRenderer` itself.
3. Validate every IPC message in the main process: check the sender frame URL, validate arguments with a schema, and allow only known channels.
4. Tauri hardening: expose only needed commands with `#[tauri::command]`, grant permissions per window through capability files, and scope file system and shell access to specific paths and programs.
5. Set a strict Content Security Policy, load only local app content, and block navigation and new windows to untrusted origins; open external links in the system browser.
6. Keep secrets out of the renderer; store credentials in the OS keychain through a native module or plugin.
7. Package with Electron Forge or electron-builder, or `tauri build`, producing installers per OS.
8. Sign and notarize: Authenticode signing on Windows, Developer ID signing plus notarization on macOS. Keep certificates in CI secrets as `<SIGNING_CERT>` placeholders, never in the repo.
9. Ship auto-updates over HTTPS with signed update artifacts (Electron's updater with a release server, or the Tauri updater plugin with its signing key pair). Test update from the previous version.
10. Keep the framework updated; browser engine and runtime security fixes land frequently.
11. Test on all three OSes in CI and with an e2e tool that supports the shell.

## Checks (done when)
- Electron windows run with context isolation, sandbox on and Node integration off; or Tauri capabilities grant only listed permissions.
- Every IPC handler validates sender and input.
- CSP blocks inline scripts and remote code.
- Installers are signed, macOS builds are notarized, and OS warnings do not appear on a clean machine.
- Auto-update from the previous release succeeds and verifies signatures.

## Pitfalls
- Loading remote websites in a privileged window lets any XSS reach native APIs.
- A preload that forwards arbitrary channels is equivalent to Node integration.
- Assuming Tauri renders identically everywhere; test each webview, especially WebKitGTK on Linux.
- Unsigned builds trigger OS warnings and may be blocked by enterprise policies.
- Losing the updater signing key prevents future updates; store it securely with backup.
