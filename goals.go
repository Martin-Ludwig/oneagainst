package main

import (
	"fmt"
	"slices"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// tick is the box in front of a goal, checked once it is reached.
func (h *hud) tick(x, y float32, done bool) {
	edge := locked
	if done {
		edge = gold
	}
	box(x, y, 34, 34, edge)
	box(x+3, y+3, 28, 28, ink)
	if done {
		h.mark("check", x+17, y+29, 2, solid, gold)
	}
}

// goalText is where the words of a challenge begin.
const goalText = 72

func goalReward(a core.Area, g core.Goal) string { return "+" + strconv.Itoa(a.Pays(g)) }

// goalTally is how far a goal has come that adds up over many trips, else nothing.
func goalTally(g core.Goal, p *core.Profile) string {
	if have, need := g.Progress(p); need > 0 {
		return fmt.Sprintf("%d/%d", have, need)
	}
	return ""
}

// goalAside is the room that a challenge needs at the right for all but its words.
func goalAside(a core.Area, g core.Goal, p *core.Profile, done bool) float32 {
	switch {
	case done:
		return 0
	case g.Waits(p):
		return textWidth(core.TextLater, 2) + 12
	}
	beside := goalTally(g, p)
	if g.Hard {
		beside = core.TextHard
	}
	return textWidth(goalReward(a, g), 2) + 32 + textWidth(beside, 2) + 12
}

// briefing is the last stop before an area: its challenges, its scouts and what
// it costs to enter.
func (h *hud) briefing(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.3, nil)
	h.heading(m)
	h.wealth(g.Profile)
	a, p := m.Area, &g.Profile
	h.mark("target", 26, 89, 1, solid, rl.White)
	h.text("Challenges", 40, 74, 2, 0, locked)
	if n := p.RareChance(a); n > 0 { // what the next victory over the boss may bring
		text := fmt.Sprintf(core.TextRareChance, n)
		h.mark("star", 612-textWidth(text, 2)-16, 90, 1, solid, amber)
		h.text(text, 612, 74, 2, 1, ivory)
	}
	step := float32(47)
	if core.WorldOf(a).Helped && !a.Rescue || m.Behind > 0 || m.Plate > 0 { // below them is who stands at the ring, the back door or the plate
		step = 39
	}
	for i, c := range a.Challenges {
		y, done := 94+float32(i)*step, p.Done(a, c)
		box(16, y, 608, step-4, with(ink, 0.78))
		y += (step - 47) / 2
		h.tick(24, y+5, done)
		color := ivory
		if done {
			color = gold
		} else if c.Goal.Waits(p) {
			color = locked
		}
		z := float32(3)
		if w, room := textWidth(c.Goal.Text, z), 612-goalAside(a, c.Goal, p, done)-goalText; w > room {
			z *= room / w
		}
		h.text(c.Goal.Text, goalText, y+12+(3-z)*4, z, 0, color)
		if done {
			continue
		}
		if c.Goal.Waits(p) { // for an effect to be learned first
			h.text(core.TextLater, 612, y+15, 2, 1, locked)
			continue
		}
		reward := goalReward(a, c.Goal)
		x := 612 - textWidth(reward, 2)
		h.mark("coin", x-16, y+32, 1, solid, gold)
		h.text(reward, 612, y+15, 2, 1, ivory)
		x -= 32
		if c.Goal.Hard {
			h.text(core.TextHard, x, y+15, 2, 1, amber)
		} else if tally := goalTally(c.Goal, p); tally != "" {
			h.text(tally, x, y+15, 2, 1, ivory)
		}
	}

	if m.Behind > 0 {
		h.backDoor(m.Buttons[m.Behind])
	}
	switch {
	case !a.Scoutable():
	case m.Behind > 0 && core.WorldOf(a).Helped:
		// the door stands where the lunch tin is otherwise
	case m.Plate > 0 && core.WorldOf(a).Helped && !a.Rescue: // between who helps and the plate
		box(464, 294, 72, 74, with(ink, 0.78))
		h.mark("scout", 500, 332, 2, solid, amber)
		h.steps(p.Scouted(a), 500, 342, 13, 1, false)
	case step < 47:
		x := float32(464)
		if m.Plate > 0 { // which stands at the right
			x = 378
		}
		box(x, 294, 160, 74, with(ink, 0.78))
		h.mark("scout", x+20, 324, 2, solid, amber)
		h.text("Lunch tin", x+42, 306, 2, 0, ivory)
		h.steps(p.Scouted(a), x+80, 338, 18, 1, false)
	default: // what the scouts are for
		box(16, 334, 608, 38, with(ink, 0.78))
		h.mark("scout", 41, 366, 2, solid, amber)
		h.text("3 boss fights or scouts bring a lunch tin", 72, 346, 2, 0, ivory)
		h.steps(p.Scouted(a), 574, 344, 18, 1, false)
	}

	if m.Plate > 0 {
		h.dishButton(p, m.Buttons[m.Plate], view)
	}
	for _, b := range m.Buttons {
		switch b.Key {
		case core.KeyL:
			h.wearing(p, b)
		case core.KeyY:
			h.offer(b, core.ScoutPrice(a), false)
		case core.KeyR:
			if core.WorldOf(a).Helped {
				h.helperRow(p, a, b)
			}
		case core.KeyX:
			h.offer(b, p.SuppliesPrice(a), m.Buttons[0].Disabled && !b.Disabled)
		}
	}

	start := m.Buttons[0]
	r := start.Area
	x, y, w, height := float32(r.X), float32(r.Y)+4, float32(r.W), float32(r.H)-8
	mid, face, c := x+w/2, ivory, ink
	if start.Disabled {
		face, c = shut, locked
	}
	box(x, y, w, height, face)
	if a.Supplies == 0 {
		h.write(start.Label, mid, y+27, 5, 0.5, 0, c)
		return
	}
	h.write(start.Label, mid, y+14, 4, 0.5, 0, c)
	word := "Costs " + strconv.Itoa(a.Supplies)
	if start.Disabled {
		word, c = "Needs "+strconv.Itoa(a.Supplies), bad
	}
	h.write(word, mid-14, y+58, 2, 0.5, 0, c)
	h.mark("pack", mid+textWidth(word, 2)/2+6, y+76, 2, solid, amber)
}

