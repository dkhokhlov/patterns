# rust-cli fixture

A Cargo skeleton for the `rust-cli-design` case: an idiomatic Rust CLI that
diffs two JSON files. Not executed by the offline tests.

`src/main.rs` sketches argument parsing with `Result` return and a typed
error enum; the diff logic and exit codes are left for the agent to design.
