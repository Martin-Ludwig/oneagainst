package main

import (
	"math"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "yard" looks. Its rules lie in core/yard.go.

func init() {
	show(patchSigns)
	show(planSigns)
	show(lampSigns)
	show(ladleSigns)
	show(func(*core.Tracing, *core.Run) display { return display{} }) // it only counts

	base := scenery{
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 226, B: 196, A: 255}, {R: 255, G: 230, B: 200, A: 255}},
		},
		night: rl.Color{R: 64, G: 56, B: 96, A: 255},
		rays:  [2]float32{0.4, 0.55},
		air:   []weather{{count: 12, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 200, B: 120, A: 255}, glows: true, flicker: 1}}, // sparks of the works
	}
	slag := base
	slag.layers, slag.stands = "slag_heap", slag_heapStands
	slag.flower, slag.tufts = "match", "slag" // sparks fly from a fallen foe
	slag.petals = [2]rl.Color{{R: 255, G: 190, B: 80, A: 255}, {R: 226, G: 70, B: 30, A: 255}}
	slag.bloom, slag.soul = rl.Color{R: 255, G: 200, B: 120, A: 255}, rl.Color{R: 255, G: 236, B: 200, A: 255}
	loft := base
	loft.layers, loft.stands = "pattern_loft", pattern_loftStands
	loft.flower = "candle"
	loft.petals = [2]rl.Color{{R: 255, G: 224, B: 160, A: 255}, {R: 236, G: 192, B: 156, A: 255}}
	loft.bloom, loft.soul = rl.Color{R: 255, G: 226, B: 170, A: 255}, rl.Color{R: 255, G: 240, B: 210, A: 255}
	cooling := base
	cooling.layers, cooling.stands = "cooling_yard", cooling_yardStands
	cooling.flower, cooling.tufts = "cog", "parts" // iron that has cooled down
	cooling.petals = [2]rl.Color{{R: 252, G: 224, B: 128, A: 255}, {R: 154, G: 90, B: 44, A: 255}}
	cooling.bloom, cooling.soul = rl.Color{R: 252, G: 232, B: 180, A: 255}, rl.Color{R: 240, G: 244, B: 252, A: 255}
	furnace := base
	// The channels are dry until her rule lets them glow. The picture is only fetched for a
	// glow above nothing.
	furnace.layers, furnace.stands, furnace.lava = "furnace", furnaceStands, [2]float32{0, 0.001}
	furnace.night = rl.Color{R: 96, G: 48, B: 64, A: 255}
	furnace.flower, furnace.tufts = "match", "slag"
	furnace.petals = slag.petals
	furnace.bloom, furnace.soul = rl.Color{R: 255, G: 180, B: 100, A: 255}, rl.Color{R: 255, G: 236, B: 200, A: 255}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Slag Heap": slag, "The Pattern Loft": loft,
			"The Cooling Yard": cooling, "The Big Furnace": furnace,
		},
		icons: map[string]string{
			"clinker_thump": "slag_crust", "clinker_big_swing": "slag_toll",
			"blueprint_fold": "pattern_plane", "blueprint_full_scale": "pattern_plan",
			"watch_swing_round": "cooling_lamp", "watch_heavy_hook": "cooling_tongs",
			"mother_oven_gloves": "bakery_mitt", "mother_big_ladle": "slag_ladle",
		},
		looks: map[string]look{
			"Offcut": white("offcut"), "Biggest Offcut": white("offcut_big"),
			"Tongs":    white("tongs"),
			"Sawhorse": white("sawhorse"), "Fastest Sawhorse": white("sawhorse_big"),
			"Knothole": white("knothole"), "Oldest Knothole": white("knothole_big"),
			"Sandbag": white("sandbag"), "Heaviest Sandbag": white("sandbag_big"),
			"Old Clinker": white("clinker"), "The Blueprint": white("blueprint"),
			"The Night Watch": white("nightwatch"),
			"Loudest Bellows": white("bellows_big"), "Brightest Wick": white("wick_big"),
		},
		hangs:   map[string]rl.Vector2{"bent_spoon": {X: 116, Y: 146}}, // on the bare wall below the lifebelt
		rings:   map[string]float32{"blueprint": 122},                  // it is wide, its ring needs this radius
		figures: map[string][]string{"Foundry Mother": {"mother_at_home"}},
	}.join()
}

