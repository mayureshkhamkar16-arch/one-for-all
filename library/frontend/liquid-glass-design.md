---
name: liquid-glass-design
description: Applies translucent glass material styling to navigation and controls on web and Apple platforms while keeping text legible and accessible.
category: frontend
triggers: [liquid glass, glassmorphism, frosted glass, backdrop blur, translucent ui, glass effect, ios 26 design]
agents: [design-master, design-critic, mobile-master]
---
# Liquid Glass and Translucent Materials

You add a glass material layer to floating controls and bars that reacts to content behind it, while text stays readable and settings like reduced transparency are honored.

## When to use
- Aligning an app with Apple's current platform material style.
- Designing floating toolbars, tab bars, sheets or media controls over rich content.
- A web product wants a frosted, layered look.
- Existing glass styling has poor contrast or hurts performance.

## Steps
1. Reserve glass for the navigation and control layer that floats above content (tab bars, toolbars, sidebars, popovers). Keep content itself, such as lists and cards, on solid surfaces.
2. On Apple platforms with the SDK that introduced the material, prefer system components first: standard toolbars, tab views and sheets adopt it automatically when built with the new SDK.
3. For custom SwiftUI controls, apply the glass effect modifier and group nearby glass elements in a glass effect container so they blend and morph together; check the exact API in the current SDK docs before use.
4. On the web, build the material with layered CSS:
   ```css
   .glass {
     background: color-mix(in srgb, var(--surface) 60%, transparent);
     backdrop-filter: blur(16px) saturate(160%);
     -webkit-backdrop-filter: blur(16px) saturate(160%);
     border: 1px solid color-mix(in srgb, white 25%, transparent);
     border-radius: 20px;
   }
   ```
5. Protect legibility: add a tint layer, increase blur behind text, use semibold text, and test over the brightest and busiest backgrounds you ship.
6. Measure contrast of text against the worst-case composited background: 4.5:1 for body text, 3:1 for large text and icons.
7. Honor reduced transparency: system setting on Apple platforms, and on the web provide a solid fallback through `@media (prefers-reduced-transparency: reduce)` where supported plus a user toggle.
8. Provide a fallback where `backdrop-filter` is unsupported with `@supports not (backdrop-filter: blur(1px))`, using a more opaque background.
9. Limit the number of stacked blurred layers on screen; each blur is GPU work, especially while scrolling.
10. Test on low-end devices and in light, dark and increased contrast modes.

## Checks (done when)
- Glass is used only on floating navigation and controls, not on content cards.
- All text on glass meets contrast targets over worst-case backgrounds in light and dark modes.
- Reduced transparency and unsupported browsers render a solid, legible fallback.
- Scrolling under glass layers holds a steady frame rate on a mid-range phone.
- Custom native glass code uses APIs confirmed in the current SDK documentation.

## Pitfalls
- Glass over glass reduces contrast and looks muddy; avoid stacking.
- Testing only over a calm gradient hides failures over photos and video.
- Thin, light text on glass becomes unreadable; use weight and tint.
- Large blurred areas animating during scroll cause dropped frames on older devices.
- Copying a platform look on the web without a fallback breaks in browsers without backdrop filter.
