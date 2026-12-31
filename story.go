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
	name := "story_" + s.Picture()
	if strings.HasPrefix(slide.Key, "town_") {
		name = slide.Key
	}
	for _, next := range s.Slides { // none of them keeps the player waiting
		fetch([]string{pictureOf(next), "galley"})
		if next.Back != "" {
			fetch([]string{"story_" + next.Back})
		}
	}
	if t, ok := h.still(name); ok {
		view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
		wide := float32(t.Width)
		rl.DrawTexturePro(t, rl.Rectangle{Width: wide, Height: wide * 3 / 4}, rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
		h.souvenirs(slide.Key, p)
		if slide.Key == "sink_mind_your_head" {
			h.boatName(p)
		}
		if slide.Key == "minute_back_tower" && p.Passed("rushhour") {
			behindTheClock(view.now)
		}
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
	if len(slide.Looks) > 0 { // there are buttons below
		h.looks(s)
		return
	}
	asks := s.Asking() && slide.Leave == 0
	if slide.Leave > 0 {
		for _, b := range s.Buttons {
			h.deed(b)
		}
		return
	}
	if line := s.Saying(); line != "" {
		letters, all := core.Heard(line, s.Spoken)
		h.talk(line, letters, all && !asks)
	} else if !asks {
		h.mark("onward", 610, 466+3*pulse(0.7), 2, solid, with(ivory, in))
	}
	if asks {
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
		h.skip(in)
	}
}

// behindTheClock puts two eyes into the open door of the tower, over its perch. The figure
// has a frame of its own around them, which stays away.
func behindTheClock(now time.Duration) {
	const name = "clockeyes"
	t, ok := trifles[name]
	if !ok {
		if !have(name) {
			fetch([]string{name})
			return
		}
		t = loadTexture(name, rl.FilterPoint)
		trifles[name] = t
	}
	a := atlas[name]["idle"]
	f := a[0]
	if now%(3*time.Second) > 2850*time.Millisecond { // a blink
		f = a[len(a)-1]
	}
	src := f.source()
	src.X, src.Y, src.Width, src.Height = src.X+9, src.Y+16, 22, 15
	rl.DrawTexturePro(t, src, rl.Rectangle{X: 276, Y: 150, Width: 88, Height: 60}, rl.Vector2{}, 0, rl.White)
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
	h.stillOf = name
	if strings.HasPrefix(name, "map_") {
		h.stillThere = mapCanvas(canvasOf(picture(name))).texture(rl.FilterPoint)
	} else {
		h.stillThere = loadTexture(name, rl.FilterPoint)
	}
	return h.stillThere, true
}
