package main

import (
	"fmt"
	"slices"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

const mapHeight = 392 // the bar below tells about the chosen spot

// daytime shows how many trips are left until the night, with the last sign ending at x
// and the feet at y.
func (h *hud) daytime(d core.Day, x, y float32) {
	h.mark("moon", x-6, y, 1, solid, rl.Color{R: 170, G: 190, B: 255, A: 255})
	for i := range core.TripsPerDay {
		c := amber
		if i >= core.TripsPerDay-d.Trips {
			c = with(ivory, 0.4)
		}
		h.mark("sun", x-24-float32(i)*18, y, 1, solid, c)
	}
}

// worldMap shows a world with its road, its spots and the hero on the way.
func (h *hud) worldMap(g *core.Game, m *core.Map, view *scene) {
	h.fine = true
	defer func() { h.fine = false }()
	view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	p, now := &g.Profile, float32(view.now.Seconds())
	picture := mapOf(m.World, p)
	t, painted := h.still(picture)
	h.survey(picture)
	hush := rl.Color{R: 198, G: 194, B: 212, A: 255} // signs and hero come first
	if slices.Contains(tiltedMaps, picture) {        // it has shadows of its own and needs the light
		hush = rl.Color{R: 228, G: 224, B: 234, A: 255}
	}
	if painted {
		rl.DrawTexturePro(t, rl.Rectangle{Width: screenWidth, Height: mapHeight}, rl.Rectangle{Width: screenWidth, Height: mapHeight}, rl.Vector2{}, 0, hush)
		h.openRoad(t, m, rl.Color{R: 236, G: 230, B: 236, A: 255})
		h.mapLife(t, m.World, p, now)
		for _, s := range m.Spots {
			if p.Spot(s) == core.SpotShut { // what stands there lies in the dark
				drawAround(view.shadow, float32(s.At.X), float32(s.At.Y)-14, 150, 130, 0, white(0.85))
			}
		}
	} else {
		plainMap(m.Road)
		x, y, _, left := m.Hero()
		f := view.hero.fig
		drawHero(f.base, loop(f.anim("idle"), view.now, 130*time.Millisecond), x, y+6, left)
	}
	focus := m.Spot().At
	h.shine(float32(focus.X), float32(focus.Y), 150, 120, with(amber, 0.45))
	for i, s := range m.Spots { // they lie by the road, all other signs hang above the heroes
		if s.Stop != nil {
			h.spot(p, m, i)
		}
	}
	_, _, walks, _ := m.Hero()
	if painted && walks {
		h.travellers(t, m, view, p.Together(), hush)
	}
	for i, s := range m.Spots {
		if s.Stop == nil {
			h.spot(p, m, i)
		}
	}
	for _, s := range m.Spots {
		if p.Calls(s) { // somebody blinks with a lamp
			h.shine(float32(s.At.X), float32(s.At.Y)-16, 190, 190, with(gold, 0.15+0.75*float32(int(now*2)%2)))
		}
	}
	if s := m.Spot(); m.Quiet > 0 { // everything holds its breath, and the hero listens
		box(0, 0, screenWidth, mapHeight, with(ink, 0.35))
		rippling(float32(s.Stop.At.X), float32(s.Stop.At.Y), 1)
	}
	h.spotName(p, m)
	if painted && !walks { // at a place nothing lies over them
		h.travellers(t, m, view, p.Together(), hush)
	}

	rl.DrawRectangleGradientV(0, 0, screenWidth, 72, with(ink, 0.8), with(ink, 0))
	h.leave(0.9)
	name := float32(24)
	if done := p.Completion(m.World); done > 0 {
		name = 12 // makes room, the sign of Highbough is close
		c := ivory
		if done == 100 {
			c = gold
		}
		text := fmt.Sprintf(core.TextComplete, done)
		h.text(text, 84, 46, 2, 0, c)
		x := 84 + textWidth(text, 2) + 26
		count := func(sign string, have, all int) { // gold once nothing of it is missing
			c := ivory
			if have == all {
				c = gold
			}
			text := fmt.Sprintf("%d/%d", have, all)
			h.mark(sign, x, 61, 1, solid, c)
			h.text(text, x+13, 46, 2, 0, c)
			x += 13 + textWidth(text, 2) + 20
		}
		count("trophy", p.AchievementsEarned(m.World), len(m.World.Achievements))
		found, all := p.SkillsFound(m.World)
		count("slots", found, all)
		won := 0 // the badge for all bosses in a row, under every rule
		for i := range core.RushRules {
			if p.BestRush(m.World, &core.RushRules[i]) > 0 {
				won++
			}
		}
		if won > 0 {
			count("swords", won, len(core.RushRules))
		}
	}
	h.title(m.ButtonList, m.World.Name, name)
	h.coins(g.Profile, 620, 7)
	h.standing(p, 33)
	h.mapBar(p, m)

	l := m.ButtonList
	if l.Selected < len(m.Spots) { // the hero shows which one, A does what the large button says
		if h.keys {
			h.key("A", 620, 412)
		}
		l.Selected = len(l.Buttons)
	}
	h.selection(l)
}

// travellers are the heroes on the map. Trees and houses in front of the road hide them
// while they walk.
func (h *hud) travellers(t rl.Texture2D, m *core.Map, view *scene, both bool, tint rl.Color) {
	x, y, walks, left := m.Hero()
	now := view.now.Seconds()
	drawAround(view.shadow, x, y+12, 56, 18, 0, rl.White)
	if h.pair.ID == 0 {
		if !have("map_pair") {
			fetch([]string{"map_pair"})
			return
		}
		h.pair = loadTexture("map_pair", rl.FilterPoint)
	}
	step, other := int(now*2)%2, int(now*2+1)%2
	if walks {
		step, other = 2+int(now*9)%4, 2+int(now*9+2)%4
	}
	side, foot := float32(26), int(y)+12
	if left {
		side = -side
	}
	if both { // right behind him
		h.mapPair(1, other, x-side, y, left)
	}
	h.mapPair(0, step, x, y, left)
	if !walks {
		return
	}
	h.cover(t, core.Rect{X: int32(x) - 60, Y: int32(y) - 50, W: 120, H: 72}, foot, tint)
}

// mapPair draws one of the two heroes on a map, see art/walk.py.
func (h *hud) mapPair(who, step int, x, y float32, left bool) {
	const wide, high, mid, feet = 76, 70, 48, 65 // of a picture, and where the one in it stands
	src, at := rl.Rectangle{X: float32(step * wide), Y: float32(who * high), Width: wide, Height: high}, float32(mid)
	if left {
		src.Width, at = -wide, wide-mid
	}
	rl.DrawTextureRec(h.pair, src, rl.Vector2{X: round(x - at), Y: round(y + 12 - feet)}, rl.White)
}

// stampMap draws one of the small pictures of the map around x, y.
func stampMap(t rl.Texture2D, src rl.Rectangle, x, y float32, left bool, tint rl.Color) {
	w, height := src.Width*pixel, src.Height*pixel
	src = rl.Rectangle{X: src.X * mapFine, Y: src.Y * mapFine, Width: src.Width * mapFine, Height: src.Height * mapFine}
	if left {
		src.Width = -src.Width
	}
	rl.DrawTexturePro(t, src, rl.Rectangle{X: round(x - w/2), Y: round(y - height/2), Width: w, Height: height}, rl.Vector2{}, 0, tint)
}

// mapLife is what moves on a map.
type mapLife struct {
	smoke  []rl.Vector2
	drift  float32 // where the wind takes it
	lights []mapLight
}

// mapLives are what moves on the maps: the smoke rises from these chimneys, and these
// lights glow. Every world has something that turns, see mapAxles.
var mapLives = map[string]mapLife{
	"rounds": { // both doors of the bakery, the ship and the caves
		lights: []mapLight{
			{124, 200, 110, 0.4, rl.Color{R: 255, G: 190, B: 110, A: 255}},
			{512, 180, 130, 0.3, rl.Color{R: 150, G: 240, B: 225, A: 255}},
		},
	},
	"smooth": { // the open door and the tents
		lights: []mapLight{
			{282, 206, 100, 0.3, rl.Color{R: 255, G: 236, B: 180, A: 255}},
			{184, 262, 110, 0.25, rl.Color{R: 255, G: 224, B: 160, A: 255}},
		},
	},
	"evenfield": { // the soup in front of the second gate
		lights: []mapLight{
			{456, 212, 110, 0.35, rl.Color{R: 255, G: 224, B: 160, A: 255}},
		},
	},
	"yesterday": { // the table and the post office
		lights: []mapLight{
			{480, 292, 140, 0.4, rl.Color{R: 255, G: 210, B: 130, A: 255}},
			{300, 268, 100, 0.3, rl.Color{R: 255, G: 224, B: 160, A: 255}},
		},
	},
	"postoffice": { // the shell and the waiting room
		lights: []mapLight{
			{212, 150, 120, 0.3, rl.Color{R: 255, G: 224, B: 160, A: 255}},
			{480, 156, 120, 0.25, rl.Color{R: 255, G: 210, B: 150, A: 255}},
		},
	},
	"guffaw": { // the tent and the hat with its lamps
		lights: []mapLight{
			{188, 150, 120, 0.3, rl.Color{R: 255, G: 224, B: 150, A: 255}},
			{490, 170, 120, 0.4, rl.Color{R: 224, G: 200, B: 255, A: 255}},
		},
	},
	"bay": { // the lighthouse, and the windows of the town
		lights: []mapLight{
			{132, 92, 110, 0.35, rl.Color{R: 255, G: 224, B: 150, A: 255}},
			{520, 260, 150, 0.25, rl.Color{R: 255, G: 196, B: 120, A: 255}},
		},
	},
	"green": {
		smoke: []rl.Vector2{{X: 435, Y: 242}, {X: 456, Y: 228}}, drift: 22,
		lights: []mapLight{
			{428, 160, 90, 0.35, rl.Color{R: 255, G: 70, B: 170, A: 255}},
			{456, 156, 80, 0.25, rl.Color{R: 60, G: 230, B: 220, A: 255}},
		},
	},
	"depot": { // the lamp of the door, what shines in the aisles and the last drawer
		lights: []mapLight{
			{330, 140, 150, 0.4, rl.Color{R: 255, G: 240, B: 180, A: 255}},
			{552, 130, 120, 0.5, rl.Color{R: 255, G: 180, B: 210, A: 255}},
			{244, 298, 70, 0.7, rl.Color{R: 255, G: 210, B: 120, A: 255}},
		},
	},
	"august": { // the glass house, the lamps of the market and the ship
		smoke: []rl.Vector2{{X: 336, Y: 156}, {X: 372, Y: 150}}, drift: 20,
		lights: []mapLight{
			{578, 146, 120, 0.4, rl.Color{R: 190, G: 255, B: 150, A: 255}},
			{366, 210, 130, 0.6, rl.Color{R: 255, G: 206, B: 130, A: 255}},
			{64, 304, 80, 0.7, rl.Color{R: 255, G: 210, B: 130, A: 255}},
		},
	},
	"dusk": {
		smoke: []rl.Vector2{{X: 354, Y: 112}, {X: 408, Y: 126}}, drift: -34,
		lights: []mapLight{
			{200, 126, 130, 0.5, rl.Color{R: 255, G: 130, B: 190, A: 255}},
			{446, 96, 110, 0.35, rl.Color{R: 200, G: 150, B: 255, A: 255}},
			{126, 290, 80, 0.6, rl.Color{R: 255, G: 200, B: 110, A: 255}},
		},
	},
	"low": {
		smoke: []rl.Vector2{{X: 152, Y: 156}, {X: 208, Y: 150}}, drift: 26,
		lights: []mapLight{
			{32, 56, 130, 0.35, rl.Color{R: 255, G: 240, B: 160, A: 255}},
			{444, 262, 150, 1.3, rl.Color{R: 190, G: 170, B: 255, A: 255}},
			{302, 250, 90, 0.5, rl.Color{R: 190, G: 240, B: 255, A: 255}},
		},
	},
}

type mapLight struct {
	x, y, wide float32
	beat       float64
	color      rl.Color
}

// mapLife draws what moves on the map. The mill turns although there is no wind.
func (h *hud) mapLife(t rl.Texture2D, w *core.World, p *core.Profile, now float32) {
	if at, ok := mapAxles[w.ID]; ok {
		turn := int(now * 6)
		if w.ID == serious && !laughs(w, p) { // nobody there wants to be carried away
			turn = 0
		}
		stampMap(t, mapTurns[turn%len(mapTurns)], at.X*pixel, at.Y*pixel, false, rl.White)
	}
	if draw := onMaps[w.ID]; draw != nil {
		draw(h, p)
	}
	life := mapLives[w.ID]
	for _, top := range life.smoke {
		for k := range 4 {
			age := mod(now*0.28+float32(k)/4+top.X, 1)
			size := 8 + 2*round(6*age)
			box(round((top.X+life.drift*age-size/2)/2)*2, round((top.Y-46*age-size/2)/2)*2, size, size, with(rl.Color{R: 176, G: 164, B: 180, A: 255}, 0.55*(1-age)))
		}
	}
	for _, l := range life.lights {
		h.shine(l.x, l.y, l.wide, l.wide, with(l.color, 0.14+0.12*pulse(l.beat)))
	}
}

// openRoad draws the pale road as far as one can go. The map itself only has the
// dull one. The picture leaves out what stands in front of the road.
func (h *hud) openRoad(t rl.Texture2D, m *core.Map, tint rl.Color) {
	for _, way := range m.Open() {
		for k := range way[1:] {
			a, b := way[k], way[k+1]
			const edge = 6
			x, y := float32(min(a.X, b.X)/pixel-edge), float32(min(a.Y, b.Y)/pixel-edge)
			w, height := float32(max(a.X, b.X)/pixel+edge)-x, float32(max(a.Y, b.Y)/pixel+edge)-y
			rl.DrawTexturePro(t, rl.Rectangle{X: x * mapFine, Y: (mapOpen + y) * mapFine, Width: w * mapFine, Height: height * mapFine},
				rl.Rectangle{X: x * pixel, Y: y * pixel, Width: w * pixel, Height: height * pixel}, rl.Vector2{}, 0, tint)
		}
	}
}

// calm is the color of the places where nobody fights. Their signs are round, those
// of the fights are square, so that nothing depends on the color.
var calm = rl.Color{R: 62, G: 132, B: 236, A: 255}

// spot is the sign of a place: a lock while it is shut, crossed swords where one
// fights, with a check once the boss is beaten, and a round pin where it is quiet.
func (h *hud) spot(p *core.Profile, m *core.Map, i int) {
	s := m.Spots[i]
	x, y := float32(s.At.X), float32(s.At.Y)
	r := s.Sign()
	signX, signY := float32(r.X+r.W/2), float32(r.Y+r.H/2)
	switch state := p.Spot(s); {
	case s.Stop != nil:
		if i != m.Focus && state != core.SpotFound { // the hero halts here, a step larger than the others
			r := 7 + round(pulse(0.6))
			diamond(x, y, r+4, ink)
			diamond(x, y, r, ivory)
		}
		h.find(m.World, p, s, state == core.SpotFound)
	case state == core.SpotShut:
		if i == m.Focus { // the hero stays where they are
			h.corners(core.Rect{X: s.At.X - 34, Y: s.At.Y - 40, W: 68, H: 60})
		}
		h.mark("lock", x, y+8, 2, solid, rl.Color{R: 206, G: 202, B: 226, A: 255})
	case s.Quiet():
		pinTip(signX, signY+15)
		h.quietSign(s, signX, signY, 17)
		if p.Rewards(m.World, s) {
			h.ready(signX+18, signY-14)
		}
	default:
		h.fightSign(signX, signY, 22, state == core.SpotFound)
		if p.Rewards(m.World, s) {
			h.ready(signX-20, signY-16)
		} else if a := s.Area(); a != nil && p.CrumbWaits(a) {
			rl.DrawCircleV(rl.Vector2{X: signX - 20, Y: signY - 16}, 15, ink)
			h.crumb(signX-20, signY-16, 1, rl.White)
		}
		if a := s.Area(); a != nil && p.Wanted(a.ID) {
			h.wanted(signX+20, signY+14)
		}
		if a := s.Area(); a != nil && p.BackDoor(*a) { // the second way in
			if h.behindSign.ID == 0 { // not a still: there is only one of those at a time
				if have("back_door") {
					h.behindSign = loadTexture("back_door", rl.FilterPoint)
				} else {
					fetch([]string{"back_door"})
				}
			}
			if h.behindSign.ID > 0 {
				drawSized(h.behindSign, atlas["back_door"]["idle"][0], signX-22, signY+27, 1, 1, rl.White)
			}
		}
	}
	if s == m.Next {
		pointer(signX, signY-30+round(4*pulse(0.8)))
	}
}

// spotName is the name of the chosen spot. There is only one, so that none lies
// over another.
func (h *hud) spotName(p *core.Profile, m *core.Map) {
	s := m.Spot()
	title := p.Title(s)
	half := textWidth(title, 2) / 2
	x, y := min(max(float32(s.At.X), half+6), 634-half), float32(s.At.Y)+20
	if s.Stop != nil { // above the hero, what lies there stays free
		y -= 80
		for _, other := range m.Spots { // and beside the signs
			r := other.Sign()
			left, right, top := float32(r.X), float32(r.X+r.W), float32(r.Y)
			if other.Stop == nil && p.Spot(other) != core.SpotShut && x+half > left && x-half < right && y+14 > top && y < top+float32(r.H) {
				x = right + half + 6
			}
		}
	}
	h.text(title, x, y, 2, 0.5, ivory)
}

// wanted is a round sign with an exclamation mark: somebody has asked for help there.
func (h *hud) wanted(x, y float32) {
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, 14, ink)
	rl.DrawCircleV(at, 11, gold)
	box(x-2, y-7, 4, 8, ink)
	box(x-2, y+3, 4, 4, ink)
}

