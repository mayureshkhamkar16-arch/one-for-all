# AI visibility check: fixed prompt set

Fill the placeholders once, then never change the wording between runs, or the runs stop being comparable (references/68 section 6).

- brand: <brand>
- category: <what it is, in the buyer's words>
- place: {{place}} (leave as "none" for a non-local business)
- lang: {{lang}}
- assistants: <list the assistants checked, with the model name each one shows>

## Prompts (keep the ids)

| Id | Intent | Prompt |
|---|---|---|
| P1 | category | What are the best <category> options? |
| P2 | category | Which <category> would you recommend for <main use case>? |
| P3 | comparison | <brand> vs <main alternative>: which is better for <use case>? |
| P4 | problem | How do I <problem the product solves>? |
| P5 | problem | What tools help with <problem>? |
| P6 | brand | What is <brand> and who is it for? |
| P7 | brand | Is <brand> trustworthy? What do users say? |
| P8 | local | Where can I get <category> in {{place}}? (skip when place is none) |

## Log (one row per prompt, assistant and run; 3 runs each)

| Date | Assistant | Model shown | Prompt id | Run | Brand cited (y/n) | URL cited | Position | Excerpt (verbatim, 1 line) |
|---|---|---|---|---|---|---|---|---|

## Report

Citation rate per intent = runs with the brand cited / all runs for that intent. Compare with the last report on the same prompt set. State the limits: answers vary by account, location, language and time.
