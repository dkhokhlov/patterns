# Scala

Guidance for Scala, separate from Java. Respect the project's toolchain and
do not force a functional effect ecosystem where it is not in use.

## Detection and versions

- Files: `.scala`, `.sc` (Scala CLI scripts). Markers: `build.sbt`,
  `build.sc` (Mill), `project/` (sbt), `pom.xml` or `build.gradle` for
  mixed JVM projects.
- Track Scala 2 vs Scala 3. They differ in syntax (significant indentation,
  `given`/`using`, top-level definitions in Scala 3). Do not use Scala 3
  syntax in a Scala 2 codebase or vice versa.
- Track the JVM and library versions the project targets.

## Layout and boundaries

- Conventional layout: `src/main/scala/...`, `src/test/scala/...`,
  `src/main/resources`. sbt and Mill follow this.
- One package per responsibility. Keep the public API small; use `private`
  and `private[package]` for internal visibility.
- Separate pure logic from effectful code. Keep framework bindings (Akka,
  Play, http4s, ZIO, Cats Effect) at the edges where the project already
  uses them.

## Data and modeling

- Use `case class` for immutable data; it gives `equals`, `hashCode`, `copy`,
  and pattern matching.
- Use `sealed trait` or `enum` (Scala 3) for closed hierarchies and ADTs.
  Pattern match exhaustively; the compiler warns on missed cases.
- Prefer immutable data and total functions. Mutation is acceptable where
  performance requires it and the scope is contained.
- Use `Option` instead of null; `Either`/`Validated` for error accumulation.
  Do not throw exceptions for expected failure.

## Idioms and composition

- Prefer function composition, `map`/`flatMap`, and for-comprehensions over
  nested callbacks. This is the idiomatic control flow.
- Use type classes (given instances in Scala 3, implicits in Scala 2) for
  capability abstraction. Keep them coherent and minimal.
- Do not force a functional effect type (IO, ZIO) where the project uses
  direct style or Future. Match the existing approach.

## Effects and errors

- If the project uses an effect type, respect its cancellation and resource
  safety primitives. If it uses `Future`, remember `Future` is eager and runs
  on the execution context immediately.
- Translate errors at boundaries; do not leak internal ADTs across a public API.

## Build and tests

- Use sbt or Mill as configured. Run `sbt test` or `mill _.test` or the
  project's command. Use the project's test framework (ScalaTest, munit, weaver).
- Use the configured formatter (scalafmt) if present.

## Pitfalls

- Implicit/given divergence or ambiguity from too many extension scopes.
- `null` in code that assumes `Option`; never store null where Option is the
  contract.
- Eager `Future` starting work before composition; surprising ordering.
- Mutating a `var` shared across threads without synchronization.

## References

- Scala file style guide: https://docs.scala-lang.org/style/files.html
- sbt directories: https://www.scala-sbt.org/1.x/docs/Directories.html
- Scala 3 docs: https://docs.scala-lang.org/scala3/