// fightSign is a square with crossed swords around x, y.
func (h *hud) fightSign(x, y, r float32, beaten bool) {
	box(x-r-2, y-r-2, 2*r+4, 2*r+4, ink)
	box(x-r, y-r, 2*r, 2*r, amber)
	z := float32(2)
	if r < 20 {
		z = 1
	}
	h.stampMark("swords", x, y, z, ink)
	if beaten {
		h.mark("check", x+r-2, y-r+14, 2, solid, gold)
	}
}

// quietSign is a round sign around x, y with what the place is.
func (h *hud) quietSign(s *core.Spot, x, y, r float32) {
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, r+4, ink)
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, r+2, rl.White)
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, r, calm)
	name := "ship"
	if s.Town() {
		name = "house"
	}
	h.stampMark(name, x, y, 1, rl.White)
}

// pinTip points from a round sign down to its place.
func pinTip(x, y float32) {
	for _, pass := range [...]struct {
		grow float32
		c    rl.Color
	}{{2, ink}, {0, rl.White}} {
		for k := range 6 {
			half := float32(12-2*k) + pass.grow
			box(x-half, y+float32(k)*2, 2*half, 2+pass.grow, pass.c)
		}
	}
}

// stampMark draws a mark with its middle at x, y and without an edge.
func (h *hud) stampMark(name string, x, y, z float32, c rl.Color) {
	m := marks[name]
	h.stamp(rl.Rectangle{X: 1, Y: m.row, Width: m.w, Height: m.h}, round(x-m.w*z/2), round(y-m.h*z/2), z, 0, m.tint(c))
}

