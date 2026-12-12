---
name: frontend-a11y-components
description: Builds accessible interactive components such as dialogs, menus, tabs, comboboxes and toasts with correct roles, focus and keyboard support.
category: frontend
triggers: [accessible modal, aria, focus trap, accessible dropdown, combobox, tabs keyboard, aria live, accessible component]
agents: [qa-perf-a11y-master, design-master, tdd-loop]
---
# Accessible Interactive Components

You ship widgets that expose correct names, roles and states, manage focus, and follow expected keyboard patterns across screen readers.

## When to use
- Building a dialog, menu, tabs, accordion, combobox, tooltip, toast or date picker.
- A custom `div` acts as a button or link.
- Screen reader users cannot tell what changed after an action.
- Reviewing a component library for accessibility.

## Steps
1. Use native elements first: `<button>`, `<a href>`, `<input>`, `<select>`, `<details>`, and `<dialog>` with `showModal()`. Native elements bring roles and keyboard handling for free.
2. If you need a custom widget, follow the WAI-ARIA Authoring Practices pattern for it, or use a tested headless library.
3. Name everything: visible label, `aria-label` only when no visible text exists, `aria-labelledby` to reuse visible text. Icon buttons need a name.
4. Dialogs: move focus into the dialog on open, trap Tab inside, close on Escape, return focus to the trigger, set `aria-modal="true"` and label it with its heading. Make background content inert (`inert` attribute).
5. Menus and listboxes: roving `tabindex` or `aria-activedescendant`, arrow keys to move, Home and End, typeahead for long lists, Escape to close.
6. Tabs: `role="tablist"`, `tab`, `tabpanel`, `aria-selected`, `aria-controls`; arrow keys move between tabs.
7. Combobox: `role="combobox"` on the input with `aria-expanded`, `aria-controls`, and `aria-activedescendant` pointing to the active option.
8. Announce async changes with a live region that exists before content changes:
   ```html
   <div role="status" aria-live="polite" class="sr-only" id="cart-status"></div>
   ```
   Use `role="alert"` only for urgent errors.
9. Focus styles: use `:focus-visible` with a 2 px or thicker outline at 3:1 contrast; never remove outlines without a replacement.
10. Respect `prefers-reduced-motion` for animations and keep touch targets at least 24 by 24 CSS px, 44 by 44 preferred.
11. Test with keyboard, a screen reader, and automated checks (`jest-axe`, Storybook a11y addon).

## Checks (done when)
- Every interactive element is reachable and operable by keyboard with a visible focus ring.
- Accessibility tree shows the correct role, name and state for each widget.
- Dialog focus enters, stays trapped, and returns to the trigger on close.
- Async updates are announced by a screen reader.
- axe reports zero violations for each component story.

## Pitfalls
- `role="button"` on a `div` without `tabindex="0"` and Enter or Space handlers is not a button.
- `aria-hidden="true"` on a focusable element creates ghost focus; remove it from tab order too.
- Injecting a live region at the same time as its content often is not announced; render the region first.
- Tooltips that hold essential info are unreachable on touch; put the info in visible text.
- Over-using ARIA can make things worse; no ARIA is better than wrong ARIA.
