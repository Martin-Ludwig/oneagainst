package main

import (
	"fmt"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// galleyTown is the village as long as its people live on board.
const galleyTown = "village_aboard"

// boxTown is the box that is their shop as long as they are locked in.
const boxTown = "village_box"

// villageBack is the village itself, as bright as dim says. The people stand below
// its picture in the same file.
func (h *hud) villageBack(p *core.Profile, s *core.Spot, view *scene, dim float32) {
	view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	name, aboard := townOf(s), p.Aboard()
	switch {
	case aboard:
		name = galleyTown
	case p.Locked():
		name = boxTown
	}
	t, ok := h.still(name)
	if !ok {
		view.drawMenu(0.3*dim, nil)
		if coming([]string{name}) {
			view.dots(320, 200, 1)
		}
		return
	}
	rl.DrawTexturePro(t, rl.Rectangle{Width: screenWidth / pixel, Height: screenHeight / pixel}, rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
	now := float32(view.now.Seconds())
	sparks := 7 // out of the furnace
	if name != townOf(s) {
		sparks = 0
	} else {
		h.shine(584, 270, 150, 120, with(rl.Color{R: 255, G: 140, B: 60, A: 255}, 0.25+0.2*pulse(1.7)*pulse(0.6)))
	}
	for k := range sparks {
		age := mod(now*0.5+float32(k)/7, 1)
		x, y := 584+14*float32(k%3-1)-26*age, 262-90*age
		box(round(x/2)*2, round(y/2)*2, 2, 2, with(gold, 1-age))
	}
	for i, x := range personAt {
		h.person(t, i, x, view.now)
	}
	if dim < 1 {
		box(0, 0, screenWidth, screenHeight, with(ink, 1-dim))
	}
}

// person draws one of the people. They breathe: the upper half sinks a pixel.
func (h *hud) person(t rl.Texture2D, i int, x float32, now time.Duration) {
	const legs = 30 // rows that stand still
	sink := float32(0)
	if int(now/(450*time.Millisecond)+time.Duration(i))%3 == 0 {
		sink = pixel
	}
	left, top := x-personW, float32(personFeet)-(personH-5)*pixel
	at := float32(i * personW)
	rl.DrawTexturePro(t, rl.Rectangle{X: at, Y: screenHeight/pixel + personH - legs, Width: personW, Height: legs},
		rl.Rectangle{X: left, Y: top + (personH-legs)*pixel, Width: personW * pixel, Height: legs * pixel}, rl.Vector2{}, 0, rl.White)
	rl.DrawTexturePro(t, rl.Rectangle{X: at, Y: screenHeight / pixel, Width: personW, Height: personH - legs},
		rl.Rectangle{X: left, Y: top + sink, Width: personW * pixel, Height: (personH - legs) * pixel}, rl.Vector2{}, 0, rl.White)
}

// village shows the place with a sign for everybody one can go to.
func (h *hud) village(g *core.Game, v *core.Village, view *scene) {
	h.villageBack(&g.Profile, v.Spot, view, 1)
	rl.DrawRectangleGradientV(0, 0, screenWidth, 110, with(ink, 0.8), with(ink, 0))
	h.leave(0.9)
	name, room := v.Spot.Title(), h.explained(g.Profile)-94
	switch {
	case g.Profile.Aboard():
		name = core.TextAboard
	case g.Profile.Locked():
		name = core.TextFallenBox
	}
	if textWidth(name, 4) > room { // a rich player
		h.text(name, 84, 28, 3, 0, ivory)
	} else {
		h.text(name, 84, 24, 4, 0, ivory)
	}
	if !v.Talk.Speaking() {
		h.paragraph(v.Line, 320, 66, 2, 0.5, 600, ivory)
	}
	done := g.Profile.QuestsDone()
	fits := g.Profile.RoomForGem() >= 0
	for i, note := range [...]string{"Supplies and material", "Help people", "Better equipment"} {
		b := v.Buttons[i]
		x, w := float32(b.Area.X)+2, float32(b.Area.W)-4
		mid, usual := x+w/2, i == 1
		color, small := ivory, locked
		if usual {
			h.shine(mid, 420, 300, 170, with(amber, 0.25+0.15*pulse(0.5)))
			box(x, 372, w, 100, ivory)
			color, small = ink, ink
		} else {
			h.plate(core.Rect{X: int32(x), Y: 368, W: int32(w), H: 108})
		}
		h.write(b.Label, mid, 384, 4, 0.5, 0, color)
		if usual && done > 0 {
			note = fmt.Sprintf("%d done", done)
		}
		gem := i == 2 && fits
		if gem {
			note, small = core.TextGemFits, gold
		}
		y := float32(428)
		for _, line := range lines(note, 2, w-20) {
			h.write(line, mid, y, 2, 0.5, 0, small)
			y += 20
		}
		if usual && done > 0 || gem {
			h.ready(x+w-12, 376)
		}
	}
	for i, b := range v.Buttons[:3] { // the key stands on the sign, not in the sky
		if h.keys && i == v.Selected {
			h.corners(core.Rect{X: b.Area.X - 2, Y: 366, W: b.Area.W + 4, H: 112})
			h.key("A", float32(b.Area.X+b.Area.W)-22, 392)
		}
	}
	if v.Selected >= 3 {
		h.frame(v.ButtonList)
	}
	h.chat(&v.Talk)
}

// ready is a small star around x, y: a reward waits.
func (h *hud) ready(x, y float32) {
	r := 12 + round(2*pulse(0.8))
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, r+2, ink)
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, r, amber)
	h.stampMark("star", x+1, y+1, 1, ink)
}

