package main

import (
	"fmt"
	"syscall/js"

	"oneagainst/core"
)

const saveKey = "oneagainst.save"

// browserStore keeps the saved game in the browser's localStorage.
type browserStore struct{}

func newStore() core.Store { return browserStore{} }

func (browserStore) Load() (data []byte, err error) {
	defer recoverJS(&err)
	v := js.Global().Get("localStorage").Call("getItem", saveKey)
	if v.IsNull() {
		return nil, nil
	}
	return []byte(v.String()), nil
}

func (browserStore) Save(data []byte) error { return store(saveKey, data) }

func (browserStore) Aside(data []byte) error { return store(saveKey+".unreadable", data) }

func store(key string, data []byte) (err error) {
	defer recoverJS(&err)
	js.Global().Get("localStorage").Call("setItem", key, string(data))
	return nil
}

// recoverJS turns a JavaScript exception, e.g. blocked storage, into an error.
func recoverJS(err *error) {
	if r := recover(); r != nil {
		*err = fmt.Errorf("localStorage: %v", r)
	}
}
