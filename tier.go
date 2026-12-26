package main

import (
	"fmt"
	"math"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the tiers of the equipment, see core/tier.go: an iron frame around every
// piece that was raised, how it grows under the hammer, the Star Crumbs, and the ants who
// sell them.

// iron are the tones of the frame of the first tier, from dark to light.
var iron = [...]rl.Color{
	{R: 16, G: 20, B: 31, A: 255}, {R: 44, G: 56, B: 88, A: 255}, {R: 76, G: 100, B: 132, A: 255},
	{R: 124, G: 156, B: 184, A: 255}, {R: 180, G: 204, B: 220, A: 255}, {R: 232, G: 244, B: 248, A: 255},
}

// crumb draws a Star Crumb around x, y.
func (h *hud) crumb(x, y, z float32, tint rl.Color) { h.cell(1, roughRow, x, y, z, tint) }

// tierFrame draws so much of the frame of a tier, from its rivets around to the middle of
// the lower edge. The first tier, which every piece has, is none.
func tierFrame(r rl.Rectangle, tier int, share float32) {
	if tier < 1 || share <= 0 {
		return
	}
	const thick = 8
	half := r.Width / 2
	reach := share * (half + r.Height + half)
	top := min(reach, half)
	side := min(max(reach-half, 0), r.Height)
	low := min(max(reach-half-r.Height, 0), half)
	bar := func(x, y, w, height float32, light, dark rl.Color, flat bool) {
		if w <= 0 || height <= 0 {
			return
		}
		box(x, y, w, height, iron[0])
		if flat {
			box(x, y+2, w, height-4, dark)
			box(x, y+2, w, 2, light)
		} else {
			box(x+2, y, w-4, height, dark)
			box(x+2, y, 2, height, light)
		}
	}
	mid, right, foot := r.X+half, r.X+r.Width, r.Y+r.Height
	bar(mid-top, r.Y, 2*top, thick, iron[4], iron[3], true)
	bar(r.X, r.Y, thick, side, iron[4], iron[2], false)
	bar(right-thick, r.Y, thick, side, iron[2], iron[1], false)
	bar(r.X, foot-thick, low, thick, iron[2], iron[1], true)
	bar(right-low, foot-thick, low, thick, iron[2], iron[1], true)
	corner := func(x, y float32) {
		box(x-2, y-2, 14, 14, iron[0])
		box(x, y, 10, 10, iron[3])
		box(x, y, 10, 2, iron[5])
		box(x, y, 2, 10, iron[4])
	}
	if reach >= half {
		corner(r.X, r.Y)
		corner(right-10, r.Y)
	}
	if reach >= half+r.Height {
		corner(r.X, foot-10)
		corner(right-10, foot-10)
	}
	if share < 1 { // where it still glows
		hot := rl.Color{R: 255, G: 232, B: 160, A: 255}
		switch {
		case low > 0:
			box(r.X+low-6, foot-thick-1, 10, thick+2, hot)
			box(right-low-4, foot-thick-1, 10, thick+2, hot)
		case side > 0:
			box(r.X-1, r.Y+side-6, thick+2, 10, hot)
			box(right-thick-1, r.Y+side-6, thick+2, 10, hot)
		default:
			box(mid-top-4, r.Y-1, 10, thick+2, hot)
			box(mid+top-6, r.Y-1, 10, thick+2, hot)
		}
	}
	for i := range tier {
		rivet(mid+float32(i)*24-float32(tier-1)*12, r.Y+4)
	}
}

func rivet(x, y float32) {
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, 10, iron[0])
	rl.DrawCircleV(at, 8, iron[2])
	rl.DrawCircleV(rl.Vector2{X: x - 1, Y: y - 1}, 6, iron[4])
	rl.DrawCircleV(rl.Vector2{X: x - 2, Y: y - 2}, 3, iron[5])
}

// framedPiece is the place of the frame around the picture of a piece with its middle at x, y.
func framedPiece(x, y float32) rl.Rectangle {
	return rl.Rectangle{X: round(x) - 66, Y: round(y) - 75, Width: 132, Height: 155}
}

// hammered shows the moment in which a piece is raised: the hammer comes down on the rivet,
// it flashes, and the frame grows from there.
func (h *hud) hammered(r *core.Raising, tier int, x, y float32) {
	f := framedPiece(x, y)
	since := float32(r.Age-core.RaiseHits) / float32(core.RaiseHits)
	tierFrame(f, tier, r.Share())
	top := rl.Vector2{X: x, Y: f.Y + 4}
	if since >= 0 && since < 1 {
		h.shine(top.X, top.Y, 260*(1-since)+60, 260*(1-since)+60, with(gold, 1-since))
		for i := range 10 {
			a := float64(i)*0.62 + 0.2
			d := 14 + 70*since
			box(top.X+d*float32(math.Cos(a))-3, top.Y+d*float32(math.Sin(a))*0.7+30*since*since-3, 6, 6, with(rl.Color{R: 255, G: 226, B: 130, A: 255}, 1-since))
		}
	}
	if since < 1 {
		swing := smooth(min(since+1, 1)) // from above to the rivet
		angle := -70 * (1 - swing)
		if since > 0 {
			angle = -34 * smooth(since)
		}
		hammer(rl.Vector2{X: top.X + 58, Y: top.Y - 6}, angle, 1-max(since, 0))
	}
}

