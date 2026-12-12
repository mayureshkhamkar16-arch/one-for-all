---
name: html-to-vue-migration
description: Migrates static HTML and jQuery pages to Vue 3 components incrementally, keeping the site working and the visual output unchanged.
category: frontend
triggers: [html to vue, jquery to vue, migrate to vue, legacy frontend, convert html components, incremental migration]
agents: [migration-safety, slice-builder, tdd-loop]
---
# Migrating HTML and jQuery to Vue

You replace legacy markup and jQuery behavior with Vue 3 components one region at a time, with visual and behavior parity checked at each step.

## When to use
- A server-rendered or static site uses jQuery plugins and inline scripts that are hard to change.
- Adding interactive features to legacy pages keeps breaking other parts.
- Planning a gradual move to a component framework without a big-bang rewrite.
- Converting a purchased HTML template into reusable components.

## Steps
1. Inventory pages, shared fragments (header, footer, cards, forms), and every jQuery plugin and global script. Note which behaviors are critical.
2. Capture a baseline: full-page screenshots at mobile and desktop widths, plus a short e2e test for each critical behavior (menu, form submit, filters).
3. Add Vite with the Vue plugin alongside the existing site; build to an assets folder the current pages can load.
4. Mount Vue islands into existing pages instead of rewriting whole pages:
   ```ts
   import { createApp } from "vue";
   import ProductFilter from "./ProductFilter.vue";
   document.querySelectorAll("[data-vue='product-filter']").forEach(el =>
     createApp(ProductFilter, { ...(el as HTMLElement).dataset }).mount(el));
   ```
5. Convert one region at a time, leaf first: copy markup into a `.vue` template, convert `class` toggles to `:class`, inline handlers to `@click`, and repeated markup to `v-for` with keys.
6. Replace jQuery behaviors with Vue state: `.show()` and `.hide()` become `v-show` or `v-if`, `.on()` handlers become component events, DOM reads become refs or state.
7. Replace jQuery plugins with maintained Vue or vanilla equivalents, or wrap a plugin in a component that initializes in `onMounted` and destroys in `onBeforeUnmount`.
8. Keep CSS as is first; scope later with `<style scoped>` or CSS modules once parity holds.
9. Pass server data via `data-*` attributes or an embedded JSON script tag, and sanitize any HTML before using `v-html`.
10. After each region: compare screenshots, run e2e, then delete the old script for that region.
11. When all regions on a page are Vue, decide whether to keep islands or move the page to a Vue router app or a meta-framework.

## Checks (done when)
- Visual diff of each migrated page is within an agreed threshold at mobile and desktop widths.
- E2E tests for critical behaviors pass before and after each region.
- No jQuery code touches DOM owned by a Vue component.
- Removed scripts are deleted, not left commented out.
- jQuery is removed from the bundle once no region needs it.

## Pitfalls
- jQuery and Vue editing the same DOM node causes lost updates; one owner per element.
- Rewriting every page at once stalls the project; migrate by region with releases in between.
- Using `v-html` with unsanitized server strings opens XSS.
- Global CSS from the template clashes with component styles; keep the old stylesheet until scoping is planned.
- Plugins initialized before Vue mounts bind to elements that get replaced; initialize inside components.