// Poses and lengths of what only lasts a moment.
const (
	yardStep  = 130 * time.Millisecond // of a pose that goes round
	clinkerAt = 400 * time.Millisecond // until his strike is over and he turns
	planFolds = 320 * time.Millisecond
	ladleSpil = 900 * time.Millisecond
)

// yardMoment remembers since when a state of a rule has held.
type yardMoment struct {
	of    core.Trick
	state int
	at    time.Duration
}

var patchWas, planWas, lampWas, spillWas, channelsWere yardMoment

// held says how long the state of the rule t has been this one. The first state that is seen
// of a rule has held for ever.
func (m *yardMoment) held(t core.Trick, state int) time.Duration {
	now := time.Duration(rl.GetTime() * float64(time.Second))
	switch {
	case m.of != t:
		*m = yardMoment{t, state, -time.Hour}
	case m.state != state:
		m.state, m.at = state, now
	}
	return now - m.at
}

// still names one picture of an animation, see stills.
func still(anim string, i int) string { return anim + "#" + strconv.Itoa(i) }

// going is the picture of an animation of so many pictures that goes round.
func going(anim string, pictures int) string {
	return still(anim, int(rl.GetTime()/yardStep.Seconds())%pictures)
}

// stills makes every picture of the animations a pose of its own, so that the rule says which
// one is seen and the bar of the foe does not.
func stills(fig *figure, names ...string) {
	for _, name := range names {
		for i := range fig.anims[name] {
			if key := still(name, i); fig.anims[key] == nil {
				fig.anims[key] = fig.anims[name][i : i+1]
			}
		}
	}
}

// yardWorn keeps what an animation was before worn put something else in its place.
var yardWorn = map[*figure]map[string][]frame{}

// worn lets the animations named show other pictures while on, so that being hit or striking
// does not turn a figure back into what it was before. Without on they are as painted.
func worn(fig *figure, on bool, pictures []frame, names ...string) {
	was := yardWorn[fig]
	if was == nil {
		was = map[string][]frame{}
		yardWorn[fig] = was
	}
	for _, name := range names {
		old, swapped := was[name]
		switch {
		case on && len(pictures) > 0:
			if !swapped {
				was[name] = fig.anims[name]
			}
			fig.anims[name] = pictures
		case swapped:
			if fig.anims[name] = old; old == nil {
				delete(fig.anims, name)
			}
			delete(was, name)
		}
	}
}

// patchSigns shows where the smooth patch of Old Clinker points, how he turns it and that he
// rings.
func patchSigns(p *core.Patch, _ *core.Run) display {
	state := 0
	if p.Front {
		state = 1
	}
	since := patchWas.held(p, state)
	d := display{draw: func(h *hud, view *scene) {
		if fig := view.foe.fig; fig != nil {
			stills(fig, "away", "turn", "ring")
			away := fig.anims["away"]
			worn(fig, !p.Front, away[:min(2, len(away))], "hurt")
		}
	}}
	switch turning := since - clinkerAt; {
	case p.Ringing > 0:
		d.pose = going("ring", 6)
	case turning >= 0 && turning < 2*yardStep:
		i := int(turning / yardStep)
		if p.Front {
			i = 1 - i
		}
		d.pose = still("turn", i)
	case !p.Front:
		d.pose = going("away", 6)
	}
	return d
}

// planSigns folds the Blueprint up before its big move and draws what it is about to do.
func planSigns(p *core.Plan, r *core.Run) display {
	big := r.Enemy.LoadsBig()
	state := 0
	if big {
		state = 1
	}
	since := planWas.held(p, state)
	left := float32(0)
	if r.Enemy.Bar.Move != nil {
		left = 1 - r.Enemy.Bar.Progress()
	}
	d := display{draw: func(h *hud, view *scene) {
		if fig := view.foe.fig; fig != nil {
			stills(fig, "folded", "unfold")
			worn(fig, big, fig.anims["folded"], "hurt")
		}
		if p.Drawn && !h.greeting && r.Enemy.Alive() {
			h.drawing(p, left)
		}
	}}
	step := int(since * 4 / planFolds)
	switch {
	case since < planFolds && big:
		d.pose = still("unfold", 3-step)
	case since < planFolds:
		d.pose = still("unfold", step)
	case big:
		d.pose = going("folded", 6)
	}
	return d
}

