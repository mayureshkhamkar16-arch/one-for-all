---
name: forms-and-validation
description: Builds accessible forms with schema validation shared by client and server, clear errors, safe submission and no lost user input.
category: frontend
triggers: [form validation, react hook form, zod form, form errors, server validation, form accessibility, multi step form]
agents: [qa-perf-a11y-master, security-master, tdd-loop]
---
# Forms and Validation

You ship forms that validate with one schema on client and server, announce errors accessibly, prevent double submits, and never drop typed input.

## When to use
- Building sign up, checkout, settings or any data entry form.
- Validation rules differ between frontend and backend.
- Users report lost input, unclear errors, or duplicate submissions.
- Making a multi-step or dynamic field form.

## Steps
1. Define one schema per form (Zod, Valibot, or Yup) in a shared module imported by both client and server code.
2. Wire it to a form library (React Hook Form with its resolver, TanStack Form, VeeValidate, Angular typed forms, or SvelteKit actions).
   ```tsx
   const form = useForm<SignUp>({ resolver: zodResolver(SignUpSchema), mode: "onBlur" });
   ```
3. Validate on blur and on submit, not on every keystroke for untouched fields; re-validate a field on change after it has shown an error.
4. Mark up each field accessibly: visible `<label for>`, `aria-invalid="true"` when in error, error text linked by `aria-describedby`, and `autocomplete` tokens (`email`, `new-password`, `street-address`).
5. On submit failure, move focus to the first invalid field or an error summary with links to fields.
6. Use correct input types (`type="email"`, `inputmode="numeric"`) and do not block paste.
7. Disable the submit button or ignore repeat clicks while a request is in flight, and send an idempotency key for payments or orders.
8. Validate again on the server with the same schema; return field errors in a structured shape and map them back onto fields.
9. Preserve input on errors and navigation: keep values after a failed submit, and warn before leaving a dirty form.
10. For multi-step forms, validate each step's sub-schema, keep data in one form state, and allow going back without loss.
11. Write tests for valid submit, each rule, server error mapping, and keyboard-only completion.

## Checks (done when)
- Client and server import the same schema, and the server rejects invalid payloads sent directly.
- Every input has a programmatic label; errors are announced by a screen reader.
- Submitting with errors focuses the first problem.
- Double clicking submit creates one record.
- Input survives a failed submit and a server error.

## Pitfalls
- Trusting client validation alone; any request can be forged.
- Placeholder text used as the only label disappears on typing and fails accessibility.
- Showing errors on pristine fields as the user types the first character feels hostile.
- Over-strict rules on names, phone numbers and addresses reject real people worldwide; keep rules permissive and locale aware.
- Clearing the whole form on a server error loses user work.