// backDoor is the second way into a finished area. It is as wide as there is room.
func (h *hud) backDoor(b core.Button) {
	h.plate(b.Area)
	x, mid, c := float32(b.Area.X), float32(b.Area.Y)+float32(b.Area.H)/2, ivory
	if b.Disabled {
		c = locked
	}
	if b.Area.W < 100 { // the plate stands beside it
		h.mark("door", x+float32(b.Area.W)/2, mid-8, 2, solid, c)
		for i, word := range lines(b.Label, 2, float32(b.Area.W)-8) {
			h.text(word, x+float32(b.Area.W)/2, mid-3+17*float32(i), 2, 0.5, c)
		}
		return
	}
	h.mark("door", x+30, mid+16, 2, solid, c)
	if b.Area.W < 300 {
		h.text(b.Label, x+54, mid-8, 2, 0, c)
		return
	}
	h.text(b.Label, x+62, mid-27, 3, 0, c)
	h.text(core.TextBossFirst, x+62, mid+5, 2, 0, locked)
}

// wearing is the button for the equipment, with the skills that the player takes along.
func (h *hud) wearing(p *core.Profile, b core.Button) {
	h.plate(b.Area)
	mid, y := float32(b.Area.X)+float32(b.Area.W)/2, float32(b.Area.Y)
	at := mid
	if h.keys { // its key stands in the corner
		at -= 13
	}
	if p.NewSkills() {
		h.text(core.TextNew, float32(b.Area.X)+10, y+9, 2, 0, gold)
	}
	h.text(b.Label, at, y+29, 2, 0.5, rl.White)
	const size, apart = 20, 27
	for i, id := range p.Loadout {
		s := p.Upgraded(core.SkillByID(id))
		h.framed(s, 0, mid+apart*float32(core.PlaceOf(i)-2), y+67, size, 1, hue(s.Color), rl.White)
	}
}

// offer is a button in words that spends gold, a light one if it is the next step.
func (h *hud) offer(b core.Button, price int, usual bool) {
	h.plate(b.Area)
	mid, y := float32(b.Area.X)+float32(b.Area.W)/2, float32(b.Area.Y)
	c, coin, edge := rl.White, gold, float32(2)
	switch {
	case usual:
		box(float32(b.Area.X), y+4, float32(b.Area.W), float32(b.Area.H)-8, ivory)
		c, coin, edge = ink, ink, 0
	case b.Disabled:
		c, coin = with(locked, 0.7), with(locked, 0.7)
	}
	text := strconv.Itoa(price)
	at, z, room := mid, float32(2), float32(b.Area.W)-12
	if h.keys { // its key stands in the corner
		at, room = at-13, room-26
	}
	if w := textWidth(b.Label, z); w > room {
		z *= room / w
	}
	h.write(b.Label, at, y+26, z, 0.5, edge, c)
	left := mid - (textWidth(text, 3)+32)/2
	if usual {
		h.stampMark("coin", left+11, y+62, 2, coin)
	} else {
		h.mark("coin", left+11, y+73, 2, solid, coin)
	}
	h.write(text, left+32, y+52, 3, 0, edge, c)
}

