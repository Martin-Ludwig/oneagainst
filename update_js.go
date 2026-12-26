package main

import "syscall/js"

// newer and renew are in web/index.html.
func newer() bool { return js.Global().Get("newer").Truthy() }

func renew() { js.Global().Call("renew") }
