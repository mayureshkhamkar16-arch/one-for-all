---
name: ios-app-icons
description: Designs and ships iOS app icons with correct sizes, light, dark and tinted variants, alternate icons and store-ready exports that pass review.
category: frontend
triggers: [ios app icon, app icon sizes, dark mode icon, tinted icon, alternate app icon, asset catalog icon, icon rejected]
agents: [design-master, mobile-master, creative-studio]
---
# iOS App Icons

You deliver an icon set that reads well at every size, includes the appearance variants the current iOS supports, builds from the asset catalog, and passes App Store checks.

## When to use
- Creating or refreshing an app icon for iOS, iPadOS or a companion watchOS or macOS app.
- Adding dark and tinted appearance variants.
- Offering user-selectable alternate icons.
- An upload failed or review flagged the icon.

## Steps
1. Design on a 1024 by 1024 px square canvas. Keep the main glyph simple and centered; it must still read at about 40 px on the home screen and in Settings.
2. Do not draw the rounded corner mask, gloss or drop shadow around the shape; the system applies the mask. Export a full square.
3. Export the App Store and primary icon as PNG in sRGB or Display P3 with no transparency (no alpha channel), since the marketing icon must be opaque.
4. Add the icon in the asset catalog `AppIcon` set. Current Xcode versions accept a single 1024 px image and generate smaller sizes; supply hand-tuned small sizes only if detail breaks down.
5. Provide appearance variants supported by your deployment target:
   - Dark: a version designed for dark backgrounds, usually with a transparent or dark background behind the glyph.
   - Tinted: a grayscale version the system colors with the user's tint.
   Design each one deliberately rather than auto-inverting.
6. For the newest layered icon style, use Apple's current icon tooling to build layered icons with depth and translucency, and check the Human Interface Guidelines for the release you target.
7. For alternate icons, add extra icon sets to the asset catalog, enable including all app icon assets in build settings, and switch at runtime with `UIApplication.shared.setAlternateIconName(_:)`, handling the completion error.
8. Test on device: home screen in light, dark and tinted modes, Spotlight, Settings, notifications, and the App Store product page preview.
9. Check legibility with Increase Contrast enabled and in small sizes on a real device.
10. Keep the source file (layers, vector glyph) in the repo or design system, with export steps documented.

## Checks (done when)
- 1024 px marketing icon is opaque PNG with square corners and no alpha channel.
- Icon reads clearly at the smallest displayed size on a physical device.
- Dark and tinted variants exist and were reviewed on device, if supported by the deployment target.
- Archive build validates in Xcode without icon warnings.
- Alternate icons switch at runtime and errors are handled.

## Pitfalls
- Pre-rounded corners produce a double mask and visible edges.
- Transparent pixels in the marketing icon cause upload validation failures.
- Fine text or thin lines vanish at small sizes; avoid words in icons.
- Auto-generated dark variants often lose brand contrast; design them by hand.
- Using third-party logos or trademarks in the icon can trigger review rejection; use original artwork.
