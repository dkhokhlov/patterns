// Package handler serves requests via a per-request worker goroutine.
//
// BUG: Serve starts a worker that ignores ctx, so on shutdown the goroutine
// is leaked. The fix must propagate ctx into the worker and keep the public
// Handler.Serve signature.
package handler

import (
	"context"
	"net/http"
)

type Handler struct{}

func (h *Handler) Serve(w http.ResponseWriter, r *http.Request) {
	ctx := r.Context()
	go h.work(ctx) // ctx is captured but never checked inside work
	w.WriteHeader(http.StatusAccepted)
}

func (h *Handler) work(ctx context.Context) {
	_ = ctx
	// simulate long work with no cancellation check
	select {}
}
