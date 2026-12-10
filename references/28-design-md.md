# 28 - DESIGN.md convention

Pattern comes from `VoltAgent/awesome-design-md` and `rohitg00/awesome-claude-design`: anchor every UI task to a project-local DESIGN.md so agents match the brand instead of defaulting to generic AI aesthetics.

## The file

`DESIGN.md` lives at the project root (or `docs/DESIGN.md` for monorepos). It is read before any UI work: by `design-master`, by the orchestrator on BUILD, and by G9 in the release gates.

## Mandatory fields

```md
# <Project> design system

## Identity
- Positioning: <one sentence>
- Audience: <one sentence>
- Voice: <three adjectives>
- Point of view: <one sentence that would not fit a competitor>

## Palette
- Primary: #...
- Accent: #...
- Neutral scale: #..., #..., #..., #..., #..., #..., #..., #...
- Surfaces: #... (light), #... (dark)
- Semantic: success #..., warn #..., error #..., info #...

## Type
- Display: <face name>, weights <list>, letter-spacing <range>
- Body: <face name>, 16-18 px, line-height 1.5-1.65
- UI numerals: tabular
- Scale: <list of px sizes, 6-10 steps>

## Spacing scale
4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128

## Radii
<pick one: 8, 12, 16 or 20 px>; used everywhere.

## Motion
- Primary easing: <spring stiffness damping, or cubic-bezier>
- Durations: tap <ms>, hover <ms>, modal <ms>, page <ms>
- Reduced motion: honour `prefers-reduced-motion`.

## Signature moment
<one deliberate element the brand owns: a custom cursor, a grain overlay, a drop cap, a specific illustration pattern>

## Anti-patterns
- <list the generic defaults this brand must not drift into>

## References
- <two to five Dribbble / Awwwards / Mobbin / Land-book links that match>
- <list the specific details from each that apply>
```

## Rules for the orchestrator

- If `DESIGN.md` is missing before UI work, the orchestrator writes a draft from the user's answers to AG1 and asks for sign-off before BUILD.
- Every design choice in BUILD cites the DESIGN.md field it draws from.
- `/ofa-unslop` reads DESIGN.md as the direction unless the user names a different reference.
- G9 (anti-slop) fails if the shipped UI has values outside the palette, scale, or radii declared here.

## Model routing

- Draft DESIGN.md from AG1: XL.
- Palette or scale swap: M.
- Signature-moment ideation: XL.
- Reference research: L (plus `/ofa-live design <industry>` for current Dribbble and Awwwards picks).

## Examples

VoltAgent/awesome-design-md (MIT) collects DESIGN.md files modeled on real product design systems. Read two or three for structure; never copy a brand's tokens into another product.

## Receipt

`python3 scripts/receipt.py --stage design-md --command "draft or update" --note "<field changed>"`.