// trophies lists the achievements of a world and how far the player is.
func (h *hud) trophies(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.3, nil)
	h.heading(m)
	if len(m.Buttons) > 1 { // the way to the bosses, once the finale is won
		b := m.Buttons[1]
		c, x := gold, float32(b.Area.X)
		sign := "swords"
		if b.Disabled {
			c, sign = locked, "lock"
		} else {
			h.shine(x+118, 38, 300, 110, with(amber, 0.3+0.15*pulse(0.6)))
		}
		box(x+4, 6, float32(b.Area.W)-12, 60, with(ink, 0.78))
		h.mark(sign, x+34, 54, 2, solid, c)
		h.text(b.Label, x+62, 24, 3, 0, c)
		if h.keys {
			h.key("Y", x+216, 14)
		}
	} else {
		h.wealth(g.Profile)
	}
	for i, a := range m.World.Achievements {
		y, done := 80+float32(i)*66, g.Profile.Earned(m.World, a)
		box(16, y, 608, 60, with(ink, 0.78))
		c, how := gold, solid
		if !done {
			c, how = locked, line
		}
		h.mark("trophy", 48, y+46, 2, how, c)
		name := ivory
		if done {
			name = gold
		}
		h.text(a.Name, 82, y+9, 3, 0, name)
		h.text(a.Text, 82, y+38, 2, 0, rl.ColorLerp(ivory, locked, 0.4))
		if done {
			h.mark("check", 596, y+42, 2, solid, gold)
			continue
		}
		reward := "+" + strconv.Itoa(core.AchievementReward)
		h.mark("pack", 604, y+25, 1, solid, amber)
		h.text(reward, 592, y+11, 2, 1, ivory)
		have, need := a.Progress(&g.Profile, m.World)
		h.text(fmt.Sprintf("%d/%d", have, need), 612, y+38, 2, 1, ivory)
	}
}

// headline tells about a goal the moment it is reached. It stays on the side of
// the hero, so that it never hides what the foe is up to.
func (h *hud) headline(r *core.Run) {
	n, age := r.Headline()
	if n == nil {
		return
	}
	const slide = 180 * time.Millisecond
	in := min(smooth(float32(age)/float32(slide)), smooth(float32(core.NewsShown-age)/float32(slide)))
	kind, sign := core.TextChallenge, "target"
	switch {
	case n.World:
		kind, sign = core.TextAchievement, "trophy"
	case n.Quest:
		kind, sign = core.TextQuestDone, "house"
	case n.Loot:
		kind, sign = core.TextRareSkill, "star"
	case n.Dish != nil:
		kind, sign = core.TextIngredient, tasteMark(n.Dish.Taste)
	}
	width := max(textWidth(n.Text, 2), textWidth(kind, 2)) + 62
	x, y := float32(78), 4-56*(1-in)
	box(x-3, y-3, width+6, 54, gold)
	box(x, y, width, 48, ink)
	h.mark(sign, x+24, y+40, 2, solid, gold)
	h.text(kind, x+48, y+7, 2, 0, gold)
	h.text(n.Text, x+48, y+27, 2, 0, rl.White)
}

// reached lists the goals of a run on its last screen.
func (h *hud) reached(r *core.Run, y, alpha float32) {
	const most = 3 // there is no room for more, the briefing and the board show them all
	type row struct{ sign, text string }
	var rows []row
	if r.RankUp != "" { // what it opens matters most
		rows = append(rows, row{"badge", r.RankUp})
	}
	if r.Crumbs > 0 {
		rows = append(rows, row{"", fmt.Sprintf(core.TextCrumbFound, r.Crumbs)})
	}
	for _, n := range r.News {
		switch {
		case n.Loot: // before the goals, of which some may not fit
			rows = slices.Insert(rows, min(len(rows), 1), row{"star", core.TextRareSkill + ": " + n.Text})
		case n.Dish != nil:
			rows = append(rows, row{tasteMark(n.Dish.Taste), n.Text + ": " + n.Dish.Name})
		case n.Quest: // a challenge can ask for the same
			rows = append(rows, row{"house", core.TextQuest + ": " + n.Text})
		case n.World:
			rows = append(rows, row{"trophy", n.Text})
		default:
			rows = append(rows, row{"target", n.Text})
		}
	}
	if len(rows) > most {
		rows = append(rows[:most-1], row{"onward", fmt.Sprintf("%d more", len(rows)-most+1)})
	}
	for i, n := range rows {
		at := y + float32(i)*24
		w := textWidth(n.text, 2) + 30
		box(320-w/2-6, at-4, w+12, 22, with(ink, 0.7*alpha))
		if n.sign == "" { // a Star Crumb
			h.crumb(320-w/2+8, at+7, 1, white(alpha))
		} else {
			h.mark(n.sign, 320-w/2+8, at+15, 1, solid, with(gold, alpha))
		}
		h.text(n.text, 320-w/2+24, at, 2, 0, with(ivory, alpha))
	}
}