// find shows what lies at a stop. Once it was looked at, it only stands there.
func (h *hud) find(w *core.World, p *core.Profile, s *core.Spot, seen bool) {
	x, y, tint := float32(s.Stop.At.X), float32(s.Stop.At.Y), rl.White
	if s.Stop.Listen { // the map has thin rings there, and they move until somebody listened
		if !seen {
			rippling(x, y, 1)
		}
		return
	}
	if seen {
		tint = rl.Color{R: 128, G: 124, B: 150, A: 255} // as dark as the land
	} else {
		h.shine(x, y, 70, 70, with(amber, 0.4+0.3*pulse(0.6)))
	}
	if t, ok := h.still(mapOf(w, p)); ok && mapFinds[s.Key].Width > 0 { // not every map has pictures of them
		if seen {
			stampMap(t, mapFinds[s.Key], x, y, false, tint)
			return
		}
		stampMap(t, mapFresh[s.Key], x, y, false, tint)
		twinkle(x+12, y-12)
		return
	}
	diamond(x, y, 9, ink)
	diamond(x, y, 6, tint)
}

// rippling are rings of sound around x, y that grow and fade.
func rippling(x, y, strong float32) {
	at := rl.Vector2{X: x, Y: y}
	for i := range 3 {
		q := mod(float32(rl.GetTime())*0.45+float32(i)/3, 1)
		rl.DrawRing(at, 6+30*q, 8+32*q, 0, 360, 32, with(ringing, strong*(1-q)))
	}
}

