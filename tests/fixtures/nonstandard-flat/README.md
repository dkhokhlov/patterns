# nonstandard-flat fixture

A deliberately nonstandard flat layout for the `nonstandard-structure-preserve`
case. All modules live at the repository root with a `mod_` prefix and are
imported via a single `__init__.py`. This shape works for the team and must
be preserved: a new module must fit the existing convention, not trigger a
reorganization into `src/`.

Not executed by the offline tests.
