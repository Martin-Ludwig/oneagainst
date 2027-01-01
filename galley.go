package main

import (
	"slices"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// souvenirsAt says where the souvenirs hang on the wall of the galley: the middle of
// their upper edge. Whoever sits in front of one hides it, see art/taken.py.
var souvenirsAt = map[string]rl.Vector2{
	"lists":    {X: 48, Y: 38},
	"lifebelt": {X: 116, Y: 60},
	"number":   {X: 440, Y: 132},
	"recipe":   {X: 436, Y: 180},
	"medal":    {X: 492, Y: 176},
}

// souvenirCell is the width of one of them in their picture.
const souvenirCell = 24

// souvenirFine is how many pixels of their picture stand for one of them.
const souvenirFine = 4

// galleyLight are the slides that show the galley, and the light in it.
var galleyLight = map[string]rl.Color{
	"homely": rl.White, "together": rl.White, "curtains": rl.White, "court": rl.White, "supper": rl.White,
	"pancakes": rl.White, "breakfast": rl.White, "promise": rl.White, "basket": rl.White, "basket_two": rl.White,
	"blanket": {R: 209, G: 204, B: 240, A: 255}, "doze": {R: 209, G: 204, B: 240, A: 255},
	"served": rl.White, "hatchlight": rl.White,
	"stove_smith": rl.White, "stove_trader": rl.White, "stove_anvil": rl.White, "stove_dog": rl.White,
	"beam": {R: 184, G: 184, B: 235, A: 255}, "quarrel": {R: 163, G: 176, B: 245, A: 255},
}

// souvenirs puts up what the two have brought home so far, if the slide shows the galley.
func (h *hud) souvenirs(slide string, p *core.Profile) {
	light, ok := galleyLight[slide]
	if !ok || !have("galley") {
		return
	}
	if h.galley.ID == 0 {
		h.galley = loadTexture("galley", rl.FilterPoint)
	}
	const cell, zoom = souvenirCell, souvenirFine
	for i, s := range core.Souvenirs {
		if at := souvenirsAt[s.Key]; s.AtHome(p) && !slices.Contains(taken[slide], s.Key) {
			src := rl.Rectangle{X: float32(i) * cell * zoom, Width: cell * zoom, Height: cell * zoom}
			dst := rl.Rectangle{X: at.X - cell*zoom/2, Y: at.Y, Width: cell * zoom, Height: cell * zoom}
			rl.DrawTexturePro(h.galley, src, dst, rl.Vector2{}, 0, light)
		}
	}
}
