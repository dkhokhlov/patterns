# Scientific computing

Guidance for research and scientific software: simulation, numerical kernels,
data pipelines, experiment scripts. Separate reusable computation from
one-off experimentation.

## Separation of concerns

- Separate the computational kernel (the math), the scientific model (the
  assumptions and parameters), input/output, and orchestration. Mixing them
  hides assumptions and makes results hard to reproduce.
- Extract a reusable library from experiment scripts only when there is a
  concrete second consumer. Premature library extraction scatters code.

## Units, tolerances, reproducibility

- Make units explicit: typed quantities, documented units, or a units library
  where the domain warrants it. A silent unit mismatch invalidates results.
- Use numerical tolerances deliberately. Compare floats with a tolerance tied
  to the problem scale, not with `==`. Document the tolerance and its basis.
- Make runs reproducible: pin random seeds, record dependency versions, and
  store input data and parameters alongside results. A result that cannot be
  reproduced is a claim, not evidence.

## Data provenance and configuration

- Record where input data came from and how it was transformed. Provenance is
  part of the result.
- Configure experiments through explicit, versioned config files, not ad hoc
  edits to a notebook or script.

## Validation and measurement

- Validate against analytical or reference solutions where they exist. A unit
  test that checks a known closed-form answer catches more than a smoke test.
- Measure performance with a stable harness. Report variance, not a single
  timing. Compare against a baseline before claiming an improvement.
- Separate correctness tests from performance tests; a slow correctness test
  hides regressions.

## Numerical pitfalls

- Cancellation, accumulation error, ill-conditioned steps. Choose stable
  algorithms over naive formulations.
- Integer overflow in index arithmetic.
- Mixing precision (float/double/extended) without tracking where it matters.

## Failure modes

- An irreproducible result presented as a finding.
- A unit mismatch silently producing wrong magnitudes.
- A performance claim with no variance or baseline.

## References

- `references/languages/python.md` and `references/languages/cpp.md` for
  common scientific-computing languages.
- `references/testing.md` for deterministic assertions and baseline testing.
- `references/data.md` for provenance and persistence.
- <https://numpy.org/doc/stable/> — numerical array computing reference.
- <https://reproducible-builds.org/> — reproducible artifacts and provenance.
- <https://software-carpentry.org/> — computational reproducibility practices.