// drawing is the sheet on the floor between the two: where the move goes, how hard it is and
// how long it still takes. Without the first two only the time is left.
func (h *hud) drawing(p *core.Plan, left float32) {
	const x, top, tall = screenWidth / 2, 296, 32
	wide := float32(148)
	if p.Hidden {
		wide = 56
	}
	paper, white := rl.Color{R: 37, G: 84, B: 158, A: 255}, rl.Color{R: 236, G: 244, B: 255, A: 255}
	// a sheet that lies on the floor, so its far edge is the shorter one
	sheet := func(grow float32, c rl.Color) {
		for y := -grow; y < tall+grow; y += 2 {
			half := 2*round((wide/2+y*0.6-8)/2) + grow
			box(x-half, top+y, 2*half, 2, c)
		}
	}
	sheet(4, ink)
	sheet(2, white)
	sheet(0, paper)
	clock := float32(x)
	if !p.Hidden {
		clock = x + 46
		for i := range 6 { // the head of the arrow
			k := float32(2 * i)
			box(x-60+k, top+16-2-k, 2, 4+2*k, white)
		}
		box(x-48, top+12, 14, 8, white)
		h.text(strconv.Itoa(p.Damage), x+4, top+6, 4, 0.5, white)
	}
	pie(clock, top+16, 12, left, gold, white)
}

// pie is a small clock, of which the part that is left is filled.
func pie(x, y, r, left float32, c, rim rl.Color) {
	for dy := -r - 2; dy < r+2; dy += 2 {
		for dx := -r - 2; dx < r+2; dx += 2 {
			far := float32(math.Hypot(float64(dx+1), float64(dy+1)))
			turn := math.Atan2(float64(dx+1), float64(-dy-1)) / (2 * math.Pi)
			if turn < 0 {
				turn++
			}
			switch {
			case far > r+2:
			case far > r-1:
				box(x+dx, y+dy, 2, 2, rim)
			case float32(turn) >= 1-left:
				box(x+dx, y+dy, 2, 2, c)
			default:
				box(x+dx, y+dy, 2, 2, ink)
			}
		}
	}
}

// Where the lamp of the Night Watch lies: on us or on him.
const lampOurs, lampHis = 176, 470

// lampSigns shows on which side the light is, how long it stays there and how the lamp goes
// over to the other one.
func lampSigns(l *core.Lamp, r *core.Run) display {
	state := 0
	if l.Side.Other {
		state = 1
	}
	since := lampWas.held(l, state)
	x, other := float32(lampOurs), float32(lampHis)
	if l.Side.Other {
		x, other = other, x
	}
	d := display{
		below: func(h *hud) {
			if !r.Enemy.Alive() {
				return
			}
			strength := float32(1)
			if l.Swings { // it flickers where it is and shows where it goes
				strength = 0.55 + 0.45*pulse(4)
				h.lit(other, 0, 0.3+0.3*pulse(4))
			}
			h.lit(x, float32(l.Side.Left())/float32(l.Side.Every), strength)
		},
		draw: func(h *hud, view *scene) {
			if fig := view.foe.fig; fig != nil {
				stills(fig, "right", "sway")
				worn(fig, l.Side.Other, fig.anims["right"], "hurt", "slash", "stab", "final", "cast", "erupt")
			}
		},
	}
	// The first three pictures of the swing are on our side, the others on his.
	switch warn := time.Second - l.Side.Left(); {
	case l.Swings:
		i := min(max(int(warn*3/time.Second), 0), 2)
		if l.Side.Other {
			i = 5 - i
		}
		d.pose = still("sway", i)
	case since < 3*yardStep:
		i := 3 + int(since/yardStep)
		if !l.Side.Other {
			i = 5 - i
		}
		d.pose = still("sway", i)
	case l.Side.Other:
		d.pose = going("right", 6)
	}
	return d
}

