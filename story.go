package main

import (
	"strings"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// story shows a slide of the story. Its picture is half as large as the
// screen. Without it the words stand in front of the meadow.
func (h *hud) story(s *core.Story, view *scene) {
	slide := s.Slide()
	name := pictureOf(slide)
	for _, next := range s.Slides { // none of them keeps the player waiting
		if next.Key != meetingKey {
			fetch([]string{pictureOf(next)})
		}
	}
	if slide.Key == meetingKey {
		view.drawMeeting()
	} else if t, ok := h.still(name); ok {
		view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
		wide := float32(t.Width)
		rl.DrawTexturePro(t, rl.Rectangle{Width: wide, Height: wide * 3 / 4}, rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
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
	for _, line := range slide.Lines {
		y = h.paragraph(line, 320, y, 2, 0.5, 560, with(ivory, in)) + 8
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

// meetingKey is the one slide without a picture: the two stand on the roof.
const meetingKey = "roof"

// drawMeeting shows the hero and the rival before their fight.
func (s *scene) drawMeeting() {
	area := core.Worlds[0].Finale
	if names := picturesOf(area.Set); !have(names...) {
		fetch(names)
		s.drawMenu(0.3, nil)
		s.dots(320, 200, 1)
		return
	}
	s.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	s.visit(area.Set)
	s.fights = nil // the fight starts afresh
	s.sway, s.rise, s.push, s.hush, s.flash = 0, 0, 0, 0, 0
	sky, land := s.here.lit(1)
	s.drawBackdrop(sky, land, 1)
	s.drawTufts(land, true)
	s.drawEarly(land)
	for i, name := range [...]string{"hero", lookOf(area.Boss.Name).figure} {
		fig, x := s.figure(name), [...]float32{heroX, foeX}[i]
		f := loop(fig.anim("idle"), s.now, 130*time.Millisecond)
		drawAround(s.shadow, x, groundY+1, 120, 26, 0, white(0.75))
		drawShadow(fig.base, f, x, groundY, 0.46)
		drawFrame(fig.base, f, x, groundY, rl.White)
	}
	s.light(func() { s.drawMotes(true) })
	s.drawMotes(false)
	s.drawTufts(land, false)
	rl.DrawRectangleGradientV(0, 310, screenWidth, 60, with(ink, 0), with(ink, 0.88))
	box(0, 370, screenWidth, 110, with(ink, 0.88))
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