// good draws what the trader sells around x, y.
func (h *hud) good(good *core.Good, x, y float32) {
	switch {
	case good.Cut:
		h.stone(good.Gem, x, y, pixel, rl.White)
	case good.Gem != nil:
		h.rough(good.Gem, x, y, pixel, rl.White)
	case good.Scrap:
		h.scrap(x, y, pixel, rl.White)
	default:
		h.mark("pack", x, y+16, 2, solid, amber)
	}
}

// shop is what the trader sells.
func (h *hud) shop(g *core.Game, s *core.Shop, view *scene) {
	h.villageBack(&g.Profile, g.Village(), view, 0.35)
	h.leave(0.9)
	h.text(core.TextTrader, 84, 24, 4, 0, ivory)
	h.purse(g.Profile)
	for i := range s.Goods {
		good := &s.Goods[i]
		a := s.Buttons[i].Area
		x, y := h.slab(a, i == s.Focus)
		mid := x + float32(a.W)/2
		if a.H > 100 { // there is room to show it off
			h.good(good, mid, y+58)
			price := strconv.Itoa(good.Price)
			left := mid - (textWidth(price, 3)+30)/2
			if good.Cut {
				h.mark("ribbon", left+8, y+123, 2, solid, favour)
			} else {
				h.mark("coin", left+10, y+121, 2, solid, gold)
			}
			h.text(price, left+30, y+100, 3, 0, ivory)
			h.text(good.Name, mid, y+154, 3, 0.5, ivory)
			continue
		}
		h.good(good, x+38, y+34)
		if good.Cut {
			h.mark("ribbon", x+82, y+43, 1, solid, favour)
		} else {
			h.mark("coin", x+84, y+42, 1, solid, gold)
		}
		h.text(strconv.Itoa(good.Price), x+96, y+27, 2, 0, ivory)
		h.text(good.Name, mid, y+72, 2, 0.5, ivory)
	}

	good := &s.Goods[s.Focus]
	h.panel()
	light := ivory
	if good.Gem != nil {
		light = rl.ColorLerp(hue(good.Gem.Color), rl.White, 0.3)
	}
	h.text(good.Name, 16, 306, 4, 0, light)
	y := h.paragraph(good.Text, 16, 350, 2, 0, 420, rl.White)
	if good.Gem != nil {
		y = h.paragraph(good.Gem.Describe(0)+" in the weapon", 16, y+4, 2, 0, 420, locked)
		y = h.paragraph(good.Gem.Talk, 16, y+4, 2, 0, 420, ivory)
	}
	h.text(fmt.Sprintf(core.TextHave, s.Have(good)), 16, y+8, 2, 0, gold)
	for _, b := range s.Buttons[len(s.Goods) : len(s.Buttons)-1] {
		switch {
		case b.Key == core.KeyL:
			h.mark("door", float32(b.Area.X+b.Area.W/2), 40, 3, solid, ivory)
		case b.Key == core.KeyR:
			h.mark("onward", float32(b.Area.X+b.Area.W/2), 40, 3, solid, ivory)
		case b.Label == core.TextSell:
			h.trade(b, "coin", core.ScrapSale, false)
		case good.Cut:
			h.trade(b, "ribbon", good.Price, true)
		default:
			h.trade(b, "coin", good.Price, true)
		}
	}
	h.selection(s.ButtonList)
}

// trade is a button in words with a price in gold or favours, bright if it is the usual one.
func (h *hud) trade(b core.Button, sign string, price int, usual bool) {
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y)+6, float32(b.Area.W), float32(b.Area.H)-12
	face, c := ivory, ink
	if !usual {
		face, c = ink, ivory
		box(x-2, y-2, w+4, height+4, locked)
	}
	if b.Disabled {
		face, c = shut, locked
	}
	box(x, y, w, height, face)
	h.write(b.Label, x+w/2, y+14, 3, 0.5, 0, c)
	text := strconv.Itoa(price)
	at := x + w/2 - (textWidth(text, 3)+32)/2
	h.stampMark(sign, at+11, y+58, 2, c)
	h.write(text, at+32, y+48, 3, 0, 0, c)
}

