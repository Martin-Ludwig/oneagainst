package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// Both act at once, see core/atonce.go: the button above the clock with a ring of sparks, and
// while it lasts a bar for each of the two around the foe. Before the two know of it nothing
// here is drawn, and the clock has its old size.

const (
	fistsX, fistsY = 320, 366
	sparkFlash     = 500 * time.Millisecond // how long a new spark shines
)

func init() {
	show(func(a *core.AtOnce, r *core.Run) display {
		return display{draw: func(h *hud, _ *scene) {
			for _, b := range r.Buttons {
				if b.Area == core.AtOnceArea {
					h.atOnce(a, &r.Hero, b)
				}
			}
		}}
	})
}

// trifles are the small pictures that belong to rules and not to a place.
var trifles = map[string]rl.Texture2D{}

// trifle draws one of them. In the browser it comes as soon as it is needed.
func trifle(name, anim string, x, y, size float32, tint rl.Color) {
	t, ok := trifles[name]
	if !ok {
		if !have(name) {
			fetch([]string{name})
			return
		}
		t = loadTexture(name, rl.FilterBilinear) // some are shown half as large
		trifles[name] = t
	}
	drawSized(t, atlas[name][anim][0], x, y, 1, size, tint)
}

// atOnce is the button: grey fists until all sparks are there. While both act its rim runs out.
func (h *hud) atOnce(a *core.AtOnce, hero *core.Fighter, b core.Button) {
	x, y, w, height := float32(b.Area.X)+2, float32(b.Area.Y)+2, float32(b.Area.W)-4, float32(b.Area.H)-4
	on, ready := hero.Duet != nil, !b.Disabled
	if ready {
		h.shine(fistsX, fistsY, 220, 150, with(gold, 0.4+0.3*pulse(1.5)))
	}
	box(x, y, w, height, ink)
	if on {
		h.shine(fistsX, fistsY, 160, 110, with(gold, 0.35))
		rimLeft(x+2, y+2, w-4, height-4, 6, hero.Duet.Left(), gold)
		trifle("fists", "ready", fistsX, fistsY, 1, rl.White)
	} else {
		fists := "idle"
		if a.Full() {
			fists = "ready"
		}
		tint := rl.White
		if a.Full() && b.Disabled { // one of the two is away
			tint = rl.Color{R: 120, G: 114, B: 134, A: 255}
		}
		trifle("fists", fists, fistsX, fistsY, 1, tint)
		for i := range a.Needs() {
			d := dial{x: fistsX, y: fistsY}
			sx, sy := d.at(float32(i)/float32(a.Needs()), 1)
			sx, sy = 2*round((fistsX+(sx-fistsX)*48)/2), 2*round((fistsY+(sy-fistsY)*27)/2)
			spark := "idle"
			if i < a.Sparks() {
				spark = "lit"
			}
			if i == a.Sparks()-1 && a.Age < sparkFlash {
				h.shine(sx, sy, 70, 70, with(gold, 1-float32(a.Age)/float32(sparkFlash)))
			}
			trifle("spark", spark, sx, sy, 1, tint)
		}
	}
	if h.keys {
		h.key(keyNames[b.Key], x+w-10, y+8)
	}
}

// rimLeft goes around a box, clockwise from its top left corner, for as long as the share says.
func rimLeft(x, y, w, height, t, share float32, c rl.Color) {
	for _, e := range [...]rl.Rectangle{{X: x, Y: y, Width: w, Height: t}, {X: x, Y: y + height - t, Width: w, Height: t}, {X: x, Y: y, Width: t, Height: height}, {X: x + w - t, Y: y, Width: t, Height: height}} {
		rl.DrawRectangleRec(e, hollow)
	}
	rest := 2 * (w + height) * min(max(share, 0), 1)
	run := func(side float32) float32 {
		n := 2 * round(min(rest, side)/2)
		rest = max(rest-side, 0)
		return n
	}
	box(x, y, run(w), t, c)
	box(x+w-t, y, t, run(height), c)
	n := run(w)
	box(x+w-n, y+height-t, n, t, c)
	n = run(height)
	box(x, y+height-n, t, n, c)
}

// laneOf is the bar of one of the two while both act at once.
func laneOf(f *core.Fighter, who core.Hero) (core.Lane, bool) {
	for _, l := range f.Lanes() {
		if l.Hero == who {
			return l, true
		}
	}
	return core.Lane{}, false
}

// barFor is the bar in which skill i loads.
func barFor(f *core.Fighter, i int) core.Bar {
	who := core.Tau
	if core.Pieces[i].Hers {
		who = core.Riva
	}
	if l, ok := laneOf(f, who); ok {
		return l.Bar
	}
	return f.Bar
}

// half is one side of the ring around the foe, from below to the top: his is the left one,
// hers the right one.
type half struct {
	dial
	side float32
}

const (
	halfFrom = 0.13  // of the whole ring, from its lowest point
	halfTo   = 0.455 // so that the heads do not meet at the top
)

