// Axe rule ID to WCAG Success Criterion map.
// Used by qa-perf-a11y-master to translate axe findings into WCAG references
// in the final a11y report.
//
// Keep narrow: only rules OFA actually surfaces in checklists. Extend when a
// new rule appears in the lint output and is not yet mapped.

export const AXE_TO_SC = {
  "color-contrast": ["1.4.3"],
  "color-contrast-enhanced": ["1.4.6"],
  "image-alt": ["1.1.1"],
  "input-image-alt": ["1.1.1"],
  "input-button-name": ["4.1.2"],
  "button-name": ["4.1.2"],
  "link-name": ["2.4.4", "4.1.2"],
  "label": ["1.3.1", "3.3.2", "4.1.2"],
  "form-field-multiple-labels": ["3.3.2"],
  "aria-allowed-attr": ["4.1.2"],
  "aria-required-attr": ["4.1.2"],
  "aria-required-children": ["1.3.1"],
  "aria-required-parent": ["1.3.1"],
  "aria-roles": ["4.1.2"],
  "aria-valid-attr": ["4.1.2"],
  "aria-valid-attr-value": ["4.1.2"],
  "html-has-lang": ["3.1.1"],
  "html-lang-valid": ["3.1.1"],
  "valid-lang": ["3.1.2"],
  "landmark-one-main": ["1.3.1"],
  "landmark-unique": ["1.3.1"],
  "region": ["1.3.1"],
  "heading-order": ["1.3.1"],
  "page-has-heading-one": ["1.3.1", "2.4.6"],
  "duplicate-id": ["4.1.1"],
  "duplicate-id-active": ["4.1.1"],
  "duplicate-id-aria": ["4.1.1"],
  "frame-title": ["4.1.2"],
  "list": ["1.3.1"],
  "listitem": ["1.3.1"],
  "definition-list": ["1.3.1"],
  "dlitem": ["1.3.1"],
  "td-headers-attr": ["1.3.1"],
  "th-has-data-cells": ["1.3.1"],
  "scope-attr-valid": ["1.3.1"],
  "autocomplete-valid": ["1.3.5"],
  "meta-viewport": ["1.4.10"],
  "meta-refresh": ["2.2.1", "3.2.5"],
  "bypass": ["2.4.1"],
  "tabindex": ["2.4.3"],
  "focus-order-semantics": ["2.4.3"],
  "target-size": ["2.5.8"],
  "document-title": ["2.4.2"],
  "nested-interactive": ["4.1.2"],
};

export function wcagFor(ruleId) {
  return AXE_TO_SC[ruleId] || [];
}
