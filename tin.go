package main

import (
	"fmt"
	"math"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The lunch tin of the scouts, painted by art/tin.py. Closed it stands in the
// middle, open it is the stage for the two rivets that were in it.
const (
	tinX      = 20
	tinClosed = 108 // the top of its picture
	tinOpen   = 44
	rivetY    = 132 // where the rivets lie
	rivetSize = 68
	faceSize  = 48 // the round picture of the skill in it

	rattleEvery = 2600 * time.Millisecond
	rattleApart = 260 * time.Millisecond
)

// rattles tells how hard the rivets in the closed tin knock, from 0 to 1: twice,
// and then it is quiet for a while.
func rattles(age time.Duration) float32 {
	at := (age + rattleEvery - 500*time.Millisecond) % rattleEvery
	for i := range time.Duration(2) {
		if since := at - i*rattleApart; since >= 0 && since < 160*time.Millisecond {
			return 1 - float32(since)/float32(160*time.Millisecond)
		}
	}
	return 0
}

// share is how much of the time from start on has passed, from 0 to 1.
func share(now, start, length time.Duration) float32 {
	return min(max(float32(now-start)/float32(length), 0), 1)
}

// tinPart draws a part of the sheet with its top left corner at x, y.
func (h *hud) tinPart(src rl.Rectangle, x, y, w, height float32, tint rl.Color) {
	rl.DrawTexturePro(h.tin, src, rl.Rectangle{X: round(x), Y: round(y), Width: round(w), Height: round(height)}, rl.Vector2{}, 0, tint)
}

// tinSign draws one with its middle at x, y, z times as large.
func (h *hud) tinSign(src rl.Rectangle, x, y, z float32, tint rl.Color) {
	h.tinPart(src, x-src.Width*z/2, y-src.Height*z/2, src.Width*z, src.Height*z, tint)
}

func lidOf(set *core.Set) rl.Rectangle {
	if lid, ok := tinLids[set.ID]; ok {
		return lid
	}
	return tinLids[""]
}

// closedTin is the screen before the tin is opened.
func (h *hud) closedTin(p *core.Pack, view *scene) {
	view.drawMenu(0.25, nil)
	light := rl.ColorLerp(hue(p.Set.Color), rl.White, 0.3)
	h.text(core.TextPack, 320, 20, 5, 0.5, rl.White)
	h.text(p.Set.Place, 320, 68, 3, 0.5, light)
	h.shine(320, 230, 900, 460, with(hue(p.Set.Color), 0.35+0.1*pulse(0.4)))
	knock := rattles(p.Age)
	x, y := tinX+pixel*round(1.5*knock*sin(float32(p.Age.Seconds())*70)), tinClosed-pixel*round(3*knock)
	h.tinShadow(tinClosed, 1)
	h.tinPart(lidOf(p.Set), x, y, tinBase.Width*pixel, tinBase.Height*pixel, rl.White)
	h.tinPart(tinStrap, x+(tinBase.Width-tinStrap.Width), y, tinStrap.Width*pixel, tinStrap.Height*pixel, rl.White)
	h.text(p.Line, 320, 372, 2, 0.5, ivory)
	button := core.Rect{X: 190, Y: 392, W: 260, H: 88}
	h.action(p.Buttons[0].Label, button, true)
	if h.keys {
		h.key("A", 432, 414)
	}
}

func (h *hud) tinShadow(top, alpha float32) {
	drawAround(h.glow, 320, top+236, 720, 90, 0, with(rl.Color{A: 255}, 0.9*alpha))
}

// openTin draws the tin with everything in it at the moment p.Age.
func (h *hud) openTin(p *core.Pack) {
	plan, now := &p.Plan, p.Age
	lift := share(now, 0, core.TinLift)
	top := tinOpen + (tinClosed-tinOpen)*(1-smooth(lift))
	h.tinShadow(top, 1)
	wide, high := tinBase.Width*pixel, tinBase.Height*pixel
	back := share(now, core.TinLift*2/3, core.TinLift/3) // the lid leans back behind the tin
	h.tinPart(tinInner, tinX, top+14-tinInner.Height*pixel*back, wide, tinInner.Height*pixel*back, rl.Color{R: 190, G: 184, B: 206, A: 255})
	h.tinPart(tinBase, tinX, top, wide, high, rl.White)

	h.tinSign(tinSandwich, 560, top+62, pixel, rl.White)
	h.rough(core.GemOf(p.Set.ID), 562, top+118, pixel, rl.White)
	h.text(fmt.Sprintf("+%d", p.Raw), 562, top+146, 2, 0.5, rl.White)
	h.text("shard", 562, top+164, 2, 0.5, ivory)
	h.tinSign(scrapCube, 78, top+84, pixel, rl.White)
	h.text(fmt.Sprintf("+%d", p.Scrap), 78, top+114, 2, 0.5, rl.White)
	h.text("scrap", 78, top+132, 2, 0.5, ivory)

	h.notches(p, top)
	if lift < 1 {
		up := smooth(share(now, core.TinLift/4, core.TinLift/2))
		h.tinPart(lidOf(p.Set), tinX, top, wide, high*(1-up), rl.White)
		off := smooth(share(now, 0, core.TinLift*2/3)) // the strap jumps off
		h.tinPart(tinStrap, tinX+tinBase.Width-tinStrap.Width+60*off, top-150*off, tinStrap.Width*pixel, tinStrap.Height*pixel, white(1-off*off))
	}
	for i, c := range p.Cards {
		h.lying(p, i, c)
	}
	for i, hop := range plan.Hops {
		t := share(now, hop.At, core.TinHop)
		if t <= 0 || t >= 1 {
			continue
		}
		fromX, fromY := cardX(p, hop.Card)+20*sin(float32(i)*2.4), float32(rivetY)+16*sin(float32(i)*1.7)
		toX, toY := notchAt(hop.Notch, top)
		h.tinSign(scrapParts[i%len(scrapParts)], fromX+(toX-fromX)*t, fromY+(toY-fromY)*t-90*t*(1-t)*2, pixel, rl.White)
	}
}

func cardX(p *core.Pack, i int) float32 {
	a := p.Buttons[i].Area
	return float32(a.X) + float32(a.W)/2
}

// notchAt is the middle of a notch in the front of the tin.
func notchAt(i int, top float32) (x, y float32) {
	return tinX + (slotLeft+float32(i)*slotApart+slotW/2.0)*pixel, top + (slotTop+slotH/2)*pixel
}

// notches shows the parts that are collected, and the scrap that ten of them make.
func (h *hud) notches(p *core.Pack, top float32) {
	plan, now := &p.Plan, p.Age
	h.write("Scrap", 134, top+212, 2, 1, 0, ink)
	h.write("parts", 134, top+230, 2, 1, 0, ink)
	n := plan.Notches(p.PartsBefore, now)
	for i := range n {
		x, y := notchAt(i, top)
		h.tinSign(scrapParts[(i*3+1)%len(scrapParts)], x, y, pixel, rl.White)
	}
	pressed := plan.Pressed(now)
	if pressed == 0 {
		h.write(fmt.Sprintf("%d/%d", n, core.PartsPerScrap), 512, top+221, 2, 0, 0, ink)
		return
	}
	t := share(now, plan.Presses[pressed-1], 300*time.Millisecond)
	if t < 1 { // the row flashes and slides together
		left, _ := notchAt(0, top)
		right, y := notchAt(core.PartsPerScrap-1, top)
		w := (right - left + 26) * (1 - t)
		box(right+13-w, y-10, w, 20, white(1-t*0.5))
	}
	x, y := float32(528), top+228-40*(1-t)*(1-t)
	h.shine(x, y, 150, 120, with(gold, 0.6*(1-share(now, plan.Presses[pressed-1], time.Second))))
	h.tinSign(scrapCube, x, y, pixel, rl.White)
	h.write("+"+strconv.Itoa(pressed), 556, top+221, 2, 0, 0, ink)
}

// lying shows one of the rivets on its way, and what became of it.
func (h *hud) lying(p *core.Pack, i int, c core.Card) {
	now, falls, breaks := p.Age, p.Plan.Falls[i], p.Plan.Breaks[i]
	x, y := cardX(p, i), float32(rivetY)
	begins := falls - c.Turns()
	if now < begins {
		return
	}
	light := hue(c.Skill.Color)
	if now < falls { // it rolls to its place and turns on its edge, slower and slower
		const rolls = 350 * time.Millisecond
		in, left := smooth(share(now, begins, rolls)), 1-share(now, begins, c.Turns())
		turns := float64(3)
		if c.Skill.Rare() {
			turns = 6
			h.shine(x, y, 260, 240, with(gold, 0.5*pulse(3)))
		}
		turn := float32(math.Cos(2 * math.Pi * turns * math.Pow(float64(left), 1.7)))
		h.rivet(c.Skill, 320+(x-320)*in, y-34*(1-in)-10*left, turn, 1, rl.White)
		return
	}
	lies := share(now, falls, 260*time.Millisecond)
	if breaks > 0 && now >= breaks { // only its place is left
		h.rivet(c.Skill, x, y, 1, 1, rl.Color{R: 120, G: 104, B: 130, A: 110})
		h.shine(x, y, 300, 280, with(rl.White, 0.8*(1-share(now, breaks, 300*time.Millisecond))))
	} else {
		h.shine(x, y, 300, 280, with(light, 0.3+0.7*(1-lies)))
		if breaks > 0 {
			if t := share(now, falls+core.TinShake/3, breaks-falls-core.TinShake/3); t > 0 {
				x += pixel * round((1+2*t)*sin(float32(now.Seconds())*80)/1.5)
			}
		}
		h.rivet(c.Skill, x, y, 1, 1+0.12*(1-lies)*(1-lies), rl.White)
	}
	h.nameplate(p, i, c, smooth(lies))
}

// nameplate says below a rivet which skill it is, and above it whether it is new.
func (h *hud) nameplate(p *core.Pack, i int, c core.Card, alpha float32) {
	x, top := cardX(p, i), float32(200)
	settled := p.Age >= p.Plan.End
	face := with(ink, 0.86*alpha)
	if settled && i == p.Focus {
		box(x-101, top-3, 202, 44, with(rl.White, alpha))
		face = rl.Color{R: 78, G: 64, B: 92, A: 255}
	}
	box(x-98, top, 196, 38, face)
	h.text(c.Skill.Name, x, top+3, 2, 0.5, with(ivory, alpha))
	word, color := "For "+pieceNames[core.PieceFor(c.Skill)], locked
	if c.Skill.Rare() {
		word, color = "Rare, for "+pieceNames[core.PieceFor(c.Skill)], gold
	}
	if c.Parts > 0 {
		if p.Age < p.Plan.Breaks[i] {
			return
		}
		word, color = "+"+plural(c.Parts, "scrap part"), ivory
	}
	h.text(word, x, top+21, 2, 0.5, with(color, alpha))
	if c.Parts > 0 {
		return
	}
	state := core.Found
	if settled {
		state = p.State(c.Skill)
	}
	w := textWidth(states[state], 2) + 16
	box(x-98, 68, w, 24, with(ink, alpha))
	h.write(states[state], x-90, 73, 2, 0, 0, with(stateColors[state], alpha))
}

// rivet draws the head of a rivet with the picture of its skill. turn is how much
// of its face one sees: 1 all of it, 0 only the edge, -1 its back.
func (h *hud) rivet(s *core.Skill, x, y, turn, z float32, tint rl.Color) {
	front, back := rivetIron, rivetBack
	if s.Rare() {
		front, back = rivetBrass, rivetBrassBack
	}
	wide, high := max(rivetSize*pixel*z*float32(math.Abs(float64(turn))), 10), rivetSize*pixel*z
	left, top := round(x-wide/2), round(y-high/2)
	if turn < 0 {
		h.tinPart(back, left, top, wide, high, tint)
		return
	}
	h.tinPart(front, left, top, wide, high, tint)
	cells := skillIcons[s.ID]
	if len(cells) == 0 || wide < 24 {
		return
	}
	// The picture is round: every row is as wide as the circle there.
	c, inner := cells[0], wide*faceSize/rivetSize
	step := high / rivetSize
	for row := range faceSize {
		up := float64(row) - faceSize/2 + 0.5
		half := float32(math.Round(math.Sqrt(faceSize*faceSize/4 - up*up)))
		w := inner * half * 2 / faceSize
		rl.DrawTexturePro(h.skills, rl.Rectangle{X: c.x + faceSize/2 - half, Y: c.y + float32(row), Width: 2 * half, Height: 1},
			rl.Rectangle{X: left + (wide-w)/2, Y: top + (float32(row)+(rivetSize-faceSize)/2)*step, Width: w, Height: step}, rl.Vector2{}, 0, tint)
	}
}
