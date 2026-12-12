---
name: tailwind-at-scale
description: Runs Tailwind CSS across large codebases with theme tokens, component extraction, class sorting and lint rules so markup stays readable.
category: frontend
triggers: [tailwind, tailwind v4, tailwind config, tailwind theme, class sorting, tailwind components, utility css]
agents: [design-master, language-reviewer, code-review-jury]
---
# Tailwind CSS at Scale

You get a Tailwind setup driven by design tokens, consistent class ordering, reusable components instead of copy-pasted class strings, and safe conditional classes.

## When to use
- Several teams use Tailwind and class strings have become long and inconsistent.
- Brand colors and spacing are set with arbitrary values everywhere.
- Upgrading to Tailwind v4 and its CSS-first configuration.
- Dark mode or theming needs to work with utilities.

## Steps
1. Install with the integration for your bundler (for Vite, the `@tailwindcss/vite` plugin) and import Tailwind in your main CSS with `@import "tailwindcss";` in v4.
2. Define tokens as theme variables so utilities are generated from them:
   ```css
   @import "tailwindcss";
   @theme inline {
     --color-brand-600: oklch(0.55 0.2 260);
     --color-surface: var(--surface);
     --font-sans: "Inter", system-ui, sans-serif;
   }
   ```
   On v3, put the same values under `theme.extend` in `tailwind.config`.
3. Ban arbitrary values for tokens that exist (`bg-[#3b5bdb]`, `p-[13px]`); add a token instead. Allow arbitrary values only for one-off layout math.
4. Sort classes automatically with `prettier-plugin-tailwindcss` so diffs stay clean.
5. Extract components, not `@apply` soup: when a class string repeats three times, make a framework component (`<Button variant="primary">`). Use `@apply` only for styling third-party markup you cannot change.
6. Manage variants with a small helper such as `class-variance-authority` or `tailwind-variants`, and merge conflicting classes with `tailwind-merge`:
   ```ts
   const button = cva("inline-flex items-center rounded-md font-medium", {
     variants: { intent: { primary: "bg-brand-600 text-white", ghost: "bg-transparent" },
                 size: { sm: "h-8 px-3", md: "h-10 px-4" } },
     defaultVariants: { intent: "primary", size: "md" },
   });
   ```
7. Never build class names by string concatenation (`"bg-" + color`); the scanner only sees full class names in source. Map values to complete class strings.
8. Implement dark mode with semantic CSS variables switched by a `data-theme` attribute, so components use `bg-surface` rather than paired `dark:` classes everywhere.
9. Make sure Tailwind scans every source folder, including shared packages in a monorepo (v4 `@source` directive or v3 `content` globs).
10. Keep focus styles visible with `focus-visible:` utilities and test contrast for token pairs.

## Checks (done when)
- Prettier sorts classes in CI and the check passes.
- Arbitrary color and spacing values are near zero and reviewed.
- Repeated class strings are extracted into components with variants.
- No dynamically concatenated class names exist; production CSS includes every used class.
- Theme switching works by changing CSS variables only.

## Pitfalls
- Large `@apply` blocks recreate a hand-written CSS system with worse tooling.
- Conflicting classes passed via props (`p-2` and `p-4`) resolve by stylesheet order, not markup order; use `tailwind-merge`.
- Missing scan paths for shared packages drop classes in production only.
- Upgrading from v3 to v4 without the official upgrade guide and tool breaks config and renamed utilities.
- Removing focus outlines with `outline-none` and no replacement fails accessibility.
