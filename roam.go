package main

import (
	"cmp"
	"math"
	"slices"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The free roam prototype: the map from above with everybody on it, and what the
// player needs to know on top.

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
	if r.Outcome != core.Fighting {
		h.roamed(r)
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
		if !r.Seen(s) {
			continue
		}
		sx, sy := float32(s.At.X)*core.TileSize+16-x, float32(s.At.Y)*core.TileSize+26-y
		if s.Wide {
			sx += core.TileSize / 2
		}
		if sx < -80 || sx > screenWidth+80 || sy < -20 || sy > screenHeight+120 {
			continue
		}
		foe := s.Kind == core.Guard || s.Kind == core.Champion || s.Kind == core.Fort && r.Phase == core.AtLastFoe
		if foe {
			figures = append(figures, lookOf(s.Foe.Name).figure)
		}
		all = append(all, one{sy, func() {
			switch {
			case foe:
				h.stands(s.Foe.Name, sx, sy)
			case s.Kind == core.Campfire:
				h.campfire(sx, sy, !s.Done)
			case s.Kind == core.Find:
				h.shine(sx, sy-10, 60+20*pulse(0.7), 60+20*pulse(0.7), with(gold, 0.5))
				h.mark("packSmall", sx, sy, 2, solid, amber)
			case r.Phase == core.AtChest:
				h.chest(sx, sy, r.Opened)
			case s.Kind == core.Candle:
				h.candle(sx, sy, s.Done)
			case s.Kind == core.Thicket: // only its grass is there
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
	if g.Profile.Duo() {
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

// stands draws a foe that waits, in the pixels of the heroes.
func (h *hud) stands(name string, x, foot float32) {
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
	f := idle[int(rl.GetTime()/0.15)%len(idle)]
	x, foot = round(x), round(foot)
	rl.DrawEllipse(int32(x), int32(foot-2), 24, 7, with(ink, 0.4))
	rl.DrawTexturePro(t, f.source(), rl.Rectangle{X: x + f.Left, Y: foot + f.Top, Width: f.W, Height: f.H}, rl.Vector2{}, 0, l.tint)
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

// candle stands on its own wax and waits to be lit.
func (h *hud) candle(x, foot float32, lit bool) {
	x, foot = round(x), round(foot)
	box(x-9, foot-6, 18, 6, ink)
	box(x-7, foot-6, 14, 4, ivory)
	box(x-5, foot-24, 10, 20, ink)
	box(x-3, foot-22, 6, 18, ivory)
	box(x+1, foot-22, 2, 18, locked)
	box(x-1, foot-26, 2, 4, ink)
	if lit {
		h.shine(x, foot-30, 120+16*pulse(1.9), 120+16*pulse(1.9), with(amber, 0.6))
		tall := 8 + 2*round(pulse(3))
		box(x-3, foot-26-tall, 6, tall, amber)
		box(x-1, foot-26-tall/2, 2, tall/2, rl.White)
	}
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
	if r.Asking > 0 {
		a := core.Rect{X: 210, Y: 0, W: 220, H: 76}
		box(float32(a.X), 4, float32(a.W), float32(a.H)-8, with(ink, 0.88))
		h.corners(core.Rect{X: a.X - 4, Y: 0, W: a.W + 8, H: a.H})
		h.text(r.Buttons[len(r.Buttons)-1].Label, 320, 24, 4, 0.5, ivory)
		if h.keys {
			h.key("B", float32(a.X+a.W), 14)
		}
	} else {
		h.leave(0.9)
		h.text(r.Goal(), 320, 12, 2, 0.5, ivory)
		h.life(r, 320, 36)
	}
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
		if s := r.Beside(); s != nil && b.Label == core.TextFightFoe {
			h.text(s.Foe.Name, 320, 368, 3, 0.5, ivory)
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
	done, all := r.QuestsDone()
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
	for i := range 3 {
		c := amber
		if i >= r.Fires() {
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
		if s.Kind == core.Campfire && !s.Done {
			h.campfire(x, y+6, true)
		}
		if s.Kind == core.Guard && !s.Done {
			h.mark("lock", x+scale/2, y+12, 1.5, solid, ivory)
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
	h.text(aim(r), 320, 24, 3, 0.5, ivory)
}

// roamed is the end of the trip.
func (h *hud) roamed(r *core.Roam) {
	box(0, 0, screenWidth, screenHeight, with(ink, 0.78))
	head := core.TextRoamWon
	if r.Outcome == core.Lost {
		head = core.TextRoamLost
	}
	h.text(head, 320, 84, 6, 0.5, rl.White)
	for i, line := range [...][2]string{
		{"Time", core.Clock(r.Time)}, {"Foes", strconv.Itoa(r.Beaten)}, {"Level", strconv.Itoa(r.Level)},
	} {
		y := 184 + float32(i)*44
		h.text(line[0], 300, y, 3, 1, locked)
		h.text(line[1], 340, y, 3, 0, ivory)
	}
	h.action(r.Buttons[0].Label, r.Buttons[0].Area, true)
	h.action(r.Buttons[1].Label, r.Buttons[1].Area, false)
	h.selection(r.ButtonList)
}
