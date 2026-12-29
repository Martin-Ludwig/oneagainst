package main

import (
	"fmt"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// rivetHead is the second rivet on the picture of a skill: the smith has hammered it tight.
func rivetHead(x, y, r float32, tint rl.Color) {
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, r+2, with(ink, float32(tint.A)/255))
	rl.DrawCircleV(at, r, tinted(gold, tint))
	shine := max(round(r/2), 2)
	box(x-shine, y-shine, shine, shine, tinted(rl.White, tint))
}

// charges are the dots of a skill that has some, in the row of the moves of a combo. The ring
// around the next one closes while it fills.
func (h *hud) charges(c *core.Chain, x, y float32) {
	const r, apart = 6, 24
	if c.Most() < 2 {
		return
	}
	full := c.Charges()
	for i := range c.Most() {
		at := rl.Vector2{X: x + (float32(i)-float32(c.Most()-1)/2)*apart, Y: y}
		rl.DrawCircleV(at, r+4, ink)
		switch {
		case i < full:
			rl.DrawCircleV(at, r+1, gold)
			rl.DrawCircleV(at, r-2, ivory)
		case i == full:
			rl.DrawRing(at, r-2, r+2, 0, 360, 24, veiled)
			rl.DrawRing(at, r-2, r+2, -90, -90+360*c.Charge(), 24, gold)
		default:
			rl.DrawRing(at, r-2, r, 0, 360, 24, veiled)
		}
	}
}

// better is the screen on which the smith makes a skill better: as it is on the left, as it
// would be on the right, and the price on the button.
func (h *hud) better(g *core.Game, r *core.Rivet, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	p := &g.Profile
	h.text(r.Now.Name, 84, 20, 4, 0, rl.ColorLerp(hue(r.Now.Color), rl.White, 0.3))
	h.riches(p, core.GemOf(r.Now.Set))

	before, after := core.TextToday, core.TextUpgraded
	if r.Done {
		before, after = core.TextBefore, core.TextToday
	}
	h.version(r.Now, before, 8, false)
	h.version(r.Then, after, 324, true)

	b := r.Buttons[0]
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y)+6, float32(b.Area.W), float32(b.Area.H)-12
	face, c, tint := ivory, ink, rl.White
	if b.Disabled {
		face, c, tint = shut, locked, rl.Color{R: 150, G: 144, B: 160, A: 255}
	}
	box(x, y, w, height, face)
	if r.Done {
		h.write(b.Label, x+w/2, y+height/2-14, 4, 0.5, 0, c)
	} else {
		h.write(b.Label, x+w/2, y+10, 4, 0.5, 0, c)
		coins, scrap, raw := core.UpgradePrice()
		h.stampMark("coin", x+44, y+66, 2, c)
		h.write(strconv.Itoa(coins), x+60, y+58, 2, 0, 0, c)
		h.scrap(x+142, y+65, 1, tint)
		h.write(strconv.Itoa(scrap), x+160, y+58, 2, 0, 0, c)
		h.rough(core.GemOf(r.Now.Set), x+212, y+65, 1, tint)
		h.write(strconv.Itoa(raw), x+230, y+58, 2, 0, 0, c)
	}
	h.selection(r.ButtonList)
	h.chat(&r.Talk)
}

// riches are what the player can pay with, in one row below the headline.
func (h *hud) riches(p *core.Profile, gem *core.Gem) {
	x := float32(100)
	h.mark("coin", x, 74, 2, solid, gold)
	text := fmt.Sprintf("%d gold", p.Gold)
	h.text(text, x+20, 58, 2, 0, ivory)
	x += 20 + textWidth(text, 2) + 30
	h.scrap(x, 66, 1, rl.White)
	text = fmt.Sprintf("%d scrap", p.Scrap)
	h.text(text, x+18, 58, 2, 0, ivory)
	x += 18 + textWidth(text, 2) + 30
	h.rough(gem, x, 66, 1, rl.White)
	h.text(plural(p.Raw[gem.ID], "shard"), x+18, 58, 2, 0, ivory)
}

// versionWide and versionHigh are the size of the ground of one version of a skill.
const versionWide, versionTop, versionHigh = 308, 92, 280

// version says what a skill does with what it costs, in half of the screen from x.
func (h *hud) version(s *core.Skill, title string, x float32, bright bool) {
	face, words := with(ink, 0.7), locked
	if bright {
		face, words = rl.Color{R: 78, G: 64, B: 92, A: 255}, gold
	}
	box(x, versionTop, versionWide, versionHigh, face)
	h.framed(s, 0, x+40, versionTop+42, 48, 2, hue(s.Color), rl.White)
	h.text(title, x+78, versionTop+18, 3, 0, words)
	h.costs(costs(s), x+78, versionTop+58, 0, ivory)
	all, _ := aboutLines(s)
	y := float32(versionTop + 84)
	for _, l := range all {
		y = h.paragraph(l.text, x+14, y, 2, 0, versionWide-28, l.color) + 6
	}
}