// twinkle is a small star at x, y that comes and goes.
func twinkle(x, y float32) {
	long := 2 * round(5*pulse(0.9))
	if long < 4 {
		return
	}
	box(x-1, y-long, 2, 2*long, rl.White)
	box(x-long, y-1, 2*long, 2, rl.White)
	box(x-3, y-3, 6, 6, rl.White)
}

// pointer is an arrow that shows down to x, y.
func pointer(x, y float32) {
	for _, pass := range [...]struct {
		grow float32
		c    rl.Color
	}{{3, ink}, {0, amber}} {
		g := pass.grow
		box(x-5-g, y-30-g, 10+2*g, 14+2*g, pass.c)
		for k := range 7 {
			half := float32(14 - 2*k)
			box(x-half-g, y-16+float32(k)*2-g, 2*half+2*g, 2+2*g, pass.c)
		}
	}
}

// barWide is the room for words in the bar, beside its three buttons.
const barWide = 280

// fitted is a line that gets a bit smaller if it is wider than there is room.
func (h *hud) fitted(s string, x, y, z, width float32, c rl.Color) {
	if w := textWidth(s, z); w > width {
		z *= width / w
	}
	h.text(s, x, y, z, 0, c)
}

// mapBar tells about the chosen spot. The large button next to it acts.
func (h *hud) mapBar(p *core.Profile, m *core.Map) {
	box(0, mapHeight, screenWidth, screenHeight-mapHeight, rl.Color{R: 24, G: 18, B: 34, A: 255})
	s, a := m.Spot(), m.Spot().Area()
	title := float32(18)
	switch { // the same sign as on the map
	case s.Quiet():
		h.quietSign(s, 34, 411, 12)
		title = 58
	case a != nil:
		h.fightSign(32, 412, 12, false)
		title = 54
	}
	h.fitted(p.Title(s), title, 402, 3, barWide+18-title, ivory)
	switch {
	case s.Stop != nil && p.Spot(s) == core.SpotFound:
		h.paragraph(m.Sight(), 18, 432, 2, 0, barWide, ivory)
	case s.Stop != nil:
		h.paragraph(m.Sight(), 18, 432, 2, 0, barWide, amber)
	case s.Soon:
		h.paragraph(core.TextMoreToCome, 18, 432, 2, 0, barWide, amber)
	case a == nil && p.Spot(s) == core.SpotShut:
		h.paragraph(s.Needs(), 18, 432, 2, 0, barWide, amber)
	case a == nil && s.Town():
		h.text(core.TextQuiet, 18, 434, 2, 0, locked)
		if s.Market {
			h.text(core.TextTrader+", "+core.TextQuests+", "+core.TextSmith, 18, 456, 2, 0, ivory)
		} else if s.Host {
			h.text(core.TextQuests, 18, 456, 2, 0, ivory)
		}
	case a == nil:
		h.fitted(p.Aim(), 18, 432, 2, barWide, locked)
		h.text(p.PartCount(), 18, 454, 2, 0, gold)
	case p.Calls(s): // the story comes first
		h.fitted(p.Aim(), 18, 432, 2, barWide, amber)
	case !p.MayEnter(*a):
		h.paragraph(p.Needs(*a), 18, 432, 2, 0, barWide, amber)
	default:
		if part := core.PartOf(a.ID); part != nil {
			word, c := "The boss has: ", amber
			if p.Has(part) {
				word, c = "Found: ", gold
			}
			if waits := p.Waits(m.World); s == m.Next && waits != "" {
				h.fitted(waits, 18, 432, 2, barWide, amber)
			} else if done, all := p.QuestsIn(a.ID); p.Wanted(a.ID) && p.Has(part) {
				h.fitted(fmt.Sprintf(core.TextQuestsHere, done, all), 18, 432, 2, barWide, gold)
			} else {
				h.fitted(word+part.Name, 18, 432, 2, barWide, c)
			}
		} else {
			h.fitted(p.Aim(), 18, 432, 2, barWide, amber)
		}
		h.mark("target", 27, 471, 1, solid, gold)
		h.text(fmt.Sprintf("%d/%d", p.ChallengesDone(*a), len(a.Challenges)), 42, 456, 2, 0, ivory)
		if found, all := p.Found(a.Set); all > 0 {
			h.mark("slots", 107, 471, 1, solid, hue(a.Color))
			h.text(fmt.Sprintf("%d/%d", found, all), 122, 456, 2, 0, ivory)
		}
		cost := "Free"
		if a.Supplies > 0 {
			cost = "Costs " + strconv.Itoa(a.Supplies)
		}
		h.mark("pack", 191, 471, 1, solid, amber)
		h.text(cost, 205, 456, 2, 0, ivory)
	}

	b := m.Buttons[m.Action()+1]
	h.plate(b.Area)
	h.mark("trophy", float32(b.Area.X)+36, float32(b.Area.Y)+66, 3, solid, gold)

	if i := slices.IndexFunc(m.Buttons, func(b core.Button) bool { return b.Key == core.KeyX }); i >= 0 {
		b, name := m.Buttons[i].Area, m.Buttons[i].Label
		h.plate(b)
		mid := float32(b.X + b.W/2)
		switch name { // the equipment, or somebody who lives there
		case core.TextAnts:
			h.crumb(mid, float32(b.Y)+34, 1.5, rl.White)
		case core.TextLodger:
			h.teacup(2, mid, float32(b.Y)+34, 1)
		case core.TextOldCobalt:
			h.mark("house", mid, float32(b.Y)+52, 2, solid, ivory)
		default:
			h.stampMark("tunic", mid, float32(b.Y)+44, 3, ivory)
			name = ""
			if p.NewSkills() {
				h.text(core.TextNew, mid, float32(b.Y)+64, 2, 0.5, gold)
			}
		}
		h.text(name, mid, float32(b.Y)+62, 2, 0.5, ivory)
	}
	b = m.Buttons[m.Action()]
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y)+4, float32(b.Area.W)-4, float32(b.Area.H)-8
	face, c := ivory, ink
	if b.Disabled {
		face, c = shut, locked
	}
	box(x, y, w, height, face)
	if z := float32(4); textWidth(b.Label, z) > w-12 {
		h.write(b.Label, x+w/2, y+28, 3, 0.5, 0, c)
	} else {
		h.write(b.Label, x+w/2, y+24, z, 0.5, 0, c)
	}
}

