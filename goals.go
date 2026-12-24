package main

import (
	"fmt"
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

// briefing lists the challenges of an area before the player enters it.
func (h *hud) briefing(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.3, false)
	h.heading(m)
	h.wealth(g.Profile)
	a := m.Area
	for i, c := range a.Challenges {
		y, done := 84+float32(i)*58, g.Profile.Done(a, c)
		box(16, y, 608, 52, with(ink, 0.78))
		h.tick(26, y+9, done)
		color := ivory
		if done {
			color = gold
		}
		h.text(c.Goal.Text, 76, y+16, 3, 0, color)
		if !done {
			h.mark("coin", 612-textWidth("+"+strconv.Itoa(a.Reward()), 2)-16, y+37, 1, solid, gold)
			h.text("+"+strconv.Itoa(a.Reward()), 612, y+20, 2, 1, ivory)
		}
	}

	h.hire(g, a, m.Buttons[1])

	start := m.Buttons[0]
	r := start.Area
	x, y, w, height := float32(r.X), float32(r.Y)+6, float32(r.W), float32(r.H)-12
	if start.Disabled {
		box(x, y, w, height, with(ink, 0.8))
	} else {
		box(x, y, w, height, ivory)
	}
	mid := x + w/2
	if a.Supplies == 0 {
		h.write(start.Label, mid, y+20, 5, 0.5, 0, ink)
		return
	}
	// The price stands below the word, missing supplies are only dotted.
	if start.Disabled {
		h.text(start.Label, mid, y+8, 4, 0.5, locked)
	} else {
		h.write(start.Label, mid, y+8, 4, 0.5, 0, ink)
	}
	for j := range a.Supplies {
		how, c := solid, amber
		if j >= g.Profile.Supplies {
			how, c = dotted, locked
		}
		h.mark("packSmall", mid+(float32(j)-float32(a.Supplies-1)/2)*32, y+68, 2, how, c)
	}
}

// trophies lists the achievements of a world and how far the player is.
func (h *hud) trophies(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.3, false)
	h.heading(m)
	h.wealth(g.Profile)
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
		h.mark("packSmall", 604, y+25, 1, solid, amber)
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
	kind := core.TextChallenge
	if n.World {
		kind = core.TextAchievement
	}
	width := max(textWidth(n.Text, 2), textWidth(kind, 2)) + 62
	x, y := float32(78), 4-56*(1-in)
	box(x-3, y-3, width+6, 54, gold)
	box(x, y, width, 48, ink)
	h.mark("trophy", x+24, y+40, 2, solid, gold)
	h.text(kind, x+48, y+7, 2, 0, gold)
	h.text(n.Text, x+48, y+27, 2, 0, rl.White)
}

// reached lists the goals of a run on its last screen.
func (h *hud) reached(r *core.Run, y, alpha float32) {
	const most = 3 // there is no room for more, the briefing shows them all
	for i, n := range r.News {
		text := n.Text
		if i == most-1 && len(r.News) > most {
			text = fmt.Sprintf("+%d", len(r.News)-i)
		} else if i >= most {
			break
		}
		at := y + float32(i)*24
		w := textWidth(text, 2) + 30
		box(320-w/2-6, at-4, w+12, 22, with(ink, 0.7*alpha))
		h.mark("trophy", 320-w/2+8, at+15, 1, solid, with(gold, alpha))
		h.text(text, 320-w/2+24, at, 2, 0, with(ivory, alpha))
	}
}
