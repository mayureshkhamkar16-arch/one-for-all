# Rules: Dart / Flutter

Load when the task touches Dart / Flutter. Apply on top of the field skill, never instead of it.

- Sound null safety; avoid `!`; use `?.`, `??`, and `late` only with a guaranteed init.
- `const` constructors for rebuildable widgets; keep `build` pure and cheap; split large widgets.
- Dispose controllers/streams/animation controllers; cancel subscriptions. Avoid work in `build`.
- State management chosen deliberately (Riverpod/Bloc); no business logic in widgets.
- Respect platform (Material/Cupertino), text scaling and reduced motion.
