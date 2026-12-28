package main

import (
	"cmp"
	"fmt"
	"math"
	"slices"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The free roam: the map from above with everybody on it, what the player needs to know
// on top, and the screen before a trip.

// walker is the size of a picture in the sheet of the walking heroes, made by
// art/walk.py, and the point between the feet in it.
var walker = struct{ w, h, x, y float32 }{56, 48, 28, 43}

// sides are the rows of that sheet by the direction somebody looks in.
func side(d core.Point) float32 {
	switch {
	case d.X > 0:
		return 0
	case d.X < 0:
		return 2
	case d.Y > 0:
		return 1
	}
	return 3
}

// leaveRoam lets go of the pictures of the map.
func (h *hud) leaveRoam() {
	for name, t := range h.roam {
		rl.UnloadTexture(t)
		delete(h.roam, name)
	}
}

func (h *hud) roaming(g *core.Game, r *core.Roam, view *scene) {
	if !have(roamPictures...) {
		fetch(roamPictures)
		view.drawMenu(0.35, nil)
		h.text(core.RoamName, 320, 190, 4, 0.5, ivory)
		view.dots(320, 240, 1)
		return
	}
	if len(h.roam) == 0 {
		h.roam = map[string]rl.Texture2D{}
		for _, name := range roamPictures {
			h.roam[name] = loadTexture(name, rl.FilterPoint)
		}
	}
	if r.ShowsMap {
		h.wholeMap(g, r)
		return
	}
	x, y := r.Camera()
	x, y = round(x), round(y)
	rl.DrawTexturePro(h.roam["acres"], rl.Rectangle{X: x / 2, Y: y / 2, Width: screenWidth / 2, Height: screenHeight / 2},
		rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
	h.blades(r, x, y)
	h.folk(g, r, x, y)
	h.sky(r.Weather())
	if r.Outcome != core.Fighting {
		h.roamed(r)
		return
	}
	if r.Speaking() {
		h.say(r.Words)
		return
	}
	if r.Opened == 0 {
		h.roamHUD(r, x, y)
		h.thumb(r.Thumb())
	}
	if r.Burst > 0 {
		h.burst(r)
	}
}

// bladeColors are those of the tall grass, by the set of its area.
var bladeColors = map[string][2]rl.Color{
	"ritual": {{R: 192, G: 212, B: 200, A: 255}, {R: 156, G: 184, B: 176, A: 255}},
	"neon":   {{R: 240, G: 96, B: 208, A: 255}, {R: 96, G: 216, B: 240, A: 255}},
	"fire":   {{R: 255, G: 208, B: 112, A: 255}, {R: 255, G: 168, B: 68, A: 255}},
	"basic":  {{R: 244, G: 236, B: 136, A: 255}, {R: 176, G: 228, B: 104, A: 255}},
}

// blades move where somebody still waits in the grass.
func (h *hud) blades(r *core.Roam, x, y float32) {
	now := float32(rl.GetTime())
	for ty := int32(y) / core.TileSize; ty <= int32(y+screenHeight-1)/core.TileSize; ty++ {
		for tx := int32(x) / core.TileSize; tx <= int32(x+screenWidth-1)/core.TileSize; tx++ {
			at := core.Point{X: tx, Y: ty}
			field := core.FieldAt(at)
			if field == 0 || r.Groups[field] == 0 {
				continue
			}
			colors := bladeColors[core.ZoneAt(at).ID]
			for i := range int32(3) {
				mix := uint32(tx*73856093 ^ ty*19349663 ^ i*83492791)
				bx := float32(tx*core.TileSize) - x + float32(mix%16)*2
				by := float32(ty*core.TileSize) - y + float32(i)*10 + 12
				sway := round(sin(now*2.2+float32(tx)*0.9+float32(ty)*0.5+float32(i))) * 2
				box(round(bx), round(by-6), 2, 8, colors[i%2])
				box(round(bx+sway), round(by-12), 2, 6, colors[i%2])
			}
		}
	}
}

// sky is what the weather does to the light and the air above the map.
func (h *hud) sky(w *core.Weather) {
	now := float32(rl.GetTime())
	drift := func(n int, vx, vy float32, grain func(i int, x, y float32)) {
		for i := range n {
			f := float32(i)
			x := float32(math.Mod(float64(f*97+vx*now*(0.8+0.05*float32(i%9))), screenWidth+40))
			y := float32(math.Mod(float64(f*61+vy*now*(0.8+0.05*float32(i%7))), screenHeight+40))
			if x < 0 {
				x += screenWidth + 40
			}
			if y < 0 {
				y += screenHeight + 40
			}
			grain(i, round(x-20), round(y-20))
		}
	}
	switch w.Key {
	case "rain":
		box(0, 0, screenWidth, screenHeight, rl.Color{R: 20, G: 40, B: 84, A: 70})
		drift(70, -90, 620, func(i int, x, y float32) { box(x, y, 2, 14, rl.Color{R: 176, G: 208, B: 255, A: 110}) })
	case "drought":
		box(0, 0, screenWidth, screenHeight, rl.Color{R: 255, G: 150, B: 40, A: 34})
		drift(34, 60, -26, func(i int, x, y float32) { box(x, y, 4, 2, rl.Color{R: 255, G: 226, B: 160, A: 130}) })
	case "moon":
		box(0, 0, screenWidth, screenHeight, rl.Color{R: 26, G: 22, B: 84, A: 96})
		drift(26, 8, -10, func(i int, x, y float32) {
			box(x, y, 2+2*float32(i%2), 2+2*float32(i%2), with(rl.Color{R: 214, G: 224, B: 255, A: 255}, 0.2+0.5*abs(sin(now+float32(i)))))
		})
	}
}

// folk draws the heroes and everything that stands on the map, from the back to
// the front.
func (h *hud) folk(g *core.Game, r *core.Roam, x, y float32) {
	type one struct {
		foot float32
		draw func()
	}
	var all []one
	var figures []string
	for i := range r.Spots {
		s := &r.Spots[i]
		sx, sy := float32(s.At.X)*core.TileSize+16-x, float32(s.At.Y)*core.TileSize+26-y
		if s.Wide {
			sx += core.TileSize / 2
		}
		if sx < -80 || sx > screenWidth+80 || sy < -20 || sy > screenHeight+120 {
			continue
		}
		who := s.Who
		if s.Kind == core.Guard || s.Kind == core.Fort && r.Phase == core.AtLastFoe {
			who = s.Foe.Name
		}
		stands := who != "" && s.Kind != core.Thing
		if stands {
			figures = append(figures, lookOf(who).figure)
		}
		all = append(all, one{sy, func() {
			switch {
			case s.Kind == core.Crowd: // the last ones are the closest
				for i, at := range crowdAt {
					h.standsSized(who, sx+at[0], sy+at[1], 0.6, time.Duration(i)*170*time.Millisecond)
				}
			case s.Kind == core.Seller:
				h.logs(sx+30, sy)
				h.stands(who, sx, sy)
			case stands:
				h.stands(who, sx, sy)
			case s.Kind == core.Campfire:
				h.campfire(sx, sy, !s.Done)
			case s.Kind == core.Find:
				h.shine(sx, sy-10, 60+20*pulse(0.7), 60+20*pulse(0.7), with(gold, 0.5))
				h.mark("packSmall", sx, sy, 2, solid, amber)
			case s.Kind == core.Fort && r.Phase == core.AtChest:
				h.chest(sx, sy, r.Opened)
			case s.Kind == core.Thing:
				h.lost(s.Who, sx, sy)
			case s.Kind == core.Door:
				h.gateway(sx, sy)
			default:
				h.board(sx, sy, r.Phase == core.AtBoard)
			}
		}})
	}
	h.keepPortraits(figures)
	walks := func(px, py, row float32, tile core.Point) {
		step := float32(0)
		if r.Walked > 0 {
			step = float32(int(r.Walked/(110*time.Millisecond)) % 4)
		}
		fx, fy := round(px-x), round(py-y+10)
		all = append(all, one{fy, func() {
			rl.DrawEllipse(int32(fx), int32(fy-1), 12, 5, with(ink, 0.4))
			rl.DrawTexturePro(h.roam["walkers"], rl.Rectangle{X: step * walker.w, Y: row * walker.h, Width: walker.w, Height: walker.h},
				rl.Rectangle{X: fx - walker.x, Y: fy - walker.y, Width: walker.w, Height: walker.h}, rl.Vector2{}, 0, rl.White)
			if core.FieldAt(tile) > 0 { // up to the knees
				rl.DrawTexturePro(h.roam["acres"], rl.Rectangle{X: (fx + x - 14) / 2, Y: (fy + y - 8) / 2, Width: 14, Height: 5},
					rl.Rectangle{X: fx - 14, Y: fy - 8, Width: 28, Height: 10}, rl.Vector2{}, 0, rl.White)
			}
		}})
	}
	if g.Profile.Together() {
		mx, my := r.MateSpot()
		walks(mx, my, 4+side(r.Mate), r.From)
	}
	hx, hy := r.Spot()
	walks(hx, hy, side(r.Facing), r.At)
	slices.SortStableFunc(all, func(a, b one) int { return cmp.Compare(a.foot, b.foot) })
	for _, o := range all {
		o.draw()
	}
}

// crowdAt is where the first few of a crowd stand, from the back to the front.
var crowdAt = [...][2]float32{{-24, -22}, {6, -26}, {30, -18}, {-10, -4}, {20, 0}}

// logs are the firewood of whoever sells it.
func (h *hud) logs(x, foot float32) {
	x, foot = round(x), round(foot)
	for i, at := range [...][2]float32{{-12, -8}, {0, -8}, {12, -8}, {-6, -18}, {6, -18}} {
		box(x+at[0]-6, foot+at[1]-2, 12, 10, ink)
		box(x+at[0]-4, foot+at[1], 8, 6, rl.Color{R: 214, G: 160, B: 104, A: 255})
		box(x+at[0]-2+float32(i%2)*2, foot+at[1]+2, 2, 2, rl.Color{R: 132, G: 84, B: 56, A: 255})
	}
}

// stands draws a foe that waits, in the pixels of the heroes.
func (h *hud) stands(name string, x, foot float32) { h.standsSized(name, x, foot, 1, 0) }

func (h *hud) standsSized(name string, x, foot, size float32, late time.Duration) {
	l := lookOf(name)
	t, ok := h.portraits[l.figure]
	if !ok {
		if !have(l.figure) { // the browser is still getting it
			fetch([]string{l.figure})
			return
		}
		t = loadTexture(l.figure, rl.FilterPoint)
		h.portraits[l.figure] = t
	}
	idle := atlas[l.figure]["idle"]
	f := idle[int((rl.GetTime()+late.Seconds())/0.15)%len(idle)]
	x, foot = round(x), round(foot)
	rl.DrawEllipse(int32(x), int32(foot-2), 24*size, 7*size, with(ink, 0.4))
	rl.DrawTexturePro(t, f.source(), rl.Rectangle{X: x + f.Left*size, Y: foot + f.Top*size, Width: f.W * size, Height: f.H * size}, rl.Vector2{}, 0, l.tint)
}

// campfire burns until somebody has used it.
func (h *hud) campfire(x, foot float32, burns bool) {
	x, foot = round(x), round(foot)
	wood, dark := rl.Color{R: 132, G: 84, B: 56, A: 255}, rl.Color{R: 74, G: 46, B: 44, A: 255}
	for _, stone := range [...]float32{-16, -10, 6, 12} {
		box(x+stone, foot-4, 6, 6, rl.Color{R: 124, G: 116, B: 132, A: 255})
	}
	box(x-12, foot-6, 24, 4, wood)
	box(x-8, foot-10, 16, 4, dark)
	if !burns {
		return
	}
	h.shine(x, foot-14, 150+20*pulse(2.3), 130, with(amber, 0.55))
	now := float32(rl.GetTime())
	for i := range 5 {
		f := float32(i)
		tall := 14 + 8*sin(now*9+f*1.9) - 3*abs(f-2)
		at := x - 10 + f*4
		box(at, foot-10-round(tall/2)*2, 4, round(tall/2)*2, amber)
		if i > 0 && i < 4 {
			box(at, foot-10-round(tall/4)*2, 4, round(tall/4)*2, gold)
		}
	}
}

func (h *hud) board(x, foot float32, fresh bool) {
	x, foot = round(x), round(foot)
	wood, dark := rl.Color{R: 150, G: 98, B: 62, A: 255}, rl.Color{R: 74, G: 46, B: 44, A: 255}
	box(x-20, foot-34, 4, 34, dark)
	box(x+16, foot-34, 4, 34, dark)
	box(x-26, foot-44, 52, 28, dark)
	box(x-24, foot-42, 48, 24, wood)
	for i := range 3 {
		box(x-20+float32(i)*14, foot-38+float32(i%2)*4, 10, 12, ivory)
	}
	if fresh {
		h.text("!", x, foot-72-4*pulse(1), 3, 0.5, gold)
	}
}

// chestSize is a cell in the sheet made by art/chest.py, with the middle of the floor.
var chestSize = struct{ w, h, x, y float32 }{112, 112, 56, 94}

// chest stands there shut, and opens in opened.
func (h *hud) chest(x, foot float32, opened time.Duration) {
	x, foot = round(x), round(foot)
	t := float32(opened) / float32(time.Second)
	lift := smooth((t - 0.35) / 0.55) // it shakes first
	if opened > 0 && t < 0.35 {
		x += round(2 * sin(t*70))
	}
	h.shine(x, foot-22, 190+30*pulse(0.6)+190*lift, 120+150*lift, with(gold, 0.45+0.4*lift))
	rl.DrawEllipse(int32(x), int32(foot-4), 42, 15, with(ink, 0.45))
	sheet := h.roam["chest"]
	frames := float32(sheet.Width) / chestSize.w
	at := float32(int(lift * (frames - 1)))
	rl.DrawTexturePro(sheet, rl.Rectangle{X: at * chestSize.w, Width: chestSize.w, Height: chestSize.h},
		rl.Rectangle{X: x - chestSize.x, Y: foot - chestSize.y, Width: chestSize.w, Height: chestSize.h}, rl.Vector2{}, 0, rl.White)
	if lift == 0 { // a glint wanders over it now and then
		if g := float32(math.Mod(rl.GetTime(), 2.6)); g < 0.5 {
			h.shine(x-26+g*100, foot-34, 34*sin(g*2*rl.Pi), 34*sin(g*2*rl.Pi), rl.White)
		}
		return
	}
	// Light comes out of it, and everything that glitters.
	rl.BeginBlendMode(rl.BlendAdditive)
	for i := range 7 {
		turn := (float32(i)-3)*0.27 + 0.06*sin(t*2+float32(i))
		long, wide := 250*lift, 0.05+0.03*sin(t*3+float32(i)*2)
		tip := func(a float32) rl.Vector2 { return rl.Vector2{X: x + sin(a)*long, Y: foot - 40 - cos(a)*long} }
		rl.DrawTriangle(tip(turn+wide), tip(turn-wide), rl.Vector2{X: x, Y: foot - 34}, with(gold, 0.22*lift))
	}
	rl.EndBlendMode()
	for i := range 26 {
		f := float32(i)
		age := t - 0.6 - 0.035*f
		if age <= 0 {
			continue
		}
		px := x + sin(f*2.4)*(18+70*age)
		py := foot - 44 - (150+40*sin(f*1.7))*age + 170*age*age
		if py > foot+18 {
			continue
		}
		c := [...]rl.Color{gold, amber, rl.White}[i%3]
		size := float32(4 + 2*(i%2))
		box(round(px)-1, round(py)-1, size+2, size+2, ink)
		box(round(px), round(py), size, size, c)
	}
}

// lost is something that lies around and waits to be picked up.
func (h *hud) lost(thing string, x, foot float32) {
	x, foot = round(x), round(foot-2-4*pulse(0.8))
	h.shine(x, foot-10, 70+16*pulse(0.8), 70+16*pulse(0.8), with(gold, 0.6))
	switch thing {
	case "stone": // with a flower on it
		box(x-12, foot-14, 24, 14, ink)
		box(x-8, foot-18, 16, 18, ink)
		box(x-10, foot-12, 20, 10, rl.Color{R: 150, G: 158, B: 176, A: 255})
		box(x-6, foot-16, 12, 14, rl.Color{R: 190, G: 198, B: 212, A: 255})
		box(x-2, foot-14, 4, 10, rl.Color{R: 240, G: 90, B: 110, A: 255})
		box(x-4, foot-12, 8, 6, rl.Color{R: 240, G: 90, B: 110, A: 255})
		box(x-2, foot-10, 4, 2, gold)
	case "button":
		box(x-8, foot-20, 16, 20, ink)
		box(x-10, foot-18, 20, 16, ink)
		box(x-8, foot-16, 16, 12, ivory)
		box(x-6, foot-18, 12, 16, ivory)
		for _, d := range [...][2]float32{{-4, -14}, {2, -14}, {-4, -8}, {2, -8}} {
			box(x+d[0], foot+d[1], 2, 2, ink)
		}
	case "letter": // of tubes that still glow
		c := rl.Color{R: 255, G: 110, B: 214, A: 255}
		box(x-10, foot-24, 20, 26, ink)
		box(x-6, foot-22, 4, 20, c)
		box(x-2, foot-22, 8, 4, c)
		box(x-2, foot-14, 6, 4, c)
		box(x-2, foot-6, 8, 4, c)
	}
}

// gateway is a door that stands there without a house.
func (h *hud) gateway(x, foot float32) {
	x, foot = round(x), round(foot)
	frame, wood := rl.Color{R: 214, G: 226, B: 160, A: 255}, rl.Color{R: 96, G: 156, B: 84, A: 255}
	h.shine(x, foot-24, 110, 110, with(gold, 0.3+0.2*pulse(0.6)))
	box(x-18, foot-54, 36, 54, ink)
	box(x-16, foot-52, 32, 52, frame)
	box(x-12, foot-48, 24, 48, ink)
	box(x-10, foot-46, 20, 46, wood)
	box(x-8, foot-42, 7, 16, with(ink, 0.35))
	box(x+1, foot-42, 7, 16, with(ink, 0.35))
	box(x+4, foot-22, 4, 4, gold)
}

// thumb shows the stick under the finger, as long as it is on the picture.
func (h *hud) thumb(s *core.Stick) {
	if s == nil {
		return
	}
	x, y := float32(s.From.X), float32(s.From.Y)
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, core.StickReach+8, with(ink, 0.3))
	rl.DrawRing(at, core.StickReach+4, core.StickReach+8, 0, 360, 40, with(ivory, 0.6))
	rl.DrawCircleV(rl.Vector2{X: float32(s.To.X), Y: float32(s.To.Y)}, 20, with(ivory, 0.6))
}

// roamHUD is what lies over the map while the hero walks.
func (h *hud) roamHUD(r *core.Roam, x, y float32) {
	dark := with(ink, 0.62)
	rl.DrawRectangleGradientV(0, 0, screenWidth, 90, dark, with(ink, 0))
	if !r.Offers() { // they would lie on the button
		for _, at := range r.Aims() {
			h.pointer(float32(at.X)*core.TileSize+16-x, float32(at.Y)*core.TileSize+8-y)
		}
	}
	h.leave(0.9)
	h.text(r.Goal(), 320, 12, 2, 0.5, ivory)
	h.life(r, 320, 36)
	h.mark("path", 602, 50, 2, solid, ivory)
	if h.keys {
		h.key("X", 602, 66)
	}
	const shown = 2200 * time.Millisecond
	if r.ZoneAge < shown {
		h.text(r.Zone().Place, 320, 140, 4, 0.5, with(ivory, 4*(1-float32(r.ZoneAge)/float32(shown))))
	}
	if r.Offers() {
		b := r.Buttons[0]
		if s := r.Beside(); s != nil {
			name := s.Who
			if b.Label == core.TextFightFoe {
				name = s.Foe.Name
			}
			h.text(name, 320, 364, 3, 0.5, ivory)
		}
		h.action(b.Label, b.Area, !b.Disabled)
		if h.keys {
			h.key("A", float32(b.Area.X+b.Area.W)-14, float32(b.Area.Y)+16)
		}
	}
}

// aim is what the large map has as its headline.
func aim(r *core.Roam) string {
	if r.Phase != core.OnQuests {
		return r.Goal()
	}
	return aimOf(r.Trip)
}

func aimOf(t *core.Trip) string {
	done, all := t.QuestsDone()
	return "Quests " + strconv.Itoa(done) + "/" + strconv.Itoa(all)
}

// life is a bar with the HP, and the level beside it.
func (h *hud) life(r *core.Roam, x, y float32) {
	const w = 180
	c := good
	if r.HP*10 < r.MaxHP*3 {
		c = bad
	}
	box(x-w/2-3, y-3, w+6, 20, ink)
	box(x-w/2, y, w, 14, hollow)
	box(x-w/2, y, round(w*float32(r.HP)/float32(r.MaxHP)), 14, c)
	h.text(strconv.Itoa(r.HP), x, y, 2, 0.5, rl.White)
	h.text("Level "+strconv.Itoa(r.Level), x-w/2-14, y, 2, 1, ivory)
	burn, fires := r.Fires()
	for i := range fires {
		c := amber
		if i >= burn {
			c = hollow
		}
		at := x + w/2 + 24 + float32(i)*20
		diamond(at, y+7, 9, ink)
		diamond(at, y+7, 6, c)
	}
}

// pointer shows the way to a place: an arrow at the edge as long as one does not see it.
func (h *hud) pointer(x, y float32) {
	const edge = 34
	bob := 4 * pulse(1.2)
	if x > 0 && x < screenWidth && y > 40 && y < screenHeight {
		rl.DrawPoly(rl.Vector2{X: x, Y: y - 66 - bob}, 3, 13, 90, ink)
		rl.DrawPoly(rl.Vector2{X: x, Y: y - 66 - bob}, 3, 9, 90, gold)
		return
	}
	dx, dy := x-screenWidth/2, y-screenHeight/2
	k := min((screenWidth/2-edge)/max(abs(dx), 1), (screenHeight/2-90)/max(abs(dy), 1))
	n := float32(math.Hypot(float64(dx), float64(dy)))
	dx, dy = dx/n, dy/n
	px, py := screenWidth/2+(x-screenWidth/2)*k, screenHeight/2+(y-screenHeight/2)*k
	head := func(long, wide float32, c rl.Color) {
		rl.DrawTriangle(rl.Vector2{X: px + dx*long, Y: py + dy*long}, rl.Vector2{X: px - dx*long*0.7 + dy*wide, Y: py - dy*long*0.7 - dx*wide},
			rl.Vector2{X: px - dx*long*0.7 - dy*wide, Y: py - dy*long*0.7 + dx*wide}, c)
	}
	head(25+bob, 17, ink)
	head(18+bob, 11, gold)
}

// burst closes in before a fight.
func (h *hud) burst(r *core.Roam) {
	t := 1 - float32(r.Burst)/float32(core.BurstShown)
	if t < 0.4 { // two flashes
		box(0, 0, screenWidth, screenHeight, with(rl.White, 0.6*pulseAt(t/0.2)))
		return
	}
	in := smooth((t - 0.4) / 0.5)
	for i := range 8 { // bars from both sides
		w := in * screenWidth
		at := float32(0)
		if i%2 == 1 {
			at = screenWidth - w
		}
		box(at, float32(i)*60, w, 60, ink)
	}
}

// pulseAt goes up and down once from one whole number to the next.
func pulseAt(t float32) float32 { return abs(sin(t * rl.Pi)) }

// wholeMap shows everything at once.
func (h *hud) wholeMap(g *core.Game, r *core.Roam) {
	h.keepPortraits(nil)
	t := h.roam["acres"]
	rl.DrawTexturePro(t, whole(t), rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
	const scale = float32(screenWidth) / core.RoamW
	place := func(p core.Point) (x, y float32) { return (float32(p.X) + 0.5) * scale, (float32(p.Y) + 0.5) * scale }
	for i := range r.Spots {
		s := &r.Spots[i]
		x, y := place(s.At)
		switch {
		case s.Kind == core.Campfire && !s.Done:
			h.campfire(x, y+6, true)
		case s.Kind == core.Guard:
			h.mark("lock", x+scale/2, y+12, 1.5, solid, ivory)
		case s.Kind == core.Thing:
			diamond(x, y, 8, ink)
			diamond(x, y, 5, gold)
		case s.Kind == core.Door:
			h.mark("door", x, y+12, 1.5, solid, ivory)
		case s.Kind == core.Crowd, s.Kind == core.Stray, s.Kind == core.Seller:
			h.text("?", x, y-14, 3, 0.5, ivory)
		}
	}
	for _, at := range r.Aims() {
		x, y := place(at)
		h.mark("star", x, y+14, 2+0.5*pulse(1), solid, gold)
	}
	x, y := r.Spot()
	x, y = x*screenWidth/(core.RoamW*core.TileSize), y*screenWidth/(core.RoamW*core.TileSize)
	q := pulse(1.5)
	rl.DrawCircle(int32(x), int32(y), 10+3*q, ink)
	rl.DrawCircle(int32(x), int32(y), 7+3*q, rl.White)
	rl.DrawCircle(int32(x), int32(y), 4+2*q, rl.Color{R: 220, G: 50, B: 60, A: 255})

	rl.DrawRectangleGradientV(0, 0, screenWidth, 84, with(ink, 0.8), with(ink, 0))
	h.leave(0.9)
	h.text(aim(r), 320, 12, 3, 0.5, ivory)
	if w := r.Weather(); r.Phase != core.OnQuests {
		h.text(w.Name+": "+w.Text, 320, 48, 2, 0.5, gold)
		return
	}
	// Who wants what, below each other, where the map has only trees.
	top := screenHeight - 4 - 20*float32(len(r.Jobs))
	box(0, top, screenWidth, screenHeight-top, with(ink, 0.7))
	for i := range r.Jobs {
		c := ivory
		if r.Jobs[i].Step == core.JobDone {
			c = locked
		}
		h.text(r.Jobs[i].Text(), 320, top+4+float32(i)*20, 2, 0.5, c)
	}
}

// roamed is the end of the trip.
func (h *hud) roamed(r *core.Roam) {
	box(0, 0, screenWidth, screenHeight, with(ink, 0.82))
	facts := fmt.Sprintf("%s   %d foes   Level %d", core.Clock(r.Time), r.Beaten, r.Level)
	if r.Outcome == core.Lost {
		h.text(core.TextRoamLost, 320, 110, 6, 0.5, rl.White)
		h.text(facts, 320, 200, 3, 0.5, ivory)
		h.text(core.TextRoamKept, 320, 250, 2, 0.5, locked)
	} else {
		h.haul(r.Haul, facts)
	}
	h.action(r.Buttons[0].Label, r.Buttons[0].Area, true)
	h.selection(r.ButtonList)
}

// haul lists what was in the chest.
func (h *hud) haul(l core.Haul, facts string) {
	h.text(core.TextRoamWon, 320, 24, 6, 0.5, rl.White)
	h.text(facts, 320, 88, 2, 0.5, locked)
	for i, t := range [...][2]string{
		{strconv.Itoa(l.Gold), "Gold"}, {strconv.Itoa(l.Scrap), "Scrap"}, {strconv.Itoa(l.Tins), "Lunch tins"}, {strconv.Itoa(l.XP), "Rank XP"},
	} {
		x := 24 + float32(i)*150
		box(x, 124, 142, 80, with(rl.White, 0.08))
		h.text("+"+t[0], x+71, 134, 4, 0.5, gold)
		h.text(t[1], x+71, 176, 2, 0.5, ivory)
	}
	if l.RankUp != "" {
		h.text(l.RankUp, 320, 216, 2, 0.5, gold)
	}
	switch s := l.Skill; {
	case s != nil:
		h.shine(320, 312, 640, 220, with(gold, 0.35+0.15*pulse(0.7)))
		box(24, 248, 592, 124, ink)
		box(26, 250, 588, 120, rl.Color{R: 78, G: 64, B: 92, A: 255})
		h.framed(s, 0, 84, 310, 80, 3, hue(s.Color), rl.White)
		h.text(s.Name, 142, 262, 4, 0, rl.ColorLerp(hue(s.Color), rl.White, 0.3))
		h.paragraph(core.TextUnlockAt, 142, 308, 2, 0, 460, ivory)
	case l.Chance > 0:
		h.text(fmt.Sprintf(core.TextNextChance, l.Chance), 320, 296, 2, 0.5, ivory)
	default:
		h.text(core.TextChestAll, 320, 296, 2, 0.5, ivory)
	}
}

// acresGate is where a trip begins: the weather, its rule and what the chest may hold.
func (h *hud) acresGate(g *core.Game, m *core.AcresGate, view *scene) {
	view.drawMenu(0.35, nil)
	h.sky(m.Weather)
	box(0, 0, screenWidth, screenHeight, with(ink, 0.5))
	h.leave(0.9)
	h.text(core.RoamName, 320, 20, 5, 0.5, rl.White)
	last := len(m.Buttons) - 1
	skills := 0
	if m.Trip == nil {
		skills = len(core.Weathers)
		for i := range skills {
			b, w := m.Buttons[i], &core.Weathers[i]
			x, y := h.slab(b.Area, w == m.Weather)
			h.text(b.Label, x+float32(b.Area.W)/2, y+24, 3, 0.5, ivory)
		}
		h.text(m.Weather.Text, 320, 156, 2, 0.5, gold)
	} else {
		h.text(m.Weather.Name+": "+m.Weather.Text, 320, 88, 2, 0.5, gold)
		h.text(fmt.Sprintf("Level %d   %s", m.Trip.Level, aimOf(m.Trip)), 320, 130, 3, 0.5, ivory)
	}
	for i, id := range m.Weather.Skills {
		s := g.Profile.View(core.SkillByID(id))
		a := m.Buttons[skills+i].Area
		x, y := h.slab(a, false)
		h.framed(s, 0, x+36, y+36, 48, 2, hue(s.Color), rl.White)
		h.paragraph(s.Name, x+70, y+22, 3, 0, float32(a.W)-104, rl.ColorLerp(hue(s.Color), rl.White, 0.3))
		below := h.paragraph(s.Text, x+12, y+68, 2, 0, float32(a.W)-24, ivory)
		if s.Passive != nil {
			h.mark("star", x+19, below+20, 1.5, solid, gold)
			h.paragraph(s.Passive.Text, x+34, below+2, 2, 0, float32(a.W)-46, gold)
		}
		if g.Profile.Owns(id) {
			h.mark("star", x+float32(a.W)-20, y+30, 2, solid, gold)
		} else {
			h.infoSign(x+float32(a.W)-20, y+22, 12)
		}
	}
	luck := core.TextChestAll
	if m.Chance > 0 {
		luck = fmt.Sprintf(core.TextChestLuck, m.Chance)
	}
	size := core.TextShortTrip
	if m.Long {
		size = core.TextLongTrip
	}
	h.text(size, 320, 346, 2, 0.5, gold)
	h.text(luck, 320, 366, 2, 0.5, ivory)
	h.action(m.Buttons[last-1].Label, m.Buttons[last-1].Area, false)
	h.action(m.Buttons[last].Label, m.Buttons[last].Area, true)
	h.selection(m.ButtonList)
}
