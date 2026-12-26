package main

import (
	"strings"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// story shows a slide of the story. Its picture is half as large as the
// screen. Without it the words stand in front of the meadow.
func (h *hud) story(s *core.Story, p *core.Profile, view *scene) {
	slide := s.Slide()
	name := pictureOf(slide)
	for _, next := range s.Slides { // none of them keeps the player waiting
		fetch([]string{pictureOf(next), "galley"})
	}
	if t, ok := h.still(name); ok {
		view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
		wide := float32(t.Width)
		rl.DrawTexturePro(t, rl.Rectangle{Width: wide, Height: wide * 3 / 4}, rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
		h.souvenirs(slide.Key, p)
		if slide.Key == "town_millstead" { // its sails lie below the picture and turn without any wind
			i := int(view.now.Seconds()*6) % 6
			stampMap(t, rl.Rectangle{X: float32(i%3) * 100, Y: 240 + float32(i/3)*100, Width: 100, Height: 100}, 456, 126, false, rl.White)
		}
	} else {
		view.drawMenu(0.3, nil)
		if coming([]string{name}) {
			view.dots(320, 200, 1)
		}
	}
	in := smooth(float32(s.Age) / float32(300*time.Millisecond))
	y := float32(384)
	waits := slide.Button != "" || len(slide.Choices) > 0
	if waits { // it takes the place of the words
		y = 346
	}
	lines := slide.Lines
	if len(slide.Looks) > 0 { // said above, there are buttons below
		lines = nil
	}
	if len(lines) > 0 { // many pictures are bright where the words stand
		top := int32(y) - 44
		rl.DrawRectangleGradientV(0, top, screenWidth, 64, with(ink, 0), with(ink, 0.72*in))
		rl.DrawRectangle(0, top+64, screenWidth, screenHeight-top-64, with(ink, 0.72*in))
	}
	for _, line := range lines {
		y = h.paragraph(line, 320, y, 2, 0.5, 600, with(ivory, in)) + 8
	}

	if len(slide.Looks) > 0 {
		h.looks(s, in)
		return
	}
	if waits {
		for i, b := range s.Buttons {
			if h.keys && i != s.Selected {
				h.action(b.Label, b.Area, false)
				continue
			}
			h.deed(b)
		}
		return
	}
	if len(s.Buttons) > 1 {
		h.text(s.Buttons[1].Label, 580, 28, 2, 0.5, with(ivory, 0.8))
		if h.keys {
			h.key("B", 624, 36)
		}
	}
	h.mark("onward", 610, 466+3*pulse(0.7), 2, solid, with(ivory, in))
}

// pictureOf names the picture of a slide. Those of towns have their own prefix.
func pictureOf(s core.Slide) string {
	if strings.HasPrefix(s.Key, "town_") {
		return s.Key
	}
	return "story_" + s.Key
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