// quests is the board with what people ask for. In a town with a host theirs comes first,
// and then all five rows are lower.
func (h *hud) quests(g *core.Game, b *core.QuestBoard, view *scene) {
	if b.World == nil {
		h.villageBack(&g.Profile, g.Village(), view, 0.35)
	} else {
		h.townBack(b.World.HostTown(), view, 0.35)
	}
	h.leave(0.9)
	h.text(core.TextQuests, 84, 12, 4, 0, ivory)
	h.fitted(g.Profile.Today(), 84, 48, 2, h.explained(g.Profile)-96, amber)
	for i := range b.Rows {
		row, a := &b.Rows[i], b.Buttons[i].Area
		x, y, w, height := float32(a.X), float32(a.Y), float32(a.W), float32(a.H)
		h.request(g, &row.Errand, row.Host, x, y, w, height)
	}
	h.selection(b.ButtonList)
	h.chat(&b.Talk)
}

// request is the card with what somebody asks for and how far it is.
func (h *hud) request(g *core.Game, e *core.Errand, host bool, x, y, w, height float32) {
	q, done := e.Quest(), e.Done()
	tight := height < 120
	face, title, quiet := with(ink, 0.8), ivory, locked
	if done {
		face, title, quiet = ivory, ink, rl.Color{R: 92, G: 78, B: 100, A: 255}
	}
	box(x, y, w, height, face)
	if host {
		box(x, y, 6, height, gold)
	}
	at := [...]float32{y + 14, y + 40, y + 88} // the lines on the card
	if tight {
		at = [...]float32{y + 9, y + 30, y + 64}
	}
	if height < 90 {
		at = [...]float32{y + 5, y + 23, y + 52}
	}
	who, room := q.Who+": "+q.Line, titleRoom(q)
	h.write(who, x+16, at[0], fitting(who, 2, cardWide), 0, 0, quiet)
	z := fitting(q.Text, 3, room)
	h.write(q.Text, x+16, at[1]+(3-z)*3.5, z, 0, 0, title)
	if done {
		h.write(core.TextReward, x+16, at[2], 3, 0, 0, ink)
	} else { // how far it is
		const wide = 170
		box(x+16, at[2]-3, wide, 24, veiled)
		box(x+18, at[2]-1, wide-4, 20, ink)
		box(x+18, at[2]-1, round((wide-4)*float32(e.Have)/float32(q.Need)), 20, amber)
		h.text(fmt.Sprintf("%d/%d", e.Have, q.Need), x+16+wide+14, at[2]+2, 2, 0, ivory)
	}
	tale := gold
	if done {
		tale = quiet
	}
	h.talePart(q, x+w-16, at[1]+5, tale)
	h.reward(g, q, x+w-16, at[2]+9, title)
}

// townBack is the picture of a town without people to go to.
func (h *hud) townBack(s *core.Spot, view *scene, dim float32) {
	t, ok := h.still(townOf(s))
	if !ok {
		view.drawMenu(0.3*dim, nil)
		return
	}
	rl.DrawTexturePro(t, rl.Rectangle{Width: screenWidth / pixel, Height: screenHeight / pixel}, rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
	box(0, 0, screenWidth, screenHeight, with(ink, 1-dim))
}

// cardWide is the room for words on the card of a quest.
const cardWide = 592

// fitting is the size z, or a bit less if s is wider than there is room.
func fitting(s string, z, width float32) float32 {
	return min(z, z*width/textWidth(s, z))
}

// titleRoom is what is left for the text of a quest beside partText.
func titleRoom(q *core.Quest) float32 {
	if text := partText(q); text != "" {
		return cardWide - partWide(text)
	}
	return cardWide
}

// partText says which part of a tale a quest is, empty if it stands alone.
func partText(q *core.Quest) string {
	part, of := q.Part()
	if of == 0 {
		return ""
	}
	return fmt.Sprintf(core.TextPart, part, of)
}

// partWide is the room that partText needs with its book and a gap in front of it.
func partWide(text string) float32 { return textWidth(text, 2) + 38 }

// talePart writes it up to x behind an open book, because these quests tell a story.
func (h *hud) talePart(q *core.Quest, x, y float32, c rl.Color) {
	text := partText(q)
	if text == "" {
		return
	}
	h.write(text, x, y, 2, 1, 0, c)
	h.stampMark("book", x-textWidth(text, 2)-15, y+8, 1, c)
}

// reward shows what a quest pays, up to x on the right, with its middle at y.
func (h *hud) reward(g *core.Game, q *core.Quest, x, y float32, c rl.Color) {
	amount := func(n int, sign func(x float32)) {
		if n == 0 {
			return
		}
		text := strconv.Itoa(n)
		h.write(text, x, y-10, 3, 1, 0, c)
		x -= textWidth(text, 3) + 20
		sign(x)
		x -= 34
	}
	if g.Profile.Favoured() {
		amount(1, func(x float32) { h.mark("ribbon", x, y+13, 2, solid, favour) })
	}
	amount(q.XP(), func(x float32) { h.mark("badge", x, y+14, 2, solid, amber) })
	amount(q.Shards, func(x float32) { h.rough(core.GemOf(q.Area), x, y, 1, rl.White) })
	amount(q.Scrap, func(x float32) { h.scrap(x, y, 1, rl.White) })
	amount(q.Supplies, func(x float32) { h.mark("pack", x, y+13, 2, solid, amber) })
	amount(q.Gold, func(x float32) { h.mark("coin", x, y+13, 2, solid, gold) })
}
