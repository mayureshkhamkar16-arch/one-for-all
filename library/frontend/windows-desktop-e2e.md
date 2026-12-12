---
name: windows-desktop-e2e
description: Automates end-to-end tests for Windows desktop apps using UI Automation tooling, stable automation ids and CI runners with interactive sessions.
category: frontend
triggers: [windows ui test, desktop e2e, wpf automation, winui test, ui automation, appium windows, flaui, electron e2e windows]
agents: [test-swarm, qa-jury, ci-pipeline]
---
# Windows Desktop End-to-End Tests

You get a reliable e2e suite for a Windows app (WPF, WinForms, WinUI, or Electron and WebView2) that finds controls by stable ids and runs in CI.

## When to use
- Manual regression testing of a Windows desktop app takes days.
- Existing UI tests are flaky or break on every layout change.
- Choosing a framework for Windows UI automation.
- Running desktop tests in CI.

## Steps
1. Pick the driver by app type:
   - Native apps (WPF, WinForms, WinUI, Win32): a UI Automation based library such as FlaUI for .NET, or Appium with a Windows driver for cross-language WebDriver tests.
   - Electron apps: Playwright's Electron support, which launches the app and drives its windows.
   - WebView2 content inside native apps: drive the web content through the webview's remote debugging with a browser automation tool, and the native shell with UI Automation.
   Check the maintenance status of any driver before adopting it.
2. Inspect the UI tree with Accessibility Insights for Windows or Inspect from the Windows SDK, and confirm each control exposes name, control type and an automation id.
3. Add stable automation ids in code: `AutomationProperties.AutomationId` in XAML, `AccessibleName` or `Name` in WinForms. Ids should not change with text or translation.
4. Write tests around user flows with page objects per window:
   ```csharp
   using var app = Application.Launch(@"<path-to-app.exe>");
   using var automation = new UIA3Automation();
   var window = app.GetMainWindow(automation);
   window.FindFirstDescendant(cf => cf.ByAutomationId("SaveButton")).AsButton().Invoke();
   ```
5. Wait for conditions (element enabled, window title, text value) with timeouts and retries, never fixed sleeps only.
6. Reset state per test: fresh user profile folder, seeded config files, and a clean temp directory passed through command-line arguments or environment variables.
7. Handle system dialogs (file open, UAC-free paths) by using test hooks or known paths; avoid tests that require elevation.
8. Run in CI on Windows runners with an interactive desktop session, since UI Automation needs a logged-in desktop; set a fixed screen resolution and scaling (100 and 150 percent if DPI matters).
9. Capture screenshots, UI tree dumps and app logs on failure as CI artifacts.
10. Tag a fast smoke subset for every pull request and run the full suite nightly.

## Checks (done when)
- Every control used by tests has a stable automation id independent of display text.
- Suite passes 10 consecutive runs in CI with no retries needed.
- Failures attach a screenshot, UI tree and logs.
- Tests run at more than one DPI scale if the app supports high DPI.
- Smoke subset finishes within 10 minutes on pull requests.

## Pitfalls
- Locating by visible text breaks with translation and copy changes; use automation ids.
- Running UI tests as a service without a desktop session finds no windows.
- Coordinates-based clicks break with DPI and resolution changes.
- Shared app data between tests causes order-dependent failures; isolate profiles.
- Adopting an unmaintained driver locks you into old Windows and language versions; verify current support first.
