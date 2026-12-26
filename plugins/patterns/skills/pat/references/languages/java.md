# Java

Guidance for Java. Separate from Scala. Respect the project's framework and
build tool.

## Detection and versions

- Files: `.java`, `module-info.java`. Markers: `pom.xml` (Maven),
  `build.gradle`/`build.gradle.kts` (Gradle), `settings.gradle`.
- Track the JDK version (`sourceCompatibility`, `<release>` in pom, or the
  toolchain). Do not use records, sealed types, or pattern matching for
  switch beyond the supported JDK.
- Detect the framework (Spring, Jakarta EE, Quarkus, Micronaut) and respect
  its conventions. Do not introduce a different framework.

## Package and module boundaries

- One package per feature or layer; keep package scope as the primary
  visibility mechanism. Package-private is the default for implementation
  classes.
- Use the Java Platform Module System (`module-info.java`) only where the
  project already does; do not modularize a non-modular codebase.
- Keep the public API small. Prefer interfaces or abstract types for extension
  points and concrete classes for internal implementation.
- Maven standard layout: `src/main/java`, `src/main/resources`, `src/test/java`,
  `src/test/resources`. Gradle follows the same convention by default.

## Types, records, composition

- Use `record` for immutable data carriers (JDK 16+). Use `sealed` types with
  `permits` to model closed hierarchies where variants are known.
- Prefer composition over inheritance. Use interfaces for capability types and
  composition for code reuse. Deep inheritance hierarchies couple base and
  subclass across changes.
- Use `Optional<T>` as a return type for absent values; do not use it for fields
  or parameters. Do not over-wrap; a nullable return is acceptable where the
  project style allows.
- Prefer streams and collection factories (`List.of`, `Map.of`) over manual
  construction where readable.

## Exceptions and resources

- Use checked exceptions for recoverable conditions the caller must handle;
  unchecked for programming errors. Follow the project's convention.
- Use try-with-resources for `AutoCloseable` resources; it replaces manual
  finally cleanup.
- Do not swallow exceptions with empty catch; either handle, wrap, or rethrow.

## Concurrency

- Use `java.util.concurrent` primitives (`ExecutorService`, `CompletableFuture`,
  `ConcurrentHashMap`) over manual threads and `synchronized` where the
  concurrency primitive fits.
- Know when threads stop; shut down executors. Avoid `Thread.stop`/`suspend`
  (deprecated and unsafe).
- Virtual threads (JDK 21+) for high-throughput I/O concurrency where the
  project supports them.

## Build and tests

- Use the project's build (Maven, Gradle) and test framework (JUnit, TestNG).
  Do not introduce a new one. Run `mvn test`/`gradle test` or the configured
  command.
- Use the configured formatter/checker (spotless, checkstyle) if present.

## Pitfalls

- `==` compares references; use `.equals` for value equality.
- Mutable shared state across threads without synchronization.
- Overloading `equals`/`hashCode` inconsistently breaks collections.
- Ignoring `IOException` or catching `Throwable`.

## References

- Maven standard directory layout: https://maven.apache.org/guides/introduction/introduction-to-the-standard-directory-layout.html
- Java docs: https://docs.oracle.com/en/java/javase/
- Effective Java (Bloch): cited for conventions; not copied.
