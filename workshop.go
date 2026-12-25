package main

import (
	"fmt"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// workshop is where gems are cut and set: the equipment on top, below it
// the gems and the material.
func (h *hud) workshop(g *core.Game, w *core.Workshop, view *scene) {
	view.drawMenu(0.3, false)
	p := &g.Profile
	h.worn(p, &p.Loadout, w.Slot, w.Buttons)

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

	box(0, 376, screenWidth, screenHeight-376, with(ink, 0.93))
	gem, step := w.Focus, w.Step()
	h.text(gem.Stone, 16, 386, 4, 0, rl.ColorLerp(hue(gem.Color), rl.White, 0.3))
	h.text(gem.Describe(w.Slot), 16, 426, 2, 0, rl.White)
	hint, c := fmt.Sprintf(core.TextInSkill, core.SkillByID(p.Loadout[w.Slot]).Name), locked
	switch step {
	case core.OpenSocket:
		hint, c = fmt.Sprintf(core.TextNeedsSocket, core.Pieces[w.Slot].Name), gold
	case core.CutGem:
		hint = fmt.Sprintf(core.TextRawFrom, gem.Place)
	}
	h.text(hint, 16, 450, 2, 0, c)

	scrap, raw := 0, 0
	switch step {
	case core.OpenSocket:
		scrap = core.SocketPrice
	case core.CutGem:
		raw = core.CutPrice
	}
	h.price(w.Buttons[w.StepButton()], scrap, raw, gem)
	h.selection(g, w.ButtonList)
}
