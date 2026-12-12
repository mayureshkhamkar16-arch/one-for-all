# Scala: patterns
Load with rules/scala.md when the task touches patterns.

## Do
- Model data with case classes and `enum`; match exhaustively.
- Wrap validated primitives in opaque types with a smart constructor returning `Either`.
- Represent expected failures as an error ADT in `Either` or the effect's error channel.
- Define type classes as traits with `given` instances; derive with `derives`.
- Add behaviour to existing types with extension methods.
- Compose effects with `for` comprehensions.
- Manage lifecycles with cats-effect `Resource` or ZIO `Scope`; use `scala.util.Using` in plain code.
- Inject dependencies through constructors or ZIO layers; keep wiring in one place.
- Choose collections by access pattern: `Vector` for indexed, `List` for prepend and recursion, `Map` and `Set` for lookup.
- Mark recursive helpers `@tailrec`.
- Restrict visibility with `private[pkg]`.
- Wrap Java nulls at the boundary with `Option(x)`.

## Avoid
- Implicit conversions. Use explicit methods or extensions.
- `var` and mutable collections in domain logic.
- `throw` inside pure functions.
- `Any` or `AnyRef` in public signatures.
- Type-level tricks that the team cannot read.

## Check
- `sbt scalafmtCheckAll "scalafixAll --check"`
- `sbt compile` with `-Wunused:all -Werror` in `scalacOptions`.
- `sbt test`
