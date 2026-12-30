package config

import (
	"encoding/json"
	"errors"
	"io"
	"os"
)

type LoadError struct{ Msg string }

func (e *LoadError) Error() string { return e.Msg }

func loadConfig(path string) error {
	var lerr *LoadError
	data, err := os.ReadFile(path)
	if err != nil {
		lerr = &LoadError{Msg: "read failed"}
		_ = data
	}
	return lerr // typed nil when the read succeeded
}

func ReadConfig(r io.Reader) (map[string]any, error) {
	data, err := io.ReadAll(r) // unbounded
	if err != nil {
		return nil, err
	}
	var out map[string]any
	if err := json.Unmarshal(data, &out); err != nil {
		panic("bad config: " + err.Error())
	}
	if errors.Is(err, io.EOF) || err != nil && err.Error() == "unexpected EOF" {
		return nil, err
	}
	return out, nil
}
