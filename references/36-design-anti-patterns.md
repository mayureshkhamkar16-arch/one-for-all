# 36 - Design Anti-Patterns (the AI-slop killlist)

Read this reference BEFORE writing a single line of HTML, CSS, or design copy. Every pattern below is a tell. Ship any of them and the output reads as AI slop within three seconds, however clean the code is.

This list is not opinion. It is the checklist of tropes models fall into by default because training data is dominated by generic SaaS templates. Your job is to actively avoid them, or to subvert them with a deliberate reason you can state in one line.

## How to use this file

- Design-master, design-critic and anyone writing UI must grep this list against the draft before shipping.
- For every pattern you use, write one sentence defending it. If you cannot defend it in one sentence, replace it.
- The design-critic agent fails the review if three or more unsignalled patterns appear.

## LAYOUT (14)

1. **Centered hero with two CTA buttons side by side.** Primary + secondary ghost. The single most overused layout of 2023-26. Default to left-aligned, single CTA, or no buttons at all.

2. **Three-column feature cards with icon on top, bold heading, two lines of body.** The signature AI-SaaS block. If you need to communicate three features, try a horizontal ledger, an editorial list, a table, a diagram, or one feature per screen instead.

3. **Hero + stats strip + features + FAQ + CTA.** This is the default template. Vary the section order, delete one, or interleave with case studies, demos, or long-form writing.

4. **Full-width gradient background from one brand color to another.** Especially purple to blue. Use a solid wash, a textured ground, a crop, a photograph, or nothing.

5. **Big "Get Started Free" button at the bottom of the page.** Repeat CTA is lazy. End with something that earns the click: a demo, a specific invitation, a quote from a user, or a list of what they get.

6. **Floating pill nav centered at the top with glass blur.** It is everywhere now. Try a flat strip, left-rail, fixed sidebar, or no fixed nav at all.

7. **Rotating logo wall under "Trusted by 10,000+ teams".** Unless the logos are real, named, and the user can click through to case studies, cut it.

8. **Testimonial carousel with 5-star rating and headshots.** Replace with one long quoted paragraph from one named person, or a screenshot of a real thread (Slack, Twitter) with permission.

9. **Pricing page with three tiers (Free, Pro, Enterprise), middle one highlighted.** Standard. Try one plan, usage-based, pay-what-you-want, or a sentence instead of a table.

10. **FAQ accordion at the bottom.** Copy of every B2B SaaS. If the questions are real, answer them in long-form content linked from a dedicated help page.

11. **Hero with product screenshot tilted at 15 degrees in isometric perspective.** Dead. Use flat, straight, or a video loop of the product doing one real thing.

12. **Footer with 4-column link grid: Product, Company, Resources, Legal.** Standard but acceptable if your project has that many pages. Cut columns you do not need; do not pad them.

13. **Section separator = thin horizontal rule in light gray.** Try generous whitespace, color shifts, texture changes, or no separator at all.

14. **Modal popup for newsletter signup after 5 seconds.** Never. If you want signups, earn them with great writing.

## COLOR (8)

15. **Purple-to-blue gradient on headline text.** The most recognized AI-site tell. Use solid color, outlined stroke, or paint one word only.

16. **Dark mode with #000 or #0a0a0a background.** Too stark. Pure black lacks warmth; use #0d1824, #0a1020, #12141c, or a deep brown-black #161310 for depth.

