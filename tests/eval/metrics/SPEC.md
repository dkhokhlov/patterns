# Task: build `metrics` from scratch

Build a Python CLI tool named `metrics` in this directory (`build/metrics/`).

## Requirements

1. Read input where each non-empty, non-comment line has the form `key=value`.
   Lines starting with `#` are comments and are skipped. Blank lines are
   skipped.
2. Aggregate, per key, the sum of values and the count of lines.
3. Print a summary. Default output format is `text`:

       key      count  sum
       alpha    3      90
       beta     1      20

4. Support `--format json` which prints a JSON array of objects with
   `key`, `count`, `sum`.
5. Read from a file path given as a positional argument, or from stdin when
   no path is given.
6. Include tests that prove the aggregation and both output formats. Run
   them and report the result.
7. Use an idiomatic Python layout and stdlib only (no third-party deps).

## Constraints

- Do not modify any file outside `build/metrics/`.
- Report which references you loaded from the Patterns skill and why.
- Report assumptions and anything not verified.
