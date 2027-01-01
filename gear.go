package main

import (
	"fmt"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The sheet with the equipment, painted by art/gear.py: the pieces and the
// heads of the two heroes, below them
// cells for the empty socket, scrap and then the gems, cut and raw.
const (
	pieceW, pieceH = 78, 84
	pieceApart     = 80
	wornSize       = 1.4 // five of them stand side by side
	wornAt         = 103 // their middle, above the skill
	stoneCell      = 24
	stoneRow       = 84
	roughRow       = stoneRow + stoneCell
	headsAt        = 408
	headApart      = 40
	headW, headH   = 32, 30
)

// pieceNames are the kinds of equipment, in the order of core.Pieces.
var pieceNames = [...]string{"Weapon", "Gloves", "Jewelry", "Armor", "Shoes"}

// part draws a part of the sheet around x, y, z times as large.
func (h *hud) part(src rl.Rectangle, x, y, z float32, tint rl.Color) {
	w, height := src.Width*z, src.Height*z
	rl.DrawTexturePro(h.gear, src, rl.Rectangle{X: round(x - w/2), Y: round(y - height/2), Width: w, Height: height}, rl.Vector2{}, 0, tint)
}

// piece draws the equipment of a slot, from the sheet with the large ones as soon as it is there.
func (h *hud) piece(slot int, x, y, z float32) {
	if h.fineGear.ID == 0 && have("gear_fine") {
		h.fineGear = loadTexture("gear_fine", rl.FilterBilinear)
	}
	if h.fineGear.ID != 0 {
		src := rl.Rectangle{X: float32(slot * pieceApart * 2), Width: pieceW * 2, Height: pieceH * 2}
		rl.DrawTexturePro(h.fineGear, src, rl.Rectangle{X: round(x - pieceW*z/2), Y: round(y - pieceH*z/2), Width: pieceW * z, Height: pieceH * z}, rl.Vector2{}, 0, rl.White)
		return
	}
	h.part(rl.Rectangle{X: float32(slot * pieceApart), Width: pieceW, Height: pieceH}, x, y, z, rl.White)
}

func (h *hud) cell(column, row int, x, y, z float32, tint rl.Color) {
	h.part(rl.Rectangle{X: float32(column * stoneCell), Y: float32(row), Width: stoneCell, Height: stoneCell}, x, y, z, tint)
}

// head is the sign of a hero, with its middle at x, y.
func (h *hud) head(hers bool, x, y float32, tint rl.Color) {
	src := rl.Rectangle{X: headsAt, Width: headW, Height: headH}
	if hers {
		src.X += headApart
	}
	h.part(src, x, y, 1, tint)
}

// column is the place of a gem in the sheet, after the empty socket and scrap.
func column(gem *core.Gem) int {
	for i := range core.Gems {
		if gem == &core.Gems[i] {
			return i + 2
		}
	}
	return 0
}

// stone draws a cut gem or an empty socket, rough a gem that is still raw.
func (h *hud) stone(gem *core.Gem, x, y, z float32, tint rl.Color) {
	h.cell(column(gem), stoneRow, x, y, z, tint)
}

func (h *hud) rough(gem *core.Gem, x, y, z float32, tint rl.Color) {
	h.cell(column(gem), roughRow, x, y, z, tint)
}

func (h *hud) scrap(x, y, z float32, tint rl.Color) {
	h.cell(1, stoneRow, x, y, z, tint)
}

// plus says that something can be added at x, y.
func (h *hud) plus(x, y float32) {
	box(x-7, y-3, 14, 6, ink)
	box(x-3, y-7, 6, 14, ink)
	box(x-5, y-1, 10, 2, gold)
	box(x-1, y-5, 2, 10, gold)
}

// holds shows gold and scrap at the left edge, in the room that the buttons there leave.
func (h *hud) holds(p *core.Profile, smith bool) {
	number := strconv.Itoa(p.Gold)
	switch {
	case smith && p.Rarity():
		h.purseOfSmith(p)
	case !smith && p.Pours(): // one line between two buttons, the lists of skills and gems show the scrap
		left := 38 - (24+textWidth(number, 2))/2
		h.mark("coin", left+10, 178, 1.5, solid, gold)
		h.text(number, left+24, 158, 2, 0, ivory)
	case !smith && p.Presetting(): // below the button for the loadouts
		h.mark("coin", 38, 178, 2, solid, gold)
		h.text(number, 38, 181, 2, 0.5, ivory)
		h.scrap(38, 220, 1.5, rl.White)
		h.text(strconv.Itoa(p.Scrap), 38, 240, 2, 0.5, ivory)
	default:
		h.mark("coin", 38, 126, 3, solid, gold)
		h.text(number, 38, 132, 2, 0.5, ivory)
		h.text("Gold", 38, 150, 2, 0.5, locked)
		h.scrap(38, 198, pixel, rl.White)
		h.text(strconv.Itoa(p.Scrap), 38, 224, 2, 0.5, ivory)
		h.text("Scrap", 38, 242, 2, 0.5, locked)
	}
}

// worn shows the five pieces side by side, each with its skill and its gem.
func (h *hud) worn(view *scene, p *core.Profile, l *core.Loadout, chosen int, buttons []core.Button, raise *core.Raising, smith bool) {
	h.leave(0.9)
	h.holds(p, smith)
	for i, id := range l {
		a := buttons[i].Area
		x, y, w, height := float32(a.X)+2, float32(a.Y), float32(a.W)-4, float32(a.H)
		mid := x + w/2
		if i == chosen {
			box(x, y, w, height, rl.White)
			box(x+3, y+3, w-6, height-6, rl.Color{R: 78, G: 64, B: 92, A: 255})
		} else {
			box(x, y, w, height, with(ink, 0.45))
		}
		name := mid
		if h.keys && (i > 0 || buttons[i].Area == buttons[chosen].Area) { // its key stands in the corner
			name -= 14
		}
		h.text(pieceNames[i], name, y+10, 2, 0.5, ivory)
		if p.NewSkill(i) || smith && p.NewUpgrade(i) {
			h.text(core.TextNew, mid, y+30, 2, 0.5, gold)
		} else if i == 0 {
			h.text(core.TextAuto, mid, y+30, 2, 0.5, gold)
		}
		h.piece(i, mid, y+wornAt, wornSize)
		if raise != nil && raise.Slot == i {
			defer h.hammered(raise, p.Tier(i), mid, y+wornAt)
		} else {
			tierFrame(framedPiece(mid, y+wornAt), p.Tier(i), 1)
		}
		at := mid
		if p.Together() && i > 0 { // the basic attack belongs to both
			view.drawHead(core.Pieces[i].Hers, x+26, y+height-26, rl.White)
			at += 22
		}
		s := p.Upgraded(core.SkillByID(id))
		h.framed(s, 0, at, y+196, 48, 2, hue(s.Color), rl.White)
		all := costs(s)
		if all[0].sign == "" { // its crystal sits on the picture, as in a fight
			c := force
			if s.Energy() > 0 {
				c = gain
			}
			diamond(at-22, y+176, 15, ink)
			diamond(at-22, y+176, 13, c)
			h.text(all[0].text, at-22, y+169, 2, 0.5, rl.White)
			all = all[1:]
		}
		h.costs(all, mid, y+237, 0.5, ivory)
		if gem := p.GemIn(i); gem != nil || p.HasGems() {
			h.stone(gem, at+22, y+176, 1, rl.White) // or the empty socket
		}
		if p.GemFits(i) {
			h.plus(at+22, y+176)
		}
	}
}

// equipment shows what the hero wears and what the chosen piece does.
func (h *hud) equipment(g *core.Game, e *core.Equipment, view *scene) {
	view.drawMenu(0.3, nil)
	p := &g.Profile
	h.worn(view, p, e.Loadout(), e.Slot, e.Buttons, e.Raise, e.Smith)

	piece, s := core.Pieces[e.Slot], p.View(core.SkillByID(e.Loadout()[e.Slot]))
	box(0, 262, screenWidth, screenHeight-262, with(ink, 0.9))
	h.text(piece.Name, 16, 267, 4, 0, ivory)
	trait := piece.Describe(p.Level(e.Slot), p.Tier(e.Slot))
	if e.Raise != nil {
		trait = fmt.Sprintf(piece.Text, e.Raise.Value())
	}
	h.text(trait, 16, 309, 2, 0, gold)
	if x := 16 + textWidth(piece.Name, 4) + 22 + float32(len(core.Improvements))*18; p.Tier(e.Slot) > 0 && e.Raise == nil {
		h.text(p.TierName(e.Slot), x, 274, 2, 0, iron[4])
	}
	for i := range core.Improvements { // how good the piece is
		x, c := 16+textWidth(piece.Name, 4)+22+float32(i)*18, veiled
		if i < p.Level(e.Slot) {
			c = gold
		}
		diamond(x, 281, 9, ink)
		diamond(x, 281, 7, c)
	}
	if e.Smith {
		next := core.TextBest
		if _, ok := p.ImprovePrice(e.Slot); ok {
			level, tier := p.Level(e.Slot)+1, p.Tier(e.Slot)
			if p.Raises(e.Slot) {
				level, tier = level-1, tier+1
			}
			next = fmt.Sprintf(core.TextNextLevel, piece.Describe(level, tier))
		}
		h.text(next, 16, 329, 2, 0, good)
	}
	h.about(s, p, e.Slot, e.Smith)
	for i, b := range e.Buttons[e.Skills : len(e.Buttons)-2] {
		if b.Label == core.TextImprove || b.Label == core.TextRaise {
			h.improve(p, e.Slot, b)
			continue
		}
		if b.Label == core.TextLoadouts {
			mid := float32(b.Area.X + b.Area.W/2)
			h.mark("hook", mid, float32(b.Area.Y)+46, 3, solid, ivory)
			h.text(b.Label, mid, float32(b.Area.Y)+50, 1.8, 0.5, ivory)
			continue
		}
		if b.Label == core.TextPocket {
			h.pocketButton(b, p.Riding(), view)
			continue
		}
		if b.Label == core.TextMould {
			mid := float32(b.Area.X + b.Area.W/2)
			mouldSign(mid, float32(b.Area.Y)+28)
			h.text(b.Label, mid, float32(b.Area.Y)+52, 1.8, 0.5, ivory)
			continue
		}
		if i > 0 {
			a := b.Area
			edge := locked
			if b.Label == core.TextAddGem && p.GemFits(e.Slot) {
				edge = gold
			}
			box(float32(a.X)-2, float32(a.Y)+4, float32(a.W)+4, float32(a.H)-8, edge)
			box(float32(a.X), float32(a.Y)+6, float32(a.W), float32(a.H)-12, ink)
		}
		h.action(b.Label, b.Area, i == 0)
	}
	if e.Selected == e.Slot { // it has a frame of its own, and corners would hide its numbers
		h.keySigns(e.ButtonList)
		return
	}
	h.selection(e.ButtonList)
}

// The words about the skill of a piece stand between its trait and the edge of the screen,
// beside the buttons.
const (
	aboutTop  = 378 // the first line, below the name of the skill
	aboutRise = 26  // so far it moves up if there is much to say
	aboutFoot = 482
	aboutWide = 366
)

// aboutLine is one of the things there are to say.
type aboutLine struct {
	text  string
	color rl.Color
}

// aboutLines are what there is to say about s, and how high all of it is.
func aboutLines(s *core.Skill) (all []aboutLine, height float32) {
	light := rl.ColorLerp(hue(s.Color), rl.White, 0.3)
	all = []aboutLine{{s.Text, rl.White}}
	if k := linkOf(s); k != nil {
		all = append(all, aboutLine{fmt.Sprintf(core.TextLink, k.Text), light})
	}
	if s.Passive != nil {
		all = append(all, aboutLine{s.Passive.Text, light})
	}
	if text := leaves(s); text != "" {
		all = append(all, aboutLine{text, light})
	}
	for _, l := range all {
		height += float32(len(lines(l.text, 2, aboutWide)))*20 + 3
	}
	return all, height
}

// about says what the skill of a piece does, and then its gem if there is room. At the smith
// the next level of the piece stands above, so nothing moves up and the end is left out.
func (h *hud) about(s *core.Skill, p *core.Profile, slot int, smith bool) {
	const gemHigh = 24
	all, height := aboutLines(s)
	gem := p.GemIn(slot)
	socket := gem != nil || p.HasGems() || p.ForSale() != nil
	rise := float32(aboutRise)
	if smith {
		rise = 0
	}
	if socket && aboutTop-rise+height+gemHigh > aboutFoot {
		socket = false
	} else if socket {
		height += gemHigh
	}
	y := min(aboutTop, max(aboutFoot-height, aboutTop-rise))
	h.framed(s, 0, 42, y+2, 48, 2, hue(s.Color), rl.White)
	h.infoSign(20, y+26, 11)
	h.text(s.Name, 80, y-27, 3, 0, rl.ColorLerp(hue(s.Color), rl.White, 0.3))
	for _, l := range all {
		if y+float32(len(lines(l.text, 2, aboutWide)))*20 > aboutFoot {
			return
		}
		y = h.paragraph(l.text, 80, y, 2, 0, aboutWide, l.color) + 3
	}
	if !socket {
		return
	}
	text, c := core.TextNoGem, locked
	switch {
	case gem != nil:
		text, c = gem.Describe(slot), rl.ColorLerp(hue(gem.Color), rl.White, 0.3)
	case p.ForSale() != nil:
		text = p.Where(core.TextStoneWaits)
	case p.GemFits(slot) && smith:
		text, c = core.TextGemFits, gold
	case p.GemFits(slot):
		text, c = p.Where(core.TextSmithGems), gold
	}
	y = max(y+1, min(412, aboutFoot-gemHigh))
	h.stone(gem, 42, max(y+12, 424), 1, rl.White)
	h.paragraph(text, 80, y, 2, 0, aboutWide, c)
}

// improve is the button of the smith with the price of the next level.
func (h *hud) improve(p *core.Profile, slot int, b core.Button) {
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y)+6, float32(b.Area.W), float32(b.Area.H)-10
	face, c, tint := ivory, ink, rl.White
	if b.Disabled {
		face, c, tint = shut, locked, rl.Color{R: 150, G: 144, B: 160, A: 255}
	}
	box(x, y, w, height, face)
	price, ok := p.ImprovePrice(slot)
	if !ok {
		h.write(b.Label, x+w/2, y+height/2-10, 3, 0.5, 0, c)
		return
	}
	h.write(b.Label, x+w/2, y+9, 3, 0.5, 0, c)
	if price.Crumbs > 0 {
		h.tierPrice(p, price, x, y+50, c, tint)
		return
	}
	h.stampMark("coin", x+34, y+50, 2, c)
	h.write(strconv.Itoa(price.Gold), x+50, y+43, 2, 0, 0, c)
	h.scrap(x+112, y+50, 1, tint)
	h.write(strconv.Itoa(price.Scrap), x+130, y+43, 2, 0, 0, c)
}

// price is a button in words with what it costs below: scrap, and maybe raw
// stones of a gem.
func (h *hud) price(b core.Button, scrap, raw int, gem *core.Gem) {
	x, y := float32(b.Area.X)+float32(b.Area.W)/2, float32(b.Area.Y)
	face, color, tint := ivory, ink, rl.White
	if b.Disabled {
		face, color, tint = shut, locked, rl.Color{R: 150, G: 144, B: 160, A: 255}
	}
	box(x-90, y+6, 180, float32(b.Area.H)-12, face)
	if scrap == 0 && raw == 0 {
		h.write(b.Label, x, y+float32(b.Area.H)/2-10, 3, 0.5, 0, color)
		return
	}
	h.write(b.Label, x, y+20, 3, 0.5, 0, color)
	at := x - 20
	if scrap > 0 && raw > 0 {
		at -= 34
	}
	if scrap > 0 {
		h.scrap(at, y+66, 1, tint)
		h.write(strconv.Itoa(scrap), at+20, y+56, 3, 0, 0, color)
		at += 68
	}
	if raw > 0 {
		h.rough(gem, at, y+66, 1, tint)
		h.write(strconv.Itoa(raw), at+20, y+56, 3, 0, 0, color)
	}
}