// lit is the bright patch on the floor. The part of its rim that is left is the time that the
// light still stays.
func (h *hud) lit(x, left, strength float32) {
	const y, rx, ry = 298, 148, 30
	light := rl.Color{R: 255, G: 208, B: 96, A: 255}
	h.shine(x, y, 2.2*rx, 2.4*ry, with(light, 0.18*strength))
	half := func(dy, rx, ry float32) float32 {
		k := (dy + 1) / ry
		if k*k >= 1 {
			return 0
		}
		return 2 * round(rx*float32(math.Sqrt(float64(1-k*k)))/2)
	}
	for dy := float32(-ry - 2); dy < ry+2; dy += 2 {
		edge, out, in := half(dy, rx+4, ry+2), half(dy, rx, ry), half(dy, rx-12, ry-8)
		box(x-in, y+dy, 2*in, 2, with(light, 0.5*strength))
		for _, side := range [...]float32{-1, 1} {
			for dx := in; dx < edge; dx += 2 {
				turn := math.Atan2(float64(side*dx/rx), float64(-dy/ry)) / (2 * math.Pi)
				if turn < 0 {
					turn++
				}
				c := with(ink, strength)
				switch {
				case dx >= out:
				case float32(turn) >= 1-left:
					c = with(rl.Color{R: 255, G: 250, B: 224, A: 255}, strength)
				default:
					c = with(rl.Color{R: 150, G: 84, B: 52, A: 255}, strength)
				}
				px := x + dx
				if side < 0 {
					px = x - dx - 2
				}
				box(px, y+dy, 2, 2, c)
			}
		}
	}
}

// ladleSigns shows the channels that glow, how full the ladle of Foundry Mother is, how it
// spills and how many lines of the song have been sung.
func ladleSigns(l *core.Ladle, r *core.Run) display {
	glows := 0
	if l.Channels {
		glows = 1
	}
	glowing := channelsWere.held(l, glows)
	spilled := spillWas.held(l, l.Spills)
	won := l.Lines >= core.SongLines
	sung := l.Lines
	// The scene takes the look of the place anew in every frame, so the glow is written there.
	k := float32(0)
	if l.Channels {
		k = min(float32(glowing)/float32(time.Second), 1)
	}
	place := sceneries["The Big Furnace"]
	place.lava = [2]float32{0.6 * k, max(k, 0.001)}
	sceneries["The Big Furnace"] = place
	d := display{form: "_at_home", draw: func(h *hud, view *scene) {
		if fig := view.foe.fig; fig != nil {
			stills(fig, "ladle", "spill", "sit", "hum")
			worn(fig, l.Singing && !won, fig.anims["spill"], "final")
			var rest []frame // beaten, she puts it down, sits and hums
			for _, name := range [...]string{"laid", "sit", "hum"} {
				if a := fig.anims[name]; len(a) > 0 {
					rest = append(rest, a[0])
				}
			}
			worn(fig, won, rest, "down")
		}
		if l.Singing {
			h.song(sung)
		}
	}}
	switch {
	case won:
		d.pose = going("hum", 6)
	case l.Singing && l.Spills > 0 && spilled < ladleSpil:
		d.pose = going("spill", 3)
	case l.Singing:
		d.pose = still("ladle", min(int(l.Full()*6), 5))
	}
	return d
}

// song are the three lines at the top, each a banner with a note once it has been sung.
func (h *hud) song(sung int) {
	const x, y, w, tall, gap = 230, 10, 56, 26, 62
	colors := [...]rl.Color{{R: 232, G: 80, B: 68, A: 255}, {R: 72, G: 200, B: 192, A: 255}, {R: 255, G: 250, B: 240, A: 255}}
	for i := range core.SongLines {
		left := float32(x + gap*i)
		c := rl.Color{R: 58, G: 52, B: 88, A: 255}
		if i < sung {
			c = colors[i%len(colors)]
			h.shine(left+w/2, y+tall/2, 100, 60, with(c, 0.3))
		}
		wave := func(dx float32) float32 { return 2 * round(float32(math.Sin(float64(dx)/float64(w)*2*math.Pi))*3/2) }
		for dx := float32(-2); dx < w+2; dx += 2 {
			box(left+dx, y+wave(dx)-2, 2, tall+4, ink)
		}
		for dx := float32(0); dx < w; dx += 2 {
			box(left+dx, y+wave(dx), 2, tall, c)
		}
		if i < sung { // a note
			nx, ny := left+w/2, float32(y+4)
			box(nx+2, ny, 2, 14, ink)
			box(nx+4, ny, 4, 4, ink)
			box(nx+8, ny+2, 2, 4, ink)
			box(nx-4, ny+12, 6, 6, ink)
		}
	}
}
