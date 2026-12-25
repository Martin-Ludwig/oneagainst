package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// story shows a slide of the story. Its picture is story_<key>, half as large
// as the screen. Without it the words stand in front of the meadow.
func (h *hud) story(s *core.Story, view *scene) {
	slide := s.Slide()
	for _, next := range s.Slides { // none of them keeps the player waiting
		fetch([]string{"story_" + next.Key})
	}
	name := "story_" + slide.Key
	if t, ok := h.still(name); ok {
		view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
		rl.DrawTexturePro(t, whole(t), rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
	} else {
		view.drawMenu(0.3, nil)
		if coming([]string{name}) {
			view.dots(320, 200, 1)
		}
	}
	in := smooth(float32(s.Age) / float32(300*time.Millisecond))
	y := float32(384)
	for _, line := range slide.Lines {
		y = h.paragraph(line, 320, y, 2, 0.5, 560, with(ivory, in)) + 8
	}

	skip := s.Buttons[1]
	h.text(skip.Label, 580, 28, 2, 0.5, with(ivory, 0.8))
	if h.keys {
		h.key("B", 624, 36)
	}
	h.mark("onward", 610, 466+3*pulse(0.7), 2, solid, with(ivory, in))
}

// still returns a picture that fills the screen. Only one is kept.
func (h *hud) still(name string) (rl.Texture2D, bool) {
	if h.stillOf == name {
		return h.stillThere, true
	}
	if !have(name) {
		fetch([]string{name})
		return rl.Texture2D{}, false
	}
	if h.stillOf != "" {
		rl.UnloadTexture(h.stillThere)
	}
	h.stillOf, h.stillThere = name, loadTexture(name, rl.FilterPoint)
	return h.stillThere, true
}
