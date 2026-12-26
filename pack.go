package main

import (
	"fmt"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// pack shows a booster pack: closed, or with its skills coming out one after
// the other.
func (h *hud) pack(g *core.Game, p *core.Pack, view *scene) {
	view.drawMenu(0.3, nil)
	set := p.Set
	color := hue(set.Color)
	if !p.Open {
		h.text(core.TextPack, 320, 24, 5, 0.5, rl.White)
		h.text(set.Place, 320, 70, 3, 0.5, rl.ColorLerp(color, rl.White, 0.3))
		h.shine(320, 250, 460, 520, with(color, 0.5+0.3*pulse(0.7)))
		h.mark("booster", 320, 250+27*9/2+4*pulse(0.7), 9, solid, color)
		h.action(p.Buttons[0].Label, core.Rect{X: 190, Y: 392, W: 260, H: 88}, true)
		return
	}

	gem := core.GemOf(set.ID)
	if len(p.Cards) == 0 {
		in := smooth(float32(p.Age) / float32(350*time.Millisecond))
		h.text(core.TextMaterial, 320, 18, 5, 0.5, rl.White)
		h.shine(320, 210, 460, 420, with(color, 0.8*(1-in)+0.3))
		y := 180 + (1-in)*60
		h.scrap(210, y, 5, rl.White)
		h.text(fmt.Sprintf("+%d scrap", p.Scrap), 210, y+64, 3, 0.5, ivory)
		h.rough(gem, 430, y, 5, rl.White)
		h.text("+"+plural(p.Raw, "shard"), 430, y+64, 3, 0.5, ivory)
		h.text(core.TextMaterialFor, 320, 326, 2, 0.5, ivory)
		if b := p.Buttons[0]; !b.Disabled {
			h.action(b.Label, b.Area, true)
		}
		h.selection(p.ButtonList)
		return
	}

	h.text(core.TextInPack, 16, 12, 4, 0, rl.White)
	h.scrap(28, 57, 1, rl.White)
	scrap := fmt.Sprintf("+%d scrap", p.Scrap+p.PartsScrap)
	h.text(scrap, 46, 49, 2, 0, ivory)
	x := 46 + textWidth(scrap, 2) + 26
	h.rough(gem, x, 57, 1, rl.White)
	shards := "+" + plural(p.Raw, "shard")
	h.text(shards, x+18, 49, 2, 0, ivory)
	if p.PartsNow != p.PartsBefore || p.PartsScrap > 0 {
		h.text(fmt.Sprintf(core.TextParts, p.PartsNow, core.PartsPerScrap), x+18+textWidth(shards, 2)+20, 49, 2, 0, amber)
	}

	// The skills come out one after the other.
	const apart = 200 * time.Millisecond
	for i, c := range p.Cards {
		in := smooth(float32(p.Age-time.Duration(i)*apart) / float32(350*time.Millisecond))
		if in <= 0 {
			continue
		}
		a := p.Buttons[i].Area
		a.Y += int32((1 - in) * 60)
		h.shine(float32(a.X+a.W/2), float32(a.Y+a.H/2), 400, 420, with(hue(c.Color), 0.8*(1-in)+0.25))
		h.card(c, p.State(c.Skill), a, i == p.Focus)
	}
	s := p.Cards[p.Focus].Skill
	h.describe(&g.Profile, s, p.State(s), true)
	h.equipSkill(p.ButtonList, &g.Profile.Loadout, s, p.State(s))
	if p.State(s) == core.InUse {
		h.text(fmt.Sprintf(core.TextInPiece, core.Pieces[core.PieceFor(s)].Name), 16, 456, 2, 0, gold)
	}
	if b := p.Buttons[len(p.Cards)]; !b.Disabled {
		x, y, w, height := float32(b.Area.X), float32(b.Area.Y)+8, float32(b.Area.W)-8, float32(b.Area.H)-16
		box(x, y, w, height, ivory)
		h.write(b.Label, x+w/2, y+18, 3, 0.5, 0, ink)
	}
	h.selection(p.ButtonList)
}

// card shows a skill, new or double, and the piece of equipment that it is for.
func (h *hud) card(s core.Card, state core.Known, a core.Rect, chosen bool) {
	x, y := h.slab(a, chosen)
	mid := x + float32(a.W)/2
	h.framed(s.Skill, 0, mid, y+66, 96, 2, hue(s.Color), rl.White)
	if s.Rare() {
		h.mark("star", mid-76, y+34, 2, solid, gold)
	}
	h.text(s.Name, mid, y+128, 2, 0.5, ivory)
	h.text("For "+pieceNames[core.PieceFor(s.Skill)], mid, y+152, 2, 0.5, locked)
	word, color := states[state], stateColors[state]
	if s.Parts > 0 {
		word, color = fmt.Sprintf(core.TextDouble, s.Parts), amber
	}
	h.text(word, mid, y+178, 2, 0.5, color)
}

// action is a button in words, a light one for the usual next step.
func (h *hud) action(label string, a core.Rect, usual bool) {
	x, y, w, height := float32(a.X), float32(a.Y)+6, float32(a.W), float32(a.H)-12
	z, face, c, edge := float32(4), with(ink, 0.8), ivory, float32(2)
	if usual {
		face, c, edge = ivory, ink, 0
	}
	box(x, y, w, height, face)
	rows := lines(label, z, w-16)
	if len(rows) > 1 || textWidth(label, z) > w-16 {
		z = 3
	}
	at := y + height/2 - (float32(len(rows))*9-2)*z/2
	for _, row := range rows {
		h.write(row, x+w/2, at, z, 0.5, edge, c)
		at += 9 * z
	}
}

// steps shows how far the task of the scouts in a is, with its middle at x. now
// makes the last step stand out, because it was just done.
func (h *hud) steps(done int, x, y, size, alpha float32, now bool) {
	gap := size + 8
	left := x - gap*float32(core.ScoutSteps-1)/2 - size/2
	for i := range core.ScoutSteps {
		at, c := left+float32(i)*gap, rl.Color{R: 72, G: 64, B: 84, A: 255}
		if i < done {
			c = amber
		}
		if now && i == done-1 {
			c = rl.ColorLerp(amber, rl.White, pulse(1.5))
		}
		box(at-2, y-2, size+4, size+4, with(ink, alpha))
		box(at, y, size, size, with(c, alpha))
	}
}