func (a half) share(p float32) float32 { return 0.5 + a.side*(halfFrom+(halfTo-halfFrom)*p) }

func (a half) arc(from, to, width float32, c rl.Color) {
	from, to = a.share(from), a.share(to)
	a.dial.arc(a.r, min(from, to), max(from, to), width, c)
}

// bothBars are the two bars, each with the head of who loads it.
func (h *hud) bothBars(d dial, f, foe *core.Fighter) {
	for _, l := range f.Lanes() {
		if f.Inside == l.Hero {
			continue
		}
		a, head := half{d, 1}, "idle"
		if l.Hero == core.Riva {
			a.side, head = -1, "hers"
		}
		bar, m := &l.Bar, l.Bar.Move
		gate, hot := min(float32(max(bar.Threshold(), 0))/100, 1), bar.InZone() && !bar.Missed
		a.arc(-0.01, 1.01, 13, with(ink, 0.8))
		a.arc(0, 1, 7, hollow)
		if m != nil && f.MayParry(foe) {
			a.arc(gate-0.02, 1.02, 24, with(gold, 0.35+0.35*pulse(3)))
		}
		a.arc(gate-0.01, 1.01, 20, ink)
		switch {
		case hot:
			a.arc(gate, 1, 14, rl.White)
		case m != nil && f.MayParry(foe):
			a.arc(gate, 1, 14, gold)
		case bar.Missed:
			a.arc(gate, 1, 14, locked)
		default:
			a.arc(gate, 1, 14, with(ivory, 0.8))
		}
		p, c := l.Basic, hue(f.Chains[0].Skill.Color)
		if m != nil {
			p, c = bar.Progress(), lightOf(m)
		}
		a.arc(0, p, 7, c)
		if m != nil && m.Big && f.Tide != nil && f.Hers(f.Bar.Move) == (l.Hero == core.Riva) {
			if turns, ok := f.TurnsAt(); ok { // the tide changes before it lands
				_, c := water(!f.Tide.Low)
				a.arc(turns-0.02, turns+0.02, 26, ink)
				a.arc(turns-0.01, turns+0.01, 22, c)
			}
		}
		x, y := d.at(a.share(p), d.r)
		if m != nil && !l.Strikes {
			h.shine(x, y, 100, 100, with(c, 0.6))
		}
		if hot {
			h.shine(x, y, 110, 110, rl.White)
		}
		trifle("barhead", head, x, y+19, 1, rl.White)
	}
	h.ending(d, f, float32(max(f.Bar.Threshold(), 0))/100)
}

// together is what each of the two does while both act at once: their last blows, and how far
// the one behind has jumped.
type together struct {
	on    bool
	lasts [2]core.Landing // of Tau and of Riva
}

func (t *together) follow(f *core.Fighter, dt float32) {
	if t.on = f.Duet != nil; !t.on {
		t.lasts = [2]core.Landing{}
		return
	}
	for i := range t.lasts {
		if f.Last.Move != nil && f.Last.Hers == (i == 1) {
			t.lasts[i] = f.Last
		} else {
			t.lasts[i].Age += time.Duration(dt * float32(time.Second))
		}
	}
}

// of is the last blow and the bar of one of the two.
func (t *together) of(f *core.Fighter, hers bool) (core.Landing, core.Bar) {
	who, i := core.Tau, 0
	if hers {
		who, i = core.Riva, 1
	}
	l, _ := laneOf(f, who)
	return t.lasts[i], l.Bar
}

// closeIn moves the one behind: back to the place, or to the foe as well while both act.
func (s *scene) closeIn(f *core.Fighter, dt float32) {
	p := &s.pair
	if s.both.on && f.Alive() {
		last, _ := s.both.of(f, !p.ahead)
		mate := actor{fig: p.her}
		if p.ahead {
			mate.fig = p.him
		}
		if m := last.Move; m != nil && last.Age < 150*time.Millisecond && mate.jumps(m) {
			p.x = approach(p.x, (lungeFar+p.apart/2)*mate.reach(m), 45, dt)
			return
		}
	}
	p.x = approach(p.x, 0, 10, dt)
}

// shaken is how long a blow shows on whom it has hit.
func shaken(l core.Landing) time.Duration {
	hit := impactOf(l)
	return hit.freeze + hit.shake
}

// doing is the picture of one of the two who is not hit right now.
func (a *actor) doing(last core.Landing, bar *core.Bar, now time.Duration) frame {
	if m := last.Move; m != nil {
		anim, step := a.fig.anim(a.strike(m)), 65*time.Millisecond
		if m.Big {
			step = 100 * time.Millisecond
		}
		if whole := step * time.Duration(len(anim)); last.Age < whole {
			return at(anim, float32(last.Age)/float32(whole))
		}
	}
	if m := bar.Move; m != nil {
		return at(a.fig.anim(a.windUp(m)), bar.Progress()*1.05)
	}
	return loop(a.fig.anim("idle"), now, 130*time.Millisecond)
}
