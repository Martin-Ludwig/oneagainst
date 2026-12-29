package main

import (
	"fmt"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows an ambush, see core/ambush.go: the people on the wall behind the heroes,
// what they throw, who waits behind the foe, and the screens before, between and after.

// Where the wall stands: behind the heroes, a little further away.
const (
	wallX, wallY = -14, 152   // its top left corner
	wallStep     = 80         // from one helper to the next
	wallFirst    = 44         // the first of them
	wallFeet     = wallY + 34 // hidden behind the planks
)

const (
	folkStands = iota
	folkAims
	folkDoes
)

// folkDoesFor is how long a helper keeps the pose after a strike.
const folkDoesFor = 300 * time.Millisecond

// folkPart is the picture of a helper.
func folkPart(key string, pose int) rl.Rectangle {
	return rl.Rectangle{X: float32(pose * folkW), Y: float32(folkRows[key] * folkH), Width: folkW, Height: folkH}
}

// drawFolk draws a helper with the feet at x, y.
func drawFolk(t rl.Texture2D, key string, pose int, x, y, z float32, tint rl.Color) {
	w, h := folkW*z, folkH*z
	rl.DrawTexturePro(t, folkPart(key, pose), rl.Rectangle{X: round(x - w/2), Y: round(y - h + folkFeet*z), Width: w, Height: h}, rl.Vector2{}, 0, tint)
}

// posed is what a helper does now.
func posed(h *core.Hand) int {
	switch _, aims := h.Aims(); {
	case h.Down > 0:
		return folkStands
	case h.Since < folkDoesFor:
		return folkDoes
	case aims:
		return folkAims
	}
	return folkStands
}

// folkX is where the i-th helper stands on the wall.
func folkX(i int) float32 { return wallFirst + wallStep*float32(i) }

// drawWall shows the helpers and the wall in front of them. Whoever only waits stands in
// the shade, so that the heroes stay in front.
func (s *scene) drawWall() {
	l := s.backdrop()
	if s.siege == nil || l.wall.ID == 0 {
		return
	}
	calm := rl.Color{R: 176, G: 170, B: 206, A: 255}
	for i, h := range s.siege.Team {
		x, y, tint := folkX(i), float32(wallFeet), calm
		if h.Down > 0 { // only the top of the head can be seen
			drawFolk(l.folk, h.Key, folkStands, x, y+58, pixel, rl.Color{R: 120, G: 112, B: 150, A: 255})
			continue
		}
		if at, aims := h.Aims(); aims {
			tint = rl.ColorLerp(rl.White, calm, float32(at)/float32(core.RaidAim))
		} else if h.Since < folkDoesFor {
			tint = rl.White
		}
		if s.siege.Rally < core.RaidAim {
			y -= 8 * sin(float32(s.siege.Rally)/float32(core.RaidAim)*3.14)
		}
		drawFolk(l.folk, h.Key, posed(h), x, y, pixel, tint)
	}
	rl.DrawTexturePro(l.wall, whole(l.wall), rl.Rectangle{X: wallX, Y: wallY, Width: float32(l.wall.Width) * pixel, Height: float32(l.wall.Height) * pixel}, rl.Vector2{}, 0, rl.Color{R: 150, G: 142, B: 178, A: 255})
	for i, h := range s.siege.Team {
		if h.Down > 0 {
			s.drawDizzy(folkX(i), wallY-4)
		}
	}
}

// drawDizzy lets stars go round above somebody who was knocked over.
func (s *scene) drawDizzy(x, y float32) {
	for i := range 3 {
		a := float32(s.now.Seconds())*4 + float32(i)*2.1
		drawAround(s.star, x+22*cos(a), y+6*sin(a), 14, 14, 0, gold)
	}
}

// thingOf is what a helper throws. The others do without.
var thingOf = map[string]int{"lookout": 0, "trader": 1, "miller": 2}

// drawThrown shows what is in the air. It lands when the helper strikes.
func (s *scene) drawThrown() {
	if s.siege == nil {
		return
	}
	folk := s.backdrop().folk
	for i, h := range s.siege.Team {
		at, aims := h.Aims()
		thing, throws := thingOf[h.Key]
		q := 1 - float32(at)/float32(core.RaidAim)
		if !aims {
			continue
		}
		x0, y0, x1, y1 := folkX(i)+26, float32(wallFeet-96), float32(foeX), float32(groundY-86)
		x, y := x0+(x1-x0)*q, y0+(y1-y0)*q-90*q*(1-q)
		s.light(func() { drawAround(s.glow, x, y, 60, 60, 0, rl.Fade(gold, 0.5)) })
		switch {
		case throws && folk.ID > 0:
			src := rl.Rectangle{X: float32(thing * thingSize), Y: float32(folk.Height) - thingSize, Width: thingSize, Height: thingSize}
			drawTurned(folk, src, x, y, thingSize*pixel*0.8, 540*q)
		case h.Key == "hopper": // it goes itself
			drawFolkSpun(folk, x, y, q)
		default:
			drawAround(s.star, x, y, 26, 26, 400*q, rl.White)
		}
	}
}

// drawTurned draws a part of a texture around x, y.
func drawTurned(t rl.Texture2D, src rl.Rectangle, x, y, size, angle float32) {
	rl.DrawTexturePro(t, src, rl.Rectangle{X: x, Y: y, Width: size, Height: size}, rl.Vector2{X: size / 2, Y: size / 2}, angle, rl.White)
}

func drawFolkSpun(t rl.Texture2D, x, y, q float32) {
	src := folkPart("hopper", folkDoes)
	rl.DrawTexturePro(t, src, rl.Rectangle{X: x, Y: y, Width: src.Width, Height: src.Height}, rl.Vector2{X: src.Width / 2, Y: src.Height / 2}, 60*q, rl.White)
}

// drawCrowd shows who waits behind the foe, small and in the dark.
func (s *scene) drawCrowd() {
	if s.siege == nil {
		return
	}
	names := make([]string, 0, 3)
	for _, e := range s.visits.Enemies {
		names = append(names, lookOf(e.Name).figure)
	}
	for i := s.siege.Crowd() - 1; i >= 0; i-- {
		fig := s.figures[names[i%len(names)]]
		if fig == nil {
			continue
		}
		f := loop(fig.anim("idle"), s.now+time.Duration(i)*370*time.Millisecond, 180*time.Millisecond)
		x, y := [core.CrowdMost]float32{540, 590, 620, 566, 508}[i], [core.CrowdMost]float32{256, 262, 248, 244, 246}[i]
		const z = 1.2
		src := f.source() // foes look to the left already
		drawAround(s.shadow, x, y, 50, 10, 0, white(0.6))
		rl.DrawTexturePro(fig.base, src, rl.Rectangle{X: round(x - f.W*z/2), Y: round(y - f.H*z), Width: f.W * z, Height: f.H * z}, rl.Vector2{}, 0, rl.Color{R: 104, G: 100, B: 150, A: 255})
	}
}

// besieged shows how long it takes until the boss comes, and what the wall says.
func (h *hud) besieged(s *core.Siege, name float32) {
	if !s.Boss() {
		left := s.Left()
		c := ivory
		if left < 10*time.Second {
			c = rl.ColorLerp(bad, ivory, pulse(1.5))
		}
		h.text(fmt.Sprintf(core.TextRaidLeft, core.Clock(left)), 320, 18, 3, 0.5, c)
	}
	const shown = 900 * time.Millisecond
	if s.Rally < shown {
		h.text(core.TextRaidRally, heroX, 60, 4*pop(s.Rally), 0.5, with(gold, 4*(1-float32(s.Rally)/float32(shown))))
	} else if d := s.Down(); d != nil && s.Fresh(d) {
		h.text(fmt.Sprintf(core.TextRaidDown, d.Name), heroX, 62, 3, 0.5, bad)
	}
}

// volunteers shows the three who want to come to the wall.
func (h *hud) volunteers(s *core.Siege, r *core.Run, view *scene) {
	box(0, 0, screenWidth, screenHeight, with(ink, 0.62))
	h.pause(0.6)
	h.text(core.TextRaidPick, 320, 26, 4, 0.5, ivory)
	folk := view.backdrop().folk
	for i, b := range r.Buttons {
		f := s.Offer[i]
		a := b.Area
		chosen := h.keys && r.Selected == i
		x, y := h.slab(a, chosen)
		if !chosen {
			box(x+3, y+3, float32(a.W)-6, float32(a.H)-6, rl.Color{R: 44, G: 35, B: 58, A: 255})
		}
		mid, step := x+float32(a.W)/2, 1
		if hand := s.Hand(f); hand != nil {
			step = hand.Steps + 1
		}
		h.shine(mid, y+84, 170, 150, with(amber, 0.3))
		if folk.ID > 0 {
			drawFolk(folk, f.Key, folkStands, mid, y+150, pixel, rl.White)
		}
		h.text(f.Name, mid, y+162, 3, 0.5, gold)
		sign, kind := "swords", core.TextStrikes
		if f.Guards {
			sign, kind = "shield", core.TextGuards
		}
		w := textWidth(kind, 2)
		h.mark(sign, mid-w/2-4, y+212, 1, solid, amber)
		h.text(kind, mid+10, y+195, 2, 0.5, amber)
		h.paragraph(f.Text(step), mid, y+222, 2, 0.5, float32(a.W)-20, ivory)
		for k := range core.RaidSteps { // how far they are
			c := with(locked, 0.5)
			if k < step {
				c = gold
			}
			diamond(mid+28*float32(k-1), y+310, 9, ink)
			diamond(mid+28*float32(k-1), y+310, 7, c)
		}
		if b.Disabled {
			box(x, y, float32(a.W), float32(a.H), with(ink, 0.35))
		}
	}
	if s.Picks > 0 {
		h.text(fmt.Sprintf(core.TextRaidHeal, core.RaidHeals), 320, 438, 3, 0.5, good)
	}
	if h.keys {
		h.frame(r.ButtonList)
	}
}

// siege shows the screens before and after the fight.
func (h *hud) siege(g *core.Game, s *core.Siege, view *scene) {
	view.drawGate(s)
	h.shade()
	if s.Speaking() {
		h.say(s.Words)
		h.skip(1)
		return
	}
	if s.Phase == core.Alarm {
		h.text(s.Raid.Name, 320, 30, 5, 0.5, ivory)
		h.selected(s)
		return
	}
	h.dusk(g, s, view)
}

// selected draws the buttons of a siege, the first one is the usual step.
func (h *hud) selected(s *core.Siege) {
	for i, b := range s.Buttons {
		if !b.Disabled {
			h.action(b.Label, b.Area, i == 0)
		}
	}
	h.selection(s.ButtonList)
}

// dusk tells how it went and who did how much.
func (h *hud) dusk(g *core.Game, s *core.Siege, view *scene) {
	in := smooth(float32(s.Age) / float32(400*time.Millisecond))
	box(0, 0, screenWidth, screenHeight, with(ink, 0.7))
	title, c := core.TextRaidLost, ivory
	if s.Outcome == core.Won {
		title, c = core.TextRaidWon, gold
	}
	h.text(title, 320, 24, 6, 0.5, with(c, in))
	facts := fmt.Sprintf(core.TextRaidFell, s.Fell) + ", " + core.Clock(s.Clock)
	if s.Tip.On() && s.Gold > 0 { // the tip takes the room of the gold
		facts += fmt.Sprintf(", +%d gold", s.Gold)
	}
	h.text(facts, 320, 82, 2, 0.5, ivory)

	const top, tall = 108, 196
	folk := view.backdrop().folk
	n := len(s.Team) + 1
	wide := float32(608) / float32(n)
	for i := range n {
		x := 16 + wide*float32(i)
		box(x+2, top, wide-4, tall, with(ink, 0.78))
		mid, share := x+wide/2, 0
		if i == 0 {
			share = s.Share(s.Mine)
			drawSmall(view.pair.her, mid-20, top+114, 1.05)
			drawSmall(view.pair.him, mid+18, top+118, 1.05)
			h.text(core.TextBoth, mid, top+124, 2, 0.5, gold)
		} else {
			hand := s.Team[i-1]
			share = s.Share(hand.Dealt)
			if folk.ID > 0 {
				drawFolk(folk, hand.Key, folkStands, mid, top+116, 1.5, rl.White)
			}
			h.text(hand.Name, mid, top+124, 2, 0.5, gold)
		}
		h.text(fmt.Sprintf("%d%%", share), mid, top+148, 3, 0.5, ivory)
		full := (wide - 28) * in
		box(x+14, top+180, wide-28, 6, with(locked, 0.4))
		box(x+14, top+180, full*float32(share)/100, 6, amber)
	}
	if s.Gold > 0 && !s.Tip.On() {
		h.mark("coin", 232, 350, 2, solid, gold)
		h.text(fmt.Sprintf("+%d", s.Gold), 254, 326, 3, 0, ivory)
	}
	if s.XP > 0 {
		h.mark("badge", 372, 350, 2, solid, amber)
		h.text(fmt.Sprintf("+%d", s.XP), 394, 326, 3, 0, ivory)
	}
	h.tip(s.Tip, 346, in)
	if s.RankUp != "" {
		h.text(s.RankUp, 320, 362, 2, 0.5, gold)
	}
	h.selected(s)
}

// drawGate shows the place while nobody fights: everybody who may help is on the wall.
func (s *scene) drawGate(siege *core.Siege) {
	s.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	s.visit(siege.Raid.Area.Set)
	s.fights, s.hush, s.push = nil, 0, 0
	s.sway, s.rise = sin(float32(s.now.Seconds())*0.35)*10, 0
	progress := float32(0)
	if siege.Phase == core.Dusk {
		progress = 1
	}
	sky, land := s.here.lit(progress)
	s.drawBackdrop(sky, land, progress)
	l := s.backdrop()
	if l.wall.ID > 0 {
		for i, f := range siege.Raid.Folk {
			drawFolk(l.folk, f.Key, folkStands, 60+104*float32(i), 236, pixel, rl.Color{R: 220, G: 214, B: 236, A: 255})
		}
		for i := range 2 {
			rl.DrawTexturePro(l.wall, whole(l.wall), rl.Rectangle{X: -14 + 334*float32(i), Y: 200, Width: float32(l.wall.Width) * pixel, Height: float32(l.wall.Height) * pixel}, rl.Vector2{}, 0, rl.Color{R: 206, G: 198, B: 222, A: 255})
		}
	}
	s.light(func() { s.drawMotes(true) })
	s.drawTufts(land, false)
	s.layer(s.backdrop().near, s.sway*2.6, 292, 200, land)
}

// drawSmall draws somebody who stands still, with the feet at x, y.
func drawSmall(fig *figure, x, y, z float32) {
	f := fig.anim("idle")[0]
	rl.DrawTexturePro(fig.base, f.source(), rl.Rectangle{X: round(x + f.Left*z), Y: round(y + f.Top*z), Width: f.W * z, Height: f.H * z}, rl.Vector2{}, 0, rl.White)
}
