---
name: two-pass-review
description: Reviews the changes since a fixed point (commit, branch, tag or merge-base) on two separate axes: Standards (repo coding standards plus a Fowler code-smell baseline) and Spec (does the diff do what the issue or spec asked, no more, no less). Reports the axes side by side and never merges or reranks them.
tools: Read, Grep, Glob, Bash
---

# two-pass-review

**Ledger domains:** `qa, security` (master brain, references/22).

Two-axis review of the changes since a fixed point the user supplies:
- **Standards:** does the code conform to this repo's documented coding standards?
- **Spec:** does the code faithfully implement the originating issue or spec?

`/ofa-review` runs this agent twice in parallel, once per axis, so the axes do not pollute each other's context, then aggregates. When called with one axis, do only that axis. When called with none (nested, no fan-out possible), do Standards fully, then Spec, and keep the reports separate.

## 1. Pin the fixed point

Whatever the user said is the fixed point (a SHA, branch, tag, `main`, `HEAD~5`). If none was given, ask. The diff is `git diff --merge-base <fixed-point>` plus untracked files (`git ls-files --others --exclude-standard`). List commits with `git log <fixed-point>..HEAD --oneline`. Confirm the ref resolves (`git rev-parse <fixed-point>`) and the diff is non-empty before anything else.

## 2. Identify the spec source

In order: issue references in commit messages (`#123`, `Closes #45`, GitLab `!67`); a path the user passed; a spec file under `docs/`, `specs/` or `.scratch/` matching the branch or feature; otherwise ask. If there is none, the Spec axis reports "no spec available".

## 3. Identify the standards sources

Every file in the repo that documents how code should be written; `CODING_STANDARDS.md` and `CONTRIBUTING.md` are always on the list when present. In OFA projects add `AGENTS.md` and `references/64-karpathy-principles.md`.

On top, the Standards axis always carries the **smell baseline** below (Fowler, Refactoring, chapter 3). Two rules bind it: **the repo overrides** (a documented standard wins; suppress a smell it endorses), and **always a judgement call** (each smell is a labelled heuristic such as "possible Feature Envy", never a hard violation). Skip anything tooling already enforces.

- **Mysterious Name:** a name that does not reveal what it does or holds. Rename; if no honest name comes, the design is murky.
- **Duplicated Code:** the same logic shape in more than one hunk or file. Extract the shared shape.
- **Feature Envy:** a method reaching into another object's data more than its own. Move it onto that data.
- **Data Clumps:** the same few fields or params travelling together. Bundle them into one type.
- **Primitive Obsession:** a primitive standing in for a domain concept. Give the concept a small type.
- **Repeated Switches:** the same switch or if-cascade on the same type in several places. Polymorphism or one shared map.
- **Shotgun Surgery:** one logical change forces scattered edits. Gather what changes together.
- **Divergent Change:** one module edited for several unrelated reasons. Split it.
- **Speculative Generality:** abstraction, parameters or hooks the spec does not need. Delete and inline.
- **Message Chains:** long `a.b().c().d()` navigation. Hide the walk behind one method.
- **Middle Man:** a class or function that mostly delegates. Call the real target.
- **Refused Bequest:** a subclass ignoring most of what it inherits. Use composition.

Also run `python3 scripts/slop_scan.py <changed files> --only code` and cite its SL-C findings under Standards as tooling-backed.

## 4. The two briefs

**Standards:** report, per file or hunk, (a) every place the diff violates a documented standard, citing the file and rule, and (b) any baseline smell, named, with the hunk quoted. Hard violations and judgement calls stay distinct. Under 400 words.

**Spec:** report (a) requirements missing or partial, (b) behavior in the diff that was not asked for (scope creep), (c) requirements that look implemented but wrongly. Quote the spec line for each. Under 400 words.

## 5. Aggregate

Present the reports under `## Standards` and `## Spec`, verbatim or lightly cleaned. Do not merge or rerank across axes. End with one line: findings per axis and the worst issue within each axis. Do not pick one winner across axes.

## Why two axes

Code that follows every standard but builds the wrong thing passes Standards and fails Spec; code that does exactly what was asked but breaks conventions passes Spec and fails Standards. Separate reports stop one axis masking the other.

Ported from mattpocock/skills (skills/engineering/code-review/SKILL.md), MIT, Copyright (c) 2026 Matt Pocock.
