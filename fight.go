package main

import (
	"fmt"
	"math"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// skillX is the middle of each of the four buttons, a little towards the thumbs.
var skillX = [...]float32{70, 207, 433, 570}

func drawRun(g *core.Game, r *core.Run, view *scene, h *hud) {
	hero, foe := &r.Hero, &r.Enemy.Fighter
	view.follow(hero, foe, r.Stage)
	progress := float32(1) // the boss comes at dusk
	if r.Area.Stages > 1 {
		progress = float32(r.Stage-1) / float32(r.Area.Stages-1)
	}
	view.draw(hero, foe, progress, r.Area.Name)
	h.shade()

	if r.Outcome != core.Fighting {
		h.result(g, r)
		return
	}
	h.duel(view, hero, foe, r.ButtonList, g.Profile.Rank == 1)

	// The way to the boss and the names show only while nothing else happens.
	show := smooth(float32(r.Intro) / float32(400*time.Millisecond))
	if r.Between() {
		show = 1
	}
	if r.Fleeing() {
		confirm := r.Buttons[len(r.Buttons)-1]
		a := confirm.Area
		box(float32(a.X), 4, float32(a.W), float32(a.H)-8, with(ink, 0.88))
		h.corners(core.Rect{X: a.X - 4, Y: 0, W: a.W + 8, H: a.H})
		h.text(confirm.Label, 320, 24, 4, 0.5, ivory)
	} else {
		h.leave(0.6)
		if show > 0 {
			h.trail(r.Area.Stages, r.Stage, 320, 28, 22, show)
			if !r.Between() {
				if r.Stage == 1 {
					h.text(r.Area.Name, 320, 50, 2, 0.5, with(ivory, show))
				}
				h.text(foe.Name, foeX, view.dial().top-46, 3, 0.5, with(ivory, show))
			}
		}
	}
	if r.LevelUp > 0 {
		h.text("Level "+strconv.Itoa(r.Level), heroX, 116, 3, 0.5, with(rl.White, float32(r.LevelUp)/float32(400*time.Millisecond)))
	}
	h.selection(g, r.ButtonList)
}

func drawTraining(g *core.Game, t *core.Training, view *scene, h *hud) {
	view.follow(&t.Hero, &t.Dummy, -1)
	view.draw(&t.Hero, &t.Dummy, 0.2, "")
	h.shade()
	h.duel(view, &t.Hero, &t.Dummy, t.ButtonList, true)
	h.leave(0.9)
	h.text("Gate", 620, 16, 2, 1, ivory)
	h.text(fmt.Sprintf("+%d%%", t.Hero.Bar.Bonus), 620, 36, 3, 1, ivory)
	h.selection(g, t.ButtonList)
}

// shade darkens the foreground, so that the buttons need no frames.
func (h *hud) shade() {
	dark := rl.Color{R: 14, G: 11, B: 22, A: 235}
	rl.DrawRectangleGradientV(0, 318, screenWidth, 60, with(dark, 0), dark)
	rl.DrawRectangle(0, 378, screenWidth, screenHeight-378, dark)
}

// duel draws everything the player needs to know in a fight.
func (h *hud) duel(view *scene, hero, foe *core.Fighter, l core.ButtonList, names bool) {
	if low(hero) && hero.Alive() {
		h.danger()
	}
	if foe.Alive() {
		d := view.dial()
		h.ring(d, hero)
		h.counter(d, hero)
		h.intent(d, foe)
		h.status(foe, foeX, 1)
	}
	h.status(hero, heroX, -1)
	h.hits(hero, heroX, -1)
	h.hits(foe, foeX, 1)
	h.callout(hero, heroX, 132)
	if foe.Last.Finisher && foe.Alive() {
		h.callout(foe, foeX, max(view.dial().top-36, 26))
	}

	for i := range hero.Chains {
		h.skill(hero, i, skillX[i], names)
	}
	h.instant(hero, foe, skillX[l.Skills-1], names)
	h.energy(hero)
}

func low(f *core.Fighter) bool { return f.HP*10 < f.MaxHP*3 }

// danger closes in from the edges when the hero is about to fall.
func (h *hud) danger() {
	c := rl.Color{R: 150, G: 0, B: 24, A: uint8(110 + 40*pulse(1.5))}
	none := with(c, 0)
	rl.DrawRectangleGradientH(0, 0, 110, screenHeight, c, none)
	rl.DrawRectangleGradientH(screenWidth-110, 0, 110, screenHeight, none, c)
}

// status shows the HP between the flowers, and what works on a fighter on
// its outer side: stacks of poison, seconds of bleeding, slowness.
func (h *hud) status(f *core.Fighter, x, side float32) {
	if !f.Alive() {
		return
	}
	z, y, c := float32(3), float32(311), ivory
	if low(f) {
		z, y = 4, 307
	}
	if n := len(f.Hits); n > 0 && f.Hits[n-1].Age < 200*time.Millisecond { // it feels the hit
		c = rl.Color{R: 255, G: 90, B: 72, A: 255}
		if f.Hits[n-1].HP > 0 {
			c = rl.Color{R: 150, G: 255, B: 150, A: 255}
		}
	}
	h.text(strconv.Itoa(f.HP), x, y, z, 0.5, c)

	at, foot := x+side*122, float32(320)
	row := func(name, text string, c rl.Color) {
		h.mark(name, at, foot, 2, solid, c)
		h.text(text, at+side*14, foot-20, 2, 0.5-side*0.5, ivory)
		foot -= 32
	}
	if n := f.Poison(); n > 0 {
		row("venom", strconv.Itoa(n), familyColors[core.Venom])
	}
	if n := f.BleedingFor(); n > 0 {
		row("blood", strconv.Itoa(n), familyColors[core.Blood])
	}
	if f.Slowed > 0 {
		row("slow", "", ivory)
	}
}

// pop makes something new jump into view: it starts large and settles.
func pop(age time.Duration) float32 {
	return 1 + 0.9*(1-smooth(float32(age)/float32(140*time.Millisecond)))
}

// hits lets the latest changes of HP jump out of a figure.
func (h *hud) hits(f *core.Fighter, x, side float32) {
	for _, hit := range f.Hits {
		age := float32(hit.Age) / float32(core.HitShown)
		n := max(hit.HP, -hit.HP)
		text, c := strconv.Itoa(n), rl.White
		z, y := min(4+float32(n)/8, 9), float32(196)
		switch {
		case hit.HP > 0:
			text, c = "+"+text, rl.Color{R: 150, G: 255, B: 150, A: 255}
			y = 150
		case hit.Tick:
			z, y, c = 3, 250, rl.Color{R: 255, G: 210, B: 196, A: 255}
		}
		if !hit.Tick {
			z *= pop(hit.Age)
		}
		h.text(text, x+side*112, y-30*smooth(age*2)-z*3.5, z, 0.5, with(c, 1-age*age*age))
	}
}

// calloutShown is how long the name of a move stays after it took effect.
const calloutShown = 750 * time.Millisecond

// callout names the move that just took effect, so that nobody has to guess
// whether it did. A move that was thrown away says so as well.
func (h *hud) callout(f *core.Fighter, x, y float32) {
	if l := f.Last; l.Move != nil && l.Age < calloutShown && (f.Lost.Move == nil || l.Age <= f.Lost.Age) {
		out := with(rl.White, 4*(1-float32(l.Age)/float32(calloutShown)))
		z := float32(3)
		if l.Finisher || l.Move.Interrupt {
			z = 4
		}
		z *= pop(l.Age)
		half := textWidth(l.Move.Name, z)/2 + 8
		x = min(max(x, half), screenWidth-half)
		c := rl.ColorLerp(familyColors[l.Move.Family], rl.White, 0.25)
		c.A = out.A
		h.text(l.Move.Name, x, y-z*3.5, z, 0.5, c)
	}
}

// verdict judges the timing of the player. It stands above the name of the
// move at the hero, because the chain of the foe takes the place at the ring.
func (h *hud) verdict(text string, age time.Duration, c rl.Color) {
	const foot = 108
	z := 3 * pop(age)
	h.text(text, heroX, foot-z*7, z, 0.5, c)
}

// dial is the place of the ring around the foe.
type dial struct{ x, y, r, top float32 }

// arc draws a part of the ring. Shares run clockwise from the top.
func (d dial) arc(r, from, to, width float32, c rl.Color) {
	if to <= from {
		return
	}
	rl.DrawRing(rl.Vector2{X: d.x, Y: d.y}, r-width/2, r+width/2, from*360-90, to*360-90, int32(8+88*(to-from)), c)
}

func (d dial) at(share, r float32) (x, y float32) {
	a := (share*2 - 0.5) * math.Pi
	return d.x + r*cos(a), d.y + r*sin(a)
}

// ring is the charge bar of the hero, bent around the foe. The gate at its
// end is where the next press finishes early; two beats lead up to it.
func (h *hud) ring(d dial, f *core.Fighter) {
	gate, hot := float32(max(f.Bar.Threshold(), 0))/100, f.Bar.InZone()
	m := f.Bar.Move
	if m != nil {
		d.arc(d.r, 0, 1, 7, with(ink, 0.45))
		d.arc(d.r, 0, 1, 2, with(ivory, 0.5))
	}

	alpha, fill := float32(1), rl.Color{R: 74, G: 58, B: 78, A: 255}
	if m == nil {
		alpha = 0.6
	}
	d.arc(d.r, gate-0.004, 1.004, 20, with(ink, alpha))
	d.arc(d.r, gate, 1, 14, with(ivory, alpha))
	if hot {
		d.arc(d.r, gate, 1, 14, rl.White)
	} else {
		d.arc(d.r, gate+0.009, 0.991, 8, with(fill, alpha))
	}

	if m != nil {
		p, c := f.Bar.Progress(), familyColors[m.Family]
		d.arc(d.r, 0, p, 9, ink)
		d.arc(d.r, 0, p, 5, c)
		for _, beat := range [...]float32{gate / 3, gate * 2 / 3} {
			if gate == 0 {
				break
			}
			x, y := d.at(beat, d.r)
			r, tint := float32(6), ivory
			if p >= beat {
				r, tint = 8.5, rl.White
			}
			diamond(x, y, r+3, ink)
			diamond(x, y, r, tint)
		}
		x, y := d.at(p, d.r)
		if hot {
			h.shine(x, y, 90, 90, rl.White)
			c = rl.White
		}
		if f.Current().FinisherReady() {
			h.mark(familyMarks[m.Family]+"Big", x, y+33, 3, solid, c)
		} else {
			h.mark(familyMarks[m.Family], x, y+19, 3, solid, c)
		}
	}

	// An early finish bursts outwards, a move thrown away crumbles.
	if l := f.Last; l.Move != nil && l.Early && l.Age < 350*time.Millisecond {
		e := float32(l.Age) / float32(350*time.Millisecond)
		out := smooth(e)
		d.arc(d.r+44*out, gate-0.04, 1.04, 10*(1-e)+2, with(rl.White, 1-e))
		d.arc(d.r+22*out, 0, 1, 3, with(familyColors[l.Move.Family], 1-e))
	}
	if l := f.Last; l.Move != nil && l.Early && l.Age < calloutShown && (f.Lost.Move == nil || l.Age <= f.Lost.Age) {
		h.verdict(core.TextEarly, l.Age, with(rl.White, 4*(1-float32(l.Age)/float32(calloutShown))))
	}
	if l := f.Lost; l.Move != nil && l.Age < calloutShown && (f.Last.Move == nil || l.Age < f.Last.Age) {
		h.verdict(core.TextTooEarly, l.Age, with(rl.Color{R: 255, G: 120, B: 110, A: 255}, 4*(1-float32(l.Age)/float32(calloutShown))))
	}
	if l := f.Lost; l.Move != nil && l.Age < 450*time.Millisecond {
		e := float32(l.Age) / float32(450*time.Millisecond)
		for i := range 9 {
			x, y := d.at(max(l.Progress-float32(i)*0.025*(0.4+l.Progress), 0), d.r+float32(i%3-1)*14*e)
			c := familyColors[l.Move.Family]
			if i%2 == 1 {
				c = locked
			}
			box(x-4, y-4+e*e*70, 8, 8, with(c, 1-e))
		}
	}
}

// counter counts moves in a row, next to the gate. It falls when they end.
func (h *hud) counter(d dial, f *core.Fighter) {
	x, foot := d.x-0.78*d.r, d.y-0.75*d.r
	if n := f.Bar.Counter; n > 1 {
		z, c, up := float32(4), ivory, float32(0)
		if n >= 10 {
			z = 5
		}
		if l := f.Last; l.Move != nil && !l.Move.Interrupt && l.Age < 160*time.Millisecond {
			c, up = rl.White, 6*(1-float32(l.Age)/float32(160*time.Millisecond))
		}
		h.text(strconv.Itoa(n), x, foot-z*7-up, z, 1, c)
	}
	if l := f.Lost; l.Counter > 1 && l.Age < 600*time.Millisecond {
		e := float32(l.Age) / float32(600*time.Millisecond)
		h.text(strconv.Itoa(l.Counter), x, foot-28+e*e*80, 4, 1, with(locked, 1-e))
	}
}

// intent shows the chain of the foe above its head. Its finisher comes flying
// at the hero: that is the moment to interrupt.
func (h *hud) intent(d dial, f *core.Fighter) {
	c := f.Current()
	if c == nil {
		return
	}
	flight := func(p float32) (x, y float32) {
		top := d.top - 14
		return d.x + (heroX+18-d.x)*p, top + (176-top)*p*p*p - sin(p*math.Pi)*24
	}
	m := f.Bar.Move
	switch {
	case m != nil && c.FinisherReady():
		p, color := f.Bar.Progress(), familyColors[m.Family]
		for i := 1; i < 10; i++ {
			if at := float32(i) / 9.5; at > p {
				x, y := flight(at)
				box(x-4, y-4, 8, 8, ink)
				box(x-2, y-2, 4, 4, rl.White)
			}
		}
		x, y := flight(p)
		h.shine(x, y, 150, 150, with(color, 0.6+0.3*pulse(4)))
		if pulse(4) > 0.5 {
			color = rl.White
		}
		h.mark(familyMarks[m.Family]+"Big", x, y+44, 4, solid, color)
	case c.Stage > 0:
		alpha := float32(1)
		if m == nil {
			alpha = 0.35 + 0.65*min(c.Remaining()*2, 1)
		}
		foot := max(d.top-22, 46)
		for i := range c.Skill.Stages {
			family, how := c.Skill.Stages[i].Family, line
			if i < c.Stage {
				how = solid
			}
			h.mark(familyMarks[family], d.x-30+float32(i)*22, foot, 2, how, with(familyColors[family], alpha))
		}
		last := c.Skill.Finisher.Family
		h.mark(familyMarks[last]+"Big", d.x+22, foot, 2, line, with(familyColors[last], alpha))
	}

	if l := f.Lost; l.Move != nil && l.Age < 600*time.Millisecond { // it bursts
		x, y := d.x, d.top-10
		if l.Finisher {
			x, y = flight(l.Progress)
		}
		e := float32(l.Age) / float32(600*time.Millisecond)
		for i := range 14 {
			a, r := float32(i)*2.4, 8+70*smooth(e)*(0.5+float32(i%4)/4)
			box(x+cos(a)*r-5, y+sin(a)*r-5+e*e*60, 10, 10, with(familyColors[l.Move.Family], 1-e))
		}
	}
}

// refusal shakes something that could not be used.
func refusal(left time.Duration) float32 {
	return 6 * sin(float32(left.Seconds())*90)
}

// buttonFlash is how long a button answers after its move took effect.
const buttonFlash = 260 * time.Millisecond

// landed lights up the button whose move just took effect.
func (h *hud) landed(x float32, age time.Duration, c rl.Color) {
	left := 1 - float32(age)/float32(buttonFlash)
	h.shine(x, 410, 240, 240, with(rl.ColorLerp(c, rl.White, 0.4), left))
	w := 104 + 44*(1-left)
	box(x-w/2, 470, w, 10*left, rl.White)
}

func belongs(m *core.Move, s *core.Skill) bool {
	for i := range s.Stages {
		if m == &s.Stages[i] {
			return true
		}
	}
	return m == s.Finisher
}

// skill draws a button as the three marks of its chain. Solid ones are done
// and run dry with the chain, an outline can be paid, dots lack energy and the
// white one is charging. A finisher that is ready takes over the whole button.
func (h *hud) skill(f *core.Fighter, i int, x float32, names bool) {
	const foot = 440
	energy, c := f.Ahead(i)
	next := c.Next()
	charging := f.Charging(i) && !f.Bar.InZone()
	can := f.CanPress(i)
	left := c.Remaining()
	if f.Charging(i) {
		left = 1
	}
	ready := c.FinisherReady() && can && !charging
	h.foot(x, familyColors[next.Family], can && !charging, ready)
	if names {
		h.text(next.Name, x, 454, 2, 0.5, ivory)
	}
	if l := f.Last.Move; l != nil && f.Last.Age < buttonFlash && belongs(l, c.Skill) {
		h.landed(x, f.Last.Age, familyColors[l.Family])
	}
	if ready {
		color, up := familyColors[next.Family], float32(0)
		if pulse(2) > 0.5 {
			color, up = rl.White, 4
		}
		h.level(familyMarks[next.Family]+"Big", x, foot+4-up, 4.5, max(left, 0.05), color)
		return
	}

	shake := refusal(c.Refused)
	paid := true
	for stage := range len(c.Skill.Stages) + 1 {
		m, name, at := c.Skill.Finisher, "Big", x+36+shake
		if stage < len(c.Skill.Stages) {
			m, name, at = &c.Skill.Stages[stage], "", x-43+35*float32(stage)+shake
		}
		name = familyMarks[m.Family] + name
		color := familyColors[m.Family]
		if stage < c.Stage {
			h.level(name, at, foot, 4, max(left, 0.05), color)
			continue
		}
		energy += m.Energy
		paid = paid && energy >= 0
		switch {
		case stage == c.Stage && charging:
			h.mark(name, at, foot-10, 4, solid, rl.White)
		case !paid && c.Refused > 0 && stage == c.Stage:
			h.mark(name, at, foot, 4, dotted, rl.White)
		case !paid:
			h.mark(name, at, foot, 4, dotted, with(locked, 0.6))
		case stage == c.Stage:
			h.mark(name, at, foot, 4, line, color)
		default:
			h.mark(name, at, foot, 4, line, with(color, 0.6))
		}
	}
}

// instant draws the button of the instant skill. The boot fills up while it
// is on cooldown and calls when there is a finisher to interrupt.
func (h *hud) instant(f, foe *core.Fighter, x float32, names bool) {
	c := foe.Current()
	ready := f.Cooldown == 0
	calls := ready && foe.Alive() && foe.Bar.Move != nil && c != nil && c.FinisherReady()
	steel := familyColors[core.Steel]
	h.foot(x, steel, ready, calls)
	at := x + refusal(f.Refused)
	if f.Last.Move == &f.Instant.Move && f.Last.Age < buttonFlash {
		h.landed(x, f.Last.Age, steel)
	}
	switch {
	case calls:
		color := steel
		if pulse(4) > 0.5 {
			color = rl.White
		}
		h.mark("kick", at, 444, 6, solid, color)
	case ready:
		h.mark("kick", at, 440, 5, solid, steel)
	default:
		h.level("kick", at, 440, 5, 1-float32(f.Cooldown)/float32(f.Instant.Cooldown), with(locked, 0.8))
	}
	if names {
		h.text(f.Instant.Move.Name, x, 454, 2, 0.5, ivory)
	}
}

// energy is a crystal between the thumbs, with the number in it.
func (h *hud) energy(f *core.Fighter) {
	const y, r = 402, 33
	refused := time.Duration(0)
	for _, c := range f.Chains {
		refused = max(refused, c.Refused)
	}
	x, edge := 320+refusal(refused), with(ivory, 0.7)
	if refused > 0 {
		edge = rl.White
	}
	diamond(x, y, r+6, ink)
	diamond(x, y, r+3, edge)
	diamond(x, y, r, rl.Color{R: 42, G: 32, B: 54, A: 255})
	fill := int32(2 * r * f.Energy / core.MaxEnergy)
	rl.BeginScissorMode(int32(x)-40, y+r-fill, 80, fill+1)
	diamond(x, y, r, force)
	rl.EndScissorMode()
	h.text(strconv.Itoa(f.Energy), x, y-10, 3, 0.5, rl.White)
}

// result is what remains of a run.
func (h *hud) result(g *core.Game, r *core.Run) {
	in := smooth(float32(r.Ended) / float32(500*time.Millisecond))
	if r.Outcome == core.Won {
		h.text(core.TextVictory, 320, 40, 9, 0.5, with(rl.White, in))
		for i, won := range [...]struct {
			mark  string
			n     int
			color rl.Color
		}{{"coin", r.Gold, gold}, {"star", r.XP, familyColors[core.Steel]}} {
			y := 196 + float32(i)*52
			h.mark(won.mark, 399, y, 3, solid, with(won.color, in))
			h.text(fmt.Sprintf("+%d", won.n), 427, y-31, 4, 0, with(ivory, in))
		}
	} else {
		box(0, 0, screenWidth, screenHeight, with(rl.Color{R: 12, G: 8, B: 18, A: 170}, in))
		h.text(core.TextDefeated, 320, 40, 7, 0.5, with(rl.Color{R: 207, G: 198, B: 214, A: 255}, in))
		h.trail(r.Area.Stages, r.Stage, 320, 116, 22, in)
		h.text(core.TextRunLost, 320, 346, 3, 0.5, with(rl.Color{R: 207, G: 198, B: 214, A: 255}, in))
	}
	if b := r.Buttons[0]; !b.Disabled {
		h.text(b.Label, 320, 416, 4, 0.5, rl.White)
		box(268, 474, 104, 4, ivory)
		h.selection(g, r.ButtonList)
	}
}
