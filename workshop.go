package main

import (
	"fmt"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The sheet with the rings, painted by art/rings.py. A row of rings has a
// column for each gem and then these.
const (
	ringW, ringH = 80, 84
	ringHole     = 36 // from the top to the middle of the hole
	ringEmpty    = 4  // a socket without a gem
	ringPlain    = 5  // no socket yet
	ringEdge     = 6  // the white line around the chosen one
	stoneCell    = 24
)

// piece draws a part of the sheet around x, y, z times as large.
func (h *hud) piece(src rl.Rectangle, x, y, z float32, tint rl.Color) {
	w, height := src.Width*z, src.Height*z
	rl.DrawTexturePro(h.rings, src, rl.Rectangle{X: round(x - w/2), Y: round(y - height/2), Width: w, Height: height}, rl.Vector2{}, 0, tint)
}

// column is the place of a gem in the sheet.
func column(gem *core.Gem) int {
	for i := range core.Gems {
		if gem == &core.Gems[i] {
			return i
		}
	}
	return ringEmpty
}

// stone draws a cut gem, rough one that is still raw.
func (h *hud) stone(gem *core.Gem, x, y, z float32, tint rl.Color) {
	h.piece(rl.Rectangle{X: 344 + float32(column(gem))*stoneCell, Y: 168, Width: stoneCell, Height: stoneCell}, x, y, z, tint)
}

func (h *hud) rough(gem *core.Gem, x, y, z float32, tint rl.Color) {
	h.piece(rl.Rectangle{X: 344 + float32(column(gem))*stoneCell, Y: 192, Width: stoneCell, Height: stoneCell}, x, y, z, tint)
}

func (h *hud) scrap(x, y, z float32, tint rl.Color) {
	h.piece(rl.Rectangle{X: 440, Y: 168, Width: stoneCell, Height: stoneCell}, x, y, z, tint)
}

// ringed draws a skill as a ring with the middle of its hole at x, y.
func (h *hud) ringed(p *core.Profile, s *core.Skill, slot int, x, y float32, chosen bool) {
	// The picture is round: every line of it is as wide as the circle there.
	const r = skillCell / 2
	c := cell{}
	if cells := skillIcons[s.ID]; len(cells) > 0 {
		c = cells[0]
	}
	rl.DrawCircle(int32(x), int32(y), r*pixel+2, ink)
	for line := range skillCell {
		v := float32(line) + 0.5 - r
		half := round(sqrt(r*r - v*v))
		rl.DrawTexturePro(h.skills, rl.Rectangle{X: c.x + r - half, Y: c.y + float32(line), Width: 2 * half, Height: 1},
			rl.Rectangle{X: x - half*pixel, Y: y + float32(line-r)*pixel, Width: 2 * half * pixel, Height: pixel}, rl.Vector2{}, 0, rl.White)
	}

	col, row := ringPlain, 1
	if p.Open(s.ID) {
		col = column(p.GemIn(s.ID))
	}
	if slot == 0 {
		row = 0
	}
	part := func(col int) {
		h.piece(rl.Rectangle{X: float32(col * ringW), Y: float32(row * ringH), Width: ringW, Height: ringH}, x, y+(ringH/2-ringHole)*pixel, pixel, rl.White)
	}
	part(col)
	if chosen {
		part(ringEdge)
	}
}

// workshop is where gems are cut and set: the skills hang on a chain, below
// them lie the gems and the material.
func (h *hud) workshop(g *core.Game, w *core.Workshop, view *scene) {
	const up = 44 // so much of the chain hangs higher than it was painted
	view.drawMenu(0.3, false)
	p := &g.Profile
	h.piece(rl.Rectangle{X: 0, Y: 168, Width: 320, Height: 27}, 320, 77-up, pixel, rl.White)
	h.mark("door", 30, 66, 2, solid, with(ivory, 0.9)) // below the chain
	for i, id := range p.Loadout {
		a := w.Buttons[i].Area
		x := float32(a.X) + float32(a.W)/2
		u := (x - 320) / 320
		y := 62 + 26*(1-u*u) - up
		h.piece(rl.Rectangle{X: 320, Y: 168, Width: 20, Height: 39}, x, y+32, pixel, rl.White)
		s := core.SkillByID(id)
		if i == w.Slot {
			h.shine(x, y+118, 260, 260, with(hue(s.Color), 0.6))
		}
		h.ringed(p, s, i, x, y+118, i == w.Slot)
	}

	box(0, 254, screenWidth, 122, with(ink, 0.6))
	for i := range core.Gems {
		gem, a := &core.Gems[i], w.Buttons[core.FirstGem+i].Area
		x, y := float32(a.X), float32(a.Y)
		mid := x + float32(a.W)/2
		if gem == w.Focus {
			box(x+4, y+4, float32(a.W)-8, float32(a.H)-8, with(ivory, 0.22))
		}
		spare, tint := p.Spare(gem), rl.White
		if spare == 0 {
			tint = rl.Color{R: 104, G: 98, B: 118, A: 255}
		}
		h.stone(gem, mid-22, y+36, pixel, tint)
		h.text(strconv.Itoa(spare), mid+12, y+26, 3, 0, ivory)
		h.rough(gem, mid-22, y+70, 1, rl.White)
		h.text(fmt.Sprintf("%d/%d", p.Raw[gem.ID], core.CutPrice), mid-4, y+66, 2, 0, ivory)
		h.text(gem.Stone, mid, y+92, 2, 0.5, ivory)
	}
	h.scrap(584, 296, pixel, rl.White)
	h.text(strconv.Itoa(p.Scrap), 584, 322, 3, 0.5, ivory)
	h.text(core.TextScrap, 584, 350, 2, 0.5, ivory)

	box(0, 376, screenWidth, screenHeight-376, with(ink, 0.93))
	s, gem, step := w.Skill(), w.Focus, w.Step()
	h.text(gem.Stone, 16, 386, 4, 0, rl.ColorLerp(hue(gem.Color), rl.White, 0.3))
	h.text(gem.Describe(w.Slot), 16, 426, 2, 0, rl.White)
	hint, c := fmt.Sprintf(core.TextInSkill, s.Name), locked
	switch step {
	case core.OpenSocket:
		hint, c = fmt.Sprintf(core.TextNeedsSocket, s.Name), gold
	case core.CutGem:
		hint = fmt.Sprintf(core.TextRawFrom, gem.Place)
	}
	h.text(hint, 16, 450, 2, 0, c)

	b := w.Buttons[w.StepButton()]
	x, y := float32(b.Area.X)+float32(b.Area.W)/2, float32(b.Area.Y)
	color, tint := ink, rl.White
	if b.Disabled {
		box(x-81, y+8, 162, 80, rl.Color{R: 52, G: 44, B: 64, A: 255})
		color, tint = locked, rl.Color{R: 150, G: 144, B: 160, A: 255}
	} else {
		box(x-81, y+8, 162, 80, ivory)
	}
	if step == core.SetGem || step == core.RemoveGem {
		h.write(b.Label, x, y+36, 3, 0.5, 0, color)
	} else {
		h.write(b.Label, x, y+20, 3, 0.5, 0, color)
		price := core.SocketPrice
		if step == core.CutGem {
			price = core.CutPrice
			h.rough(gem, x-16, y+66, 1, tint)
		} else {
			h.scrap(x-16, y+66, 1, tint)
		}
		h.write(strconv.Itoa(price), x+4, y+56, 3, 0, 0, color)
	}
	h.selection(g, w.ButtonList)
}
