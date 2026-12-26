# TypeScript and JavaScript (Node.js)

Guidance for TypeScript and JavaScript on Node.js. Frontend-specific choices
belong in `references/applications/frontend.md`, not here.

## Detection and versions

- Files: `.ts`, `.tsx`, `.js`, `.cjs`, `.mjs`, `.jsx`. Markers: `package.json`,
  `tsconfig.json`, `jsconfig.json`, `pnpm-workspace.yaml`, workspace packages.
- Track the Node.js and TypeScript versions (`engines`, TypeScript `target`).
  Do not use syntax or APIs beyond the supported runtime.
- Detect module mode: ESM (`"type": "module"`), CommonJS, or dual. Respect it
  in new code; do not mix modes in one package without reason.

## Project configuration

- Use `package.json` exports to define the public entry points and subpath
  imports. Keep the public surface small and documented.
- Use `tsconfig.json` with project references for multi-package TypeScript.
  Enable `strict` where the project does; do not weaken it silently.
- Use workspaces (npm, pnpm, yarn) for monorepos; respect the existing one.

## Types and interfaces

- Use `interface` for extensible object shapes and `type` for unions and
  mapped types. Do not add an interface where a concrete type or function
  signature is clearer.
- Prefer discriminated unions for variant data over optional-field soup.
- Avoid `any`; use `unknown` with narrowing when the type is genuinely dynamic.
- Enable `strict` checks the project already uses. Do not introduce stricter
  settings across unchanged code.

## Errors and async

- Async functions return promises; errors propagate via `reject` or `throw`
  inside `async`. Always handle promise rejections; an unhandled rejection
  crashes the process in modern Node.js.
- Use `try/await/catch` at the boundary that can handle the error. Do not
  swallow errors with empty `catch`.
- Avoid mixing callbacks and promises in new code; prefer `async/await`.
- Be aware of the event loop: blocking the main thread blocks everything.
  Move CPU-bound work to a worker thread.

## Feature and layer boundaries

- Keep framework-specific code (HTTP handlers, ORM models) at the edges; keep
  domain logic framework-free and testable.
- One module per responsibility. Prefer small, composable functions over deep
  class hierarchies. Use classes only when state or polymorphism is real.
- Separate I/O from logic so logic is unit-testable without mocks of the world.

## Runtime and package compatibility

- Pin or range dependencies per the project policy. Justify new dependencies;
  prefer the stdlib (`node:*`, `path`, `stream`, `crypto`) where adequate.
- Respect ESM/CJS interop rules: `import` of CommonJS default, named export
  caveats. Test the package in both modes if it ships both.

## Testing, tools

- Use the project's test runner (Mocha, Jest, node:test, vitest). Do not
  mandate a different one. Tests should be deterministic; use fake timers and
  stubs for time and external I/O.
- Use the configured linter/formatter (ESLint, Prettier, Biome) if present.

## Pitfalls

- `==` vs `===`; always use `===` and `!==`.
- Floating across modules with barrel files that pull in the whole package.
- Top-level `await` only in ESM.
- `this` binding in callbacks; prefer arrow functions or explicit binds.

## References

- TypeScript project references: https://www.typescriptlang.org/docs/handbook/project-references.html
- Node.js docs: https://nodejs.org/api/
- Node.js best practices (community): https://github.com/goldbergyoni/nodebestpractices
