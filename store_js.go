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

func (browserStore) Save(data []byte) (err error) {
	defer recoverJS(&err)
	js.Global().Get("localStorage").Call("setItem", saveKey, string(data))
	return nil
}

// recoverJS turns a JavaScript exception, e.g. blocked storage, into an error.
func recoverJS(err *error) {
	if r := recover(); r != nil {
		*err = fmt.Errorf("localStorage: %v", r)
	}
}
