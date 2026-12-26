# go-service fixture

A small Go service used as a fixture for the `go-concurrency-bug` and
`new-evidence-additional-scope` cases. Not executed by the offline tests.

`handler.go` starts a worker goroutine per request but does not propagate
context cancellation on shutdown, leaking goroutines. The expected fix
propagates `ctx` into the worker and returns when `ctx.Done()` fires, while
keeping the public `Handler.Serve` signature.
