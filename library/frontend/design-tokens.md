---
name: design-tokens
description: Defines and ships design tokens from one source to CSS, JS and native platforms, with semantic layers that support theming and dark mode.
category: frontend
triggers: [design tokens, css variables, theme tokens, dark mode, style dictionary, token pipeline, semantic colors]
agents: [design-master, figma-export, design-critic]
---
# Design Tokens Pipeline

You get one token source with primitive and semantic layers, generated outputs for every platform, and themes that switch by changing semantic values only.

## When to use
- Colors and spacing are hard-coded across components.
- Adding dark mode, high contrast, or brand themes.
- Web and native apps must share the same visual values.
- Designers and engineers keep separate, drifting palettes.

## Steps
1. Choose a source format: JSON in the W3C Design Tokens Community Group shape (`$value`, `$type`) is a good portable default.
2. Define three layers:
   - Primitive: raw scales (`color.blue.600`, `space.4`, `radius.2`).
   - Semantic: purpose names that reference primitives (`color.bg.surface`, `color.text.muted`, `color.border.focus`).
   - Component (optional): `button.primary.bg` referencing semantic tokens.
   ```json
   { "color": { "bg": { "surface": { "$type": "color", "$value": "{color.neutral.0}" } } } }
   ```
3. Components consume semantic or component tokens only, never primitives.
4. Generate outputs with a build tool such as Style Dictionary: CSS custom properties, a typed TS module, and native formats (Android XML or Compose, iOS Swift) as needed.
5. Implement themes by overriding semantic tokens under a selector:
   ```css
   :root { --color-bg-surface: #ffffff; }
   [data-theme="dark"] { --color-bg-surface: #111418; }
   ```
   Respect `prefers-color-scheme` for the default and store the user's explicit choice.
6. Check contrast for every text and background semantic pair in every theme: 4.5:1 for body text, 3:1 for large text and UI component boundaries (WCAG 2.2 AA).
7. Use a spacing scale on a 4 or 8 pixel base and a modular type scale; express type in `rem` so user font settings apply.
8. Sync with the design tool through variables export or a tokens plugin, and review token changes in pull requests like code.
9. Version the token package and note renames in the changelog; keep aliases for one release before removing old names.

## Checks (done when)
- Token build runs in CI and outputs are generated, never hand edited.
- No component style references a primitive token or a literal color.
- Theme switch changes only semantic token values and needs no component edits.
- An automated contrast check passes for all semantic text pairs in every theme.
- Design tool variables and code tokens have the same names and values.

## Pitfalls
- Naming semantic tokens after colors (`color.blue-button`) breaks when the brand changes; name by role.
- Too many component tokens recreate every style as a token; add them only for real theming needs.
- Dark mode made by inverting colors gives harsh contrast and wrong elevation; design the dark palette.
- Using `px` for type ignores user font size preferences; use `rem`.
- Flash of wrong theme on load; set the theme attribute in an inline script before first paint.
