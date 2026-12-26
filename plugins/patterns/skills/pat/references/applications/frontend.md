# Frontend

Guidance for browser-based UIs. Respect the existing UI framework; do not
introduce a different one.

## Components and state ownership

- Components own their local UI state; shared application state lives in a
  single store or a small number of stores with clear ownership. Do not
  duplicate the same state in two places.
- Keep components composable: props in, events out. Avoid deep prop drilling
  where the framework offers context or a store.
- Separate presentational components from container logic where it clarifies
  testing. Do not split mechanically where a single component is simpler.

## Data fetching and API contracts

- Fetch data at the layer the framework expects (route loader, query hook,
  server component). Keep fetch logic out of leaf components.
- Treat the API as a typed contract. Validate response shapes at the boundary;
  do not let untyped network data flow through the component tree.
- Handle loading, error, and empty states explicitly. A missing state branch
  is a bug.

## Accessibility and routing

- Build accessible components: semantic HTML, keyboard support, focus
  management, ARIA where semantic HTML is insufficient. Test with a keyboard
  and a screen reader where possible.
- Use the project's router. Keep routes and their data dependencies
  co-located where the framework supports it.

## Build and runtime conventions

- Respect the project's build (Vite, webpack, Turbopack) and module mode.
  Do not switch bundlers without reason.
- Keep bundle size in view: code-split routes, avoid importing entire
  libraries for one function.
- Use the framework's conventions for i18n, theming, and environment config.

## Testing

- Unit-test pure logic and reducers. Component-test interactions with the
  project's tool (Testing Library, Playwright, Cypress). E2E-test the critical
  user paths.
- Test accessible interactions, not just rendering.

## Failure modes

- Duplicated source of truth for the same state.
- Untyped API responses causing runtime errors deep in the tree.
- Inaccessible components that only work with a mouse.

## References

- `references/languages/typescript.md` for TS/Node conventions.
- `references/api.md` for API contracts.
- `references/design.md` for state ownership and single source of truth.
- <https://developer.mozilla.org/> — web platform APIs and DOM reference.
- <https://www.w3.org/WAI/standards-guidelines/wcag/> — accessibility (WCAG).