// drawHero draws a figure in the size of the map.
func drawHero(t rl.Texture2D, f frame, x, y float32, left bool) {
	const z = 1.25
	src, at := f.source(), x+f.Left*z
	if left {
		src.Width, at = -src.Width, x-(f.Left+f.W)*z
	}
	rl.DrawTexturePro(t, src, rl.Rectangle{X: at, Y: y + f.Top*z, Width: f.W * z, Height: f.H * z}, rl.Vector2{}, 0, rl.White)
}

// plainMap stands in as long as the painted one is not there: a meadow with the
// road.
func plainMap(road []core.Point) {
	box(0, 0, screenWidth, mapHeight, rl.Color{R: 46, G: 92, B: 62, A: 255})
	for _, c := range [...]struct {
		width float32
		color rl.Color
	}{{16, rl.Color{R: 92, G: 66, B: 48, A: 255}}, {10, rl.Color{R: 214, G: 178, B: 118, A: 255}}} {
		for k := range road[1:] {
			a, b := road[k], road[k+1]
			from, to := rl.Vector2{X: float32(a.X), Y: float32(a.Y)}, rl.Vector2{X: float32(b.X), Y: float32(b.Y)}
			rl.DrawLineEx(from, to, c.width, c.color)
			rl.DrawCircleV(to, c.width/2, c.color)
		}
	}
}