// hammer is a small one that turns around the end of its handle.
func hammer(hand rl.Vector2, angle, alpha float32) {
	part := func(x, y, w, height float32, c rl.Color) {
		rl.DrawRectanglePro(rl.Rectangle{X: hand.X, Y: hand.Y, Width: w, Height: height}, rl.Vector2{X: -x, Y: -y}, angle, with(c, alpha))
	}
	part(-62, -5, 64, 10, ink)
	part(-60, -3, 60, 6, rl.Color{R: 176, G: 116, B: 70, A: 255})
	part(-72, -20, 24, 36, ink)
	part(-70, -18, 20, 32, iron[3])
	part(-70, -18, 6, 32, iron[4])
}

// purseOfSmith stands at the left edge: what the smith takes and the player has.
func (h *hud) purseOfSmith(p *core.Profile) {
	h.mark("coin", 38, 112, 2, solid, gold)
	h.text(strconv.Itoa(p.Gold), 38, 116, 2, 0.5, ivory)
	h.scrap(38, 158, 1.5, rl.White)
	h.text(strconv.Itoa(p.Scrap), 38, 178, 2, 0.5, ivory)
	h.crumb(38, 220, 1.5, rl.White)
	h.text(strconv.Itoa(p.Crumbs), 38, 240, 2, 0.5, ivory)
}

// tierPrice are three prices in one row on the button of the smith. What is missing is red.
func (h *hud) tierPrice(p *core.Profile, price core.Improvement, x, y float32, c, tint rl.Color) {
	amount := func(at float32, have, need int) {
		shown := c
		if have < need {
			shown = rl.Color{R: 176, G: 36, B: 44, A: 255}
		}
		h.write(strconv.Itoa(need), at, y-7, 2, 0, 0, shown)
	}
	h.stampMark("coin", x+16, y, 1, c)
	amount(x+27, p.Gold, price.Gold)
	h.scrap(x+92, y, 0.75, tint)
	amount(x+104, p.Scrap, price.Scrap)
	h.crumb(x+134, y, 1, tint)
	amount(x+148, p.Crumbs, price.Crumbs)
}

// homes are the pictures behind the neighbors, by their area.
var homes = map[string]string{"picnic": "story_anttown", "house": "story_teatime"}

// neighbors is where somebody has a wish, and where the ants sell a Star Crumb.
func (h *hud) neighbors(g *core.Game, a *core.Neighbors, view *scene) {
	if t, ok := h.still(homes[a.Area]); ok {
		rl.DrawTexturePro(t, whole(t), rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
		box(0, 0, screenWidth, screenHeight, with(ink, 0.55))
	} else {
		view.drawMenu(0.3, nil)
	}
	h.leave(0.9)
	p := &g.Profile
	h.text(a.Name(), 84, 24, 4, 0, ivory)
	h.purse(*p)
	if a.Sells() {
		h.crumb(100, 92, 1, rl.White)
		h.text(fmt.Sprintf(core.TextHave, p.Crumbs), 120, 84, 2, 0, gold)
	}
	i := 0
	if a.Thanks != nil || a.Errand != nil {
		b := a.Buttons[i].Area
		x, y, w, height := float32(b.X), float32(b.Y), float32(b.W), float32(b.H)
		if a.Thanks != nil {
			h.thanks(g, a.Thanks, x, y, w, height)
		} else {
			h.request(g, a.Errand, true, x, y, w, height)
		}
		i++
	}
	if !a.Sells() {
		h.selection(a.ButtonList)
		return
	}
	b := a.Buttons[i]
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y), float32(b.Area.W), float32(b.Area.H)
	face, title, quiet, tint := ivory, ink, rl.Color{R: 92, G: 78, B: 100, A: 255}, rl.White
	if b.Disabled {
		face, title, quiet, tint = shut, locked, locked, rl.Color{R: 150, G: 144, B: 160, A: 255}
	}
	box(x, y, w, height, face)
	h.write(core.TextSixtyOfUs, x+16, y+14, 2, 0, 0, quiet)
	h.crumb(x+64, y+100, 4, tint)
	h.write(b.Label, x+130, y+62, 4, 0, 0, title)
	h.stampMark("coin", x+142, y+128, 2, title)
	h.write(strconv.Itoa(core.CrumbPrice), x+164, y+116, 3, 0, 0, title)
	h.selection(a.ButtonList)
}
