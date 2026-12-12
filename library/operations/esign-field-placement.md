---
name: esign-field-placement
description: Places e-signature fields on contracts reliably with anchor text or coordinates, signer roles, routing order and verification before sending.
category: operations
triggers: [e signature fields, signature placement, signer roles, signing order, anchor tags, send for signature, esign template, initials field]
agents: [integrations, qa-jury]
---
# E-Signature Field Placement

Every signature, initials, date and text field lands in the right spot for the right signer, in the right order, and is verified on a test envelope before real sending.

## When to use
- Sending contracts for signature through an e-sign provider's UI or API.
- Generated PDFs vary in length so fixed coordinates break.
- Signers complain of fields in the wrong place or missing.
- Building a reusable signing template.

## Steps
1. Define signer roles, not people: for example `Customer Signer`, `Company Signer`, `Witness`. Assign recipients to roles at send time.
2. Set routing order: who signs first, who only receives a copy, and whether signers act in parallel.
3. Choose placement method:
   - Anchor text (preferred for generated documents): put a unique marker string in the document, such as `/sig1/`, and ask the provider to place the field relative to it. Render markers in white or tiny text so they do not show.
   - Fixed coordinates (only for static PDFs): page number plus x and y. Check the provider's units and coordinate origin (top-left vs bottom-left) before converting.
4. Use one unique anchor per field and role (`/sig_customer/`, `/date_customer/`, `/init_customer_p3/`). Reused anchors place fields on every match.
5. Add the fields each role needs: signature, initials on pages that require them, date signed (auto-filled), name, title, and required text or checkbox fields with validation.
6. Mark required fields as required and set read-only for prefilled data so signers cannot edit agreed values.
7. Send a test envelope to internal test addresses. Open it as each role on desktop and mobile; confirm every field is visible, aligned and assigned to the correct role.
8. Save as a template once correct; version the template when the document changes.
9. After completion, store the signed PDF and the completion certificate or audit trail with the contract record.

## Checks (done when)
- Each anchor string appears exactly once per intended field in the source document.
- The test envelope shows every field in place for every role on desktop and mobile.
- Routing order matches the approval flow.
- No signer can edit prefilled commercial values.
- Signed document and audit trail are stored together.

## Pitfalls
- Visible anchor text in the final PDF; hide it with white or tiny text and check the render.
- Coordinates computed with the wrong origin, putting fields upside down on the page.
- Fields assigned to the wrong role, letting one party sign for another.
- Changing the document template without updating anchors.
- Some document types (for example certain property, family or notarized documents in many jurisdictions) need wet ink or qualified signatures; check with legal counsel before using simple e-signatures for them.
