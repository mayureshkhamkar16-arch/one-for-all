---
name: onboarding-activation
description: Defines the activation event and redesigns onboarding to shorten time to value, with funnel tracking and tests; use when signups fail to become users.
category: growth
triggers: [onboarding, activation, aha moment, time to value, user onboarding, signup drop-off, first run experience, activation rate, setup checklist]
agents: [growth-master, ux-research-jury, design-critic]
---
# Onboarding and activation

Finds the action that predicts long-term retention, then removes every step between signup and that action that does not need to be there.

## When to use
- Many signups never return after day one.
- The team cannot say what "activated" means.
- Onboarding has grown into long tours and forms.
- Launching a new product or a major workflow.

## Steps
1. Define activation from data: compare users retained at week 4 vs churned, and find early actions (first 1 to 7 days) that best separate them, for example "created a project and invited a teammate within 3 days". Validate it is an action users take, not a vanity click.
2. Name the event in analytics (for example `activated`) with properties for time since signup and path taken.
3. Map the current funnel step by step from landing to activation. Record drop-off at each step and median time to activate.
4. Watch 5 to 10 session recordings or run 5 moderated tests with new users; note confusion points and where they wait.
5. Cut and defer:
   - Remove fields not needed before first value (ask for company size later).
   - Offer social or single sign-on where appropriate.
   - Replace empty states with templates, sample data or a one-click starter.
   - Defer settings, integrations and invites until after first value unless they are the value.
6. Guide toward one action: a short checklist of 3 to 5 steps tied to the activation event, with progress shown. Prefer contextual hints over long tours.
7. Add lifecycle messages: a welcome email with one action, and a nudge 24 to 48 hours later to users who have not activated, linking straight to the next step.
8. For teams, design the invite moment: show why inviting helps, and make the invitee's first screen useful immediately.
9. Make it accessible and localized: keyboard and screen reader friendly flows, clear error messages, local formats for dates, numbers and names.
10. Test changes one at a time with activation rate and week-4 retention as metrics, not only step completion.

## Checks (done when)
- Activation is defined from retention data and tracked as an event.
- Funnel drop-off per step and median time to activate are reported.
- At least one step was removed or deferred, with before and after numbers.
- Non-activated users receive a targeted nudge.
- Onboarding passes keyboard-only and screen-reader checks.

## Pitfalls
- Picking an activation event because it is easy to measure rather than predictive of retention.
- Product tours that users skip; contextual guidance at the moment of need works better.
- Optimizing one step while total activation stays flat; watch the end metric.
- Asking for payment details or many permissions before showing value, where not required.
- Treating all signups alike; segment by use case or role when goals differ.