17. **Neon cyan accent (#00d4ff) as the only color on dark.** Signals crypto or AI SaaS. Replace with a muted salmon, warm coral, mint, sage, deep amber, mustard, or clay.

18. **Light mode with "slate" gray text on white.** Every Tailwind default. Try warm charcoal, deep navy, muted brown, or a muted color drawn from the brand palette.

19. **Glowing drop shadow in brand color under every card.** Reads as "designed in 20 minutes by a model". Use flat borders, subtle 1px lines, or no elevation at all.

20. **Gradient mesh background with 3+ colors.** Linear got away with it in 2021. Everyone else looks like a knockoff. Use a single tone shift, grain overlay, or solid.

21. **50 shades of gray as the entire palette.** No color courage. Pick one bold accent and commit, even if the rest is monochrome.

22. **Rainbow emoji or chip row to show "diverse features".** Cut. Use structured content instead.

## TYPOGRAPHY (7)

23. **Inter + Tailwind defaults on everything.** The combined signature of 10 million AI-generated sites. Even keeping Inter, add a distinct display font (Fraunces, Instrument Serif, Bricolage, Space Grotesk, PP Editorial, Boldonse, GT Alpina, Aeonik, or one of the 30+ free display fonts on Fontshare).

24. **Headline font-weight 700 everywhere.** Mix weights. Display headlines look better at 500 or 600 with tight tracking; reserve 700-900 for one hero moment.

25. **Section headings prefixed with a number in a tinted circle (01, 02, 03).** Cliche. If you must number, try raw mono prefix "// 01" or no number at all.

26. **Body copy at 18px line-height 1.75 with max-width 65ch.** Fine but generic. Vary line-height per typeface; use 1.4-1.5 for serif, 1.55-1.65 for sans; vary measure (45-75ch) by role.

27. **Letter-spacing -0.05em on display headlines.** Default tight-tracking move. Try opposite: positive tracking on display, mono accent words, or custom type.

28. **Uppercase all-caps for section labels in small mono font.** OK in moderation; overused. Try lowercase mono, italic serif, numbered prefixes, or indented small-caps.

29. **Headline + supporting line + CTA, all centered.** The AI-landing poem. Left-align, asymmetric, or break the block with a pull-quote.

## COPY (6)

30. **Triplet tagline: "Powerful. Simple. Fast."** "Beautiful. Intuitive. Delightful." Cut. Write one sentence that says what the thing does.

31. **"Built for the modern X" or "AI-powered X for Y".** Both dead on arrival. Start with the user's problem or your bold claim.

32. **"Join 10,000+ developers shipping faster".** Replace with a specific user and specific outcome, named.

33. **"The future of X is here".** Never. The product either exists or it does not.

34. **"Lightning fast", "blazingly fast", "buttery smooth".** Dev-blog filler. Say the number: "60fps on a 2019 iPhone", "200ms cold start", "4MB bundle".

35. **"Reimagine", "rethink", "reinvent".** You are not reimagining anything. Say what it does.

## COMPONENTS (7)

36. **Lucide icon set + Shadcn stack = instant recognizable look.** Fine as a start but swap at least the icons for custom ones (hand-drawn SVG, Pixelarticons, Material Symbols rounded, or no icons at all).

37. **Bento-grid dashboard with 6-8 cards of varied size.** Peaked in 2023. Still OK if cards hold real varied content, not six copies of the same card type.

38. **Pricing cards with checkmark lists of features.** Checkmark cliche. Try a short paragraph per plan, a "what you give up on the cheaper plan" column, or a usage calculator.

39. **"How it works" numbered steps with a line connecting them.** The explainer-video layout. Use a demo video, a real screenshot sequence, or a before/after.

40. **Hover: card lifts 4px with a drop shadow.** Default micro-interaction. Try color shift, border pulse, or nothing at all.

41. **Scroll-reveal fade-up on every element.** Fatiguing. Reveal only hero and one more block; the rest shows up on mount.

42. **Floating chat bubble bottom-right with "Hi, how can I help?"** Only if there is a real human replying within an hour.

## PROCESS TELLS (5)

43. **Generated placeholder text in Latin (lorem ipsum).** Shipped lorem = shipped slop.

44. **Stock photos of diverse smiling people in open offices.** Universal tell. Use product screenshots, your real team, abstract art, or no imagery at all.

45. **Unsplash hero image of a mountain / city at dusk / foggy forest.** Visible in the top 1000 landing pages. Cut.

46. **Gradient blob SVG decorations (large pastel circles blurred).** Figma-template signature. Use real art, flat shapes, or whitespace.

47. **Shadcn-default card with a border, soft shadow, 24px padding, rounded-xl.** Fine component, but if every section uses it the page reads as one component repeated.

## COMMON FAILURE MODES

- **Centering everything.** Left-align is the courageous default. Center only for hero coda or print-ad moments.
- **Over-padding everything to 128px vertical rhythm.** Vary per section; some are 48px, some are 200px, chosen on purpose.
- **Treating every page the same.** Landing, pricing, docs, blog, about should feel distinct within one system, not identical.
- **Over-animation.** One memorable motion moment beats twenty generic transitions.
- **Under-animation.** A landing with zero motion in 2026 reads as unfinished.

## If you break a rule, say why

For every pattern on this list that appears in your output, you MUST write a one-line defense before the design-critic will pass it. Defenses look like this:

- "Centered hero: the page is one poster, not scrollable, so center is the only choice."
- "Three-column cards: the three things being compared are genuinely parallel (price plans) and parallelism is the point."
- "Inter + Tailwind: client uses Shadcn system-wide, consistency over novelty."

A defense that reads as "I like this layout" is not a defense. Replace the pattern.
