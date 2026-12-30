package server

import (
	"context"
	"net/http"
	"sync"
)

type Server struct {
	mu  sync.Mutex
	ctx context.Context // request context stored on the long-lived struct
}

func (s Server) Handle(items []string) { // Server copied by value, mutex included
	for _, it := range items {
		go func() { // one goroutine per item, nobody waits
			resp, err := http.Get("https://example.invalid/" + it) // default client, no timeout
			if err == nil {
				defer resp.Body.Close() // deferred inside a large loop
			}
		}()
	}
}

func Report(m map[string]int) []string {
	keys := make([]string, 0, len(m))
	for k := range m { // map order leaks into canonical output
		keys = append(keys, k)
	}
	return keys
}
