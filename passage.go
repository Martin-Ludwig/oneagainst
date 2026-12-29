package main

import (
	"fmt"
	"math"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// A passage leads from one screen to the next. The new screen is there at once and takes
// presses, the passage only lays the old one over it and takes that away. So the player
// never waits for it.
type passage struct {
	kind  passageKind
	age   time.Duration
	at    core.Point // the planet that the flight leaves or lands on
	last  stop
	begun *core.Run // the last fight that was opened

	old   rl.RenderTexture2D // what the old screen looked like
	fresh bool               // it was painted for this press
	shows bool               // it belongs to the passage that runs
}

type passageKind int

const (
	noPassage passageKind = iota
	fades                 // the old screen gives way to the new one
	brightens             // the same out of the dark, if nobody knew that the screen would change
	departs               // the map shrinks to the planet it lies on
	lands                 // the planet grows until its map is there
	cuts                  // a blow cuts the screen in two, and behind it stands the foe
)

var passageTimes = [...]time.Duration{
	fades:     160 * time.Millisecond,
	brightens: 200 * time.Millisecond,
	departs:   420 * time.Millisecond,
	lands:     420 * time.Millisecond,
	cuts:      440 * time.Millisecond,
}

// stop is a place that the player sees as one, whatever the game rebuilds in it.
type stop struct {
	screen core.Screen
	waits  bool // for the pictures of a fight
}

// name is the same for two stops without a passage between them.
func (s stop) name() string {
	switch screen := s.screen.(type) {
	case *core.Run:
		return fmt.Sprintf("run %p %t", screen, s.waits)
	case *core.Story:
		return fmt.Sprintf("story %p", screen)
	case *core.Menu:
		return fmt.Sprintf("menu %d", screen.Kind)
	case *core.Map:
		return "map " + screen.World.ID
	}
	return fmt.Sprintf("%T", s.screen)
}

// between chooses the passage from a to b, and the planet for a flight. known says whether
// there is a picture of a, begun is the last fight that was opened.
func between(a, b stop, known bool, begun *core.Run) (passageKind, core.Point) {
	if a.screen == nil || a.name() == b.name() {
		return noPassage, core.Point{}
	}
	if !known {
		return brightens, core.Point{}
	}
	switch to := b.screen.(type) {
	case *core.Run:
		if !b.waits && to != begun {
			return cuts, core.Point{}
		}
	case *core.Chart:
		if from, ok := a.screen.(*core.Map); ok {
			if at, ok := planetOf(to, from.World); ok {
				return departs, at
			}
			return departs, core.Point{X: screenWidth / 2, Y: 200} // it lies on another page
		}
	case *core.Map:
		if from, ok := a.screen.(*core.Chart); ok {
			if at, ok := planetOf(from, to.World); ok {
				return lands, at
			}
		}
	case *core.Story: // told on arrival
		if from, ok := a.screen.(*core.Chart); ok {
			return lands, from.At(from.Site())
		}
	}
	return fades, core.Point{}
}

// planetOf is where the chart shows a world.
func planetOf(c *core.Chart, w *core.World) (core.Point, bool) {
	for _, s := range c.Sites {
		if s.World == w.ID {
			return c.At(s), true
		}
	}
	return core.Point{}, false
}

// mayLead reports whether a press can lead to another screen. Only then the screen is
// painted twice, so a fight never pays for it.
func mayLead(in core.Input, s core.Screen) bool {
	if in.Tap == nil && !in.Confirm && !in.Back && !in.Pause && in.Key == core.NoKey {
		return false
	}
	r, ok := s.(*core.Run)
	return !ok || r.Outcome != core.Fighting || r.Paused || r.Fleeing() || r.Speaking() || r.Asking()
}

// keep paints the screen as it is now, in case it is gone after this frame.
func (p *passage) keep(paint func()) {
	if p.old.ID == 0 {
		if p.old = rl.LoadRenderTexture(screenWidth, screenHeight); p.old.ID == 0 {
			return
		}
		rl.SetTextureFilter(p.old.Texture, rl.FilterBilinear)
	}
	rl.BeginTextureMode(p.old)
	rl.ClearBackground(rl.Black)
	paint()
	rl.BeginBlendMode(rl.BlendAdditive) // whatever was see-through left holes in the picture
	box(0, 0, screenWidth, screenHeight, rl.Black)
	rl.EndBlendMode()
	rl.EndTextureMode()
	p.fresh = true
}

// follow is told what is on the screen now and begins a passage if that is new.
func (p *passage) follow(now stop) {
	p.age += time.Duration(min(rl.GetFrameTime(), 1.0/20) * float32(time.Second)) // loading does not count
	if kind, at := between(p.last, now, p.fresh, p.begun); kind != noPassage {
		p.kind, p.at, p.age, p.shows = kind, at, 0, p.fresh
	} else if p.fresh && p.shows {
		p.kind = noPassage // its picture was painted over
	}
	if r, ok := now.screen.(*core.Run); ok && !now.waits {
		p.begun = r
	}
	p.last, p.fresh = now, false
}

// draw lays what is left of the old screen over the new one.
func (p *passage) draw() {
	if p.kind == noPassage {
		return
	}
	t := float32(p.age) / float32(passageTimes[p.kind])
	if t >= 1 {
		p.kind = noPassage
		return
	}
	switch p.kind {
	case fades:
		p.piece(rl.Rectangle{Width: screenWidth, Height: screenHeight}, 0, 0, white(1-smooth(t)))
	case brightens:
		box(0, 0, screenWidth, screenHeight, with(ink, 1-smooth(t)))
	case departs:
		p.depart(smooth(t))
	case lands:
		p.land(t)
	case cuts:
		p.cut(t)
	}
}

// step is the height of the rows in which round and slanted edges are drawn, in the pixels
// of the pictures.
const step = 2 * pixel

// piece draws a part of the old screen, moved by x and y.
func (p *passage) piece(part rl.Rectangle, x, y float32, tint rl.Color) {
	p.zoomed(rl.Rectangle{X: part.X + x, Y: part.Y + y, Width: part.Width, Height: part.Height}, rl.Vector2{X: x, Y: y}, 1, tint)
}

// zoomed fills to with what lies there of the old screen, which is z times as large and
// begins at corner. Beside the old screen there is nothing.
func (p *passage) zoomed(to rl.Rectangle, corner rl.Vector2, z float32, tint rl.Color) {
	left, right := max(to.X, corner.X), min(to.X+to.Width, corner.X+screenWidth*z)
	top, bottom := max(to.Y, corner.Y), min(to.Y+to.Height, corner.Y+screenHeight*z)
	if left >= right || top >= bottom {
		return
	}
	w, h := (right-left)/z, (bottom-top)/z
	src := rl.Rectangle{X: (left - corner.X) / z, Y: screenHeight - (top-corner.Y)/z - h, Width: w, Height: -h} // it stands on its head
	rl.DrawTexturePro(p.old.Texture, src, rl.Rectangle{X: left, Y: top, Width: right - left, Height: bottom - top}, rl.Vector2{}, 0, tint)
}

// chord is half of the width of a circle, so far from its middle, in whole steps.
func chord(r, away float32) float32 {
	if away = abs(away); away >= r {
		return 0
	}
	return step * round(float32(math.Sqrt(float64(r*r-away*away)))/step)
}

const (
	globe  = 36  // the radius of a planet, about
	around = 408 // of the circle around the screen
)

// depart closes a circle around the old map, and what is left shrinks to a ball where its
// planet is.
func (p *passage) depart(t float32) {
	const ball = screenHeight / 2 // the largest one that the map fills
	r := mix(around, globe, t)
	t = 1 - max(0, min(r, ball)-globe)/(ball-globe) // since then
	z := min(1, r/ball)
	x, y := mix(screenWidth/2, float32(p.at.X), t), mix(screenHeight/2, float32(p.at.Y), t)
	alpha := min(1, (1-t)/0.15)
	corner := rl.Vector2{X: x - screenWidth/2*z, Y: y - screenHeight/2*z}
	air := with(rl.Color{R: 168, G: 204, B: 255, A: 255}, 0.8*alpha)
	for row := float32(0); row < screenHeight; row += step {
		half, edge := chord(r, row+step/2-y), chord(r+step, row+step/2-y)
		box(x-edge, row, edge-half, step, air)
		box(x+half, row, edge-half, step, air)
		p.zoomed(rl.Rectangle{X: x - half, Y: row, Width: 2 * half, Height: step}, corner, z, white(alpha))
	}
}

// land flies towards a planet of the old chart. The new map lies in it.
func (p *passage) land(t float32) {
	in := t * t
	z := 1 + 4*in
	px, py := float32(p.at.X), float32(p.at.Y)
	x := min(max(mix(px, screenWidth/2, smooth(t)), screenWidth-(screenWidth-px)*z), px*z) // the chart fills the screen
	y := min(max(mix(py, screenHeight/2, smooth(t)), screenHeight-(screenHeight-py)*z), py*z)
	r := mix(globe, 1.5*around, in) * smooth(t/0.25)
	corner := rl.Vector2{X: x - px*z, Y: y - py*z}
	tint := white((1 - t) / 0.3)
	for row := float32(0); row < screenHeight; row += step {
		half := chord(r, row+step/2-y)
		p.zoomed(rl.Rectangle{Y: row, Width: x - half, Height: step}, corner, z, tint)
		p.zoomed(rl.Rectangle{X: x + half, Y: row, Width: screenWidth - x - half, Height: step}, corner, z, tint)
	}
}

// cut lets a blade go through the old screen, and both halves fall apart. It flashes once,
// not more.
func (p *passage) cut(t float32) {
	const blow = 0.22 // until it is through
	apart := max(t-blow, 0) / (1 - blow)
	way := 520 * apart * apart
	reach := smooth(t/blow) * screenHeight // the blade comes from above
	for row := float32(0); row < screenHeight; row += step {
		at := step * round((screenWidth/2+(screenHeight/2-row)*0.5)/step)
		p.piece(rl.Rectangle{Y: row, Width: at, Height: step}, -way, way*0.25, rl.White)
		p.piece(rl.Rectangle{X: at, Y: row, Width: screenWidth - at, Height: step}, way, -way*0.25, rl.White)
		if row < reach {
			box(at-way-step, row+way*0.25, step, step, gold)
			box(at+way, row-way*0.25, step, step, ivory)
		}
	}
	flash := smooth(t / blow)
	if t > blow {
		flash = 1 - smooth(apart/0.5)
	}
	box(0, 0, screenWidth, screenHeight, with(ivory, 0.55*flash))
}

func mix(a, b, t float32) float32 { return a + (b-a)*t }
