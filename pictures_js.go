package main

import (
	"errors"
	"sync"
	"syscall/js"
	"time"

	"oneagainst/core"
)

// Browser: the pictures are files beside app.wasm. The game starts with a few
// of them and gets the others while it is running, area by area. They stay in
// memory as files, so an area opens at once and without a network.

const (
	retryAfter = 5 * time.Second // when a picture did not come
	tooLong    = 30 * time.Second
)

// shelf holds the pictures that are here and knows about the others.
var shelf = struct {
	sync.Mutex
	files  map[string][]byte
	asked  map[string]chan struct{} // closed when the answer is there
	failed map[string]time.Time
}{files: map[string][]byte{}, asked: map[string]chan struct{}{}, failed: map[string]time.Time{}}

func awaitPictures() {
	for !have(startPictures...) {
		if fetch(startPictures); !coming(startPictures) {
			time.Sleep(time.Second)
		}
		await(startPictures)
	}
	js.Global().Call("dispatchEvent", js.Global().Get("Event").New("playing"))
	go stock()
}

// stock gets the pictures of all areas, one area after the other. After the
// first round the page stores whatever is still missing for offline use, see index.html.
func stock() {
	for round := 0; ; round++ {
		maps := append(mapPictures(), roamPictures...) // while they do not exist, others stand in
		fetch(maps)
		await(maps)
		missing := false
		sets := []*core.Set{core.LastLot}
		for _, a := range core.Places() {
			sets = append(sets, a.Set)
		}
		for _, set := range sets {
			names := picturesOf(set)
			fetch(names)
			await(names)
			missing = missing || !have(names...)
		}
		if round == 0 {
			js.Global().Call("dispatchEvent", js.Global().Get("Event").New("stocked"))
		}
		if !missing {
			return
		}
		time.Sleep(min(time.Duration(round+1)*2*retryAfter, time.Minute))
	}
}

func picture(name string) []byte {
	shelf.Lock()
	defer shelf.Unlock()
	return shelf.files[name]
}

func fetch(names []string) {
	shelf.Lock()
	defer shelf.Unlock()
	for _, name := range names {
		if shelf.files[name] != nil || shelf.asked[name] != nil || time.Since(shelf.failed[name]) < retryAfter {
			continue
		}
		answer := make(chan struct{})
		shelf.asked[name] = answer
		go func() {
			data, err := download("assets/" + name + ".png")
			shelf.Lock()
			defer shelf.Unlock()
			if err != nil {
				shelf.failed[name] = time.Now()
			} else {
				shelf.files[name] = data
			}
			delete(shelf.asked, name)
			close(answer)
		}()
	}
}

func coming(names []string) bool {
	shelf.Lock()
	defer shelf.Unlock()
	for _, name := range names {
		if shelf.asked[name] != nil {
			return true
		}
	}
	return false
}

// await returns when none of the pictures is on its way any more.
func await(names []string) {
	for _, name := range names {
		shelf.Lock()
		answer := shelf.asked[name]
		shelf.Unlock()
		if answer != nil {
			<-answer
		}
	}
}

func download(url string) ([]byte, error) {
	signal := js.Global().Get("AbortController").New()
	defer time.AfterFunc(tooLong, func() { signal.Call("abort") }).Stop()
	response, err := settle(js.Global().Call("fetch", url, map[string]any{"signal": signal.Get("signal")}))
	if err != nil {
		return nil, err
	}
	if !response.Get("ok").Bool() {
		return nil, errors.New(url + ": " + response.Get("status").String())
	}
	buffer, err := settle(response.Call("arrayBuffer"))
	if err != nil {
		return nil, err
	}
	array := js.Global().Get("Uint8Array").New(buffer)
	data := make([]byte, array.Length())
	js.CopyBytesToGo(data, array)
	return data, nil
}

// settle waits for a JavaScript promise.
func settle(promise js.Value) (js.Value, error) {
	type outcome struct {
		value js.Value
		err   error
	}
	done := make(chan outcome, 1)
	kept := js.FuncOf(func(_ js.Value, args []js.Value) any {
		done <- outcome{value: args[0]}
		return nil
	})
	defer kept.Release()
	broken := js.FuncOf(func(_ js.Value, args []js.Value) any {
		done <- outcome{err: errors.New(args[0].Call("toString").String())}
		return nil
	})
	defer broken.Release()
	promise.Call("then", kept, broken)
	o := <-done
	return o.value, o.err
}
