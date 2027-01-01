package main

import (
	"math"
	"strings"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The colors of the interface. Nothing depends on
// color alone.
var (
	ink    = rl.Color{R: 18, G: 13, B: 26, A: 255} // the edge around everything
	ivory  = rl.Color{R: 251, G: 239, B: 213, A: 255}
	locked = rl.Color{R: 167, G: 159, B: 176, A: 255}
	gold   = rl.Color{R: 255, G: 211, B: 90, A: 255}
	force  = rl.Color{R: 93, G: 134, B: 214, A: 255}

	amber = rl.Color{R: 255, G: 165, B: 58, A: 255}
	good  = rl.Color{R: 150, G: 255, B: 150, A: 255}
	bad   = rl.Color{R: 255, G: 120, B: 110, A: 255}

	shut   = rl.Color{R: 52, G: 44, B: 64, A: 255}   // a button that does nothing now
	veiled = rl.Color{R: 84, G: 76, B: 98, A: 255}   // what is not there yet
	groove = rl.Color{R: 109, G: 99, B: 120, A: 255} // under a bar of progress
	hollow = rl.Color{R: 74, G: 58, B: 78, A: 255}   // where HP are gone
)

// mark is a sign in the sheet.
type mark struct {
	row, w, h float32
	painted   bool // in its own colors, the one it is drawn with only says how much of it shows
}

// tint is what a sign is drawn with if c was asked for.
func (m mark) tint(c rl.Color) rl.Color {
	if m.painted {
		return rl.Color{R: 255, G: 255, B: 255, A: c.A}
	}
	return c
}

// letter is one of the font: its place in the picture, where it stands and how
// far the next one is.
type letter struct{ x, y, w, h, left, top, next float32 }

// face is the font in one size. A capital is seven times size high.
type face struct {
	size, space float32
	letters     map[rune]letter
}

// style is how a mark is drawn, by its column in the sheet.
type style float32

const (
	solid  style = 0
	line   style = 28
	dotted style = 56
)

// hud draws the interface on top of the scene.
type hud struct {
	sheet, font, glow, skills, gear, vessel, parts, tin rl.Texture2D
	hero, foe                                           watch
	crowded                                             bool                    // something long is said above the hero
	clocked                                             bool                    // the clock of the Jump hangs beside the head of a tall foe
	low                                                 bool                    // the clock leaves room for the button above it, see atonce.go
	closed                                              bool                    // the foe is in his house and there is only a bell
	cups                                                rl.Texture2D            // of the house that falls
	behindSign                                          rl.Texture2D            // the sign of the second way in, on maps
	stillThere                                          rl.Texture2D            // the last slide of the story
	mould                                               rl.Texture2D            // the mould of mould.go
	boats                                               [2]rl.Texture2D         // see parts.go
	fineGear                                            rl.Texture2D            // the equipment, large
	fineSkills                                          rl.Texture2D            // the skills in the size of the buttons of a fight
	galley                                              rl.Texture2D            // the souvenirs in the galley
	stillOf                                             string                  // its name
	feet                                                canvas                  // where everything on the map stands, see mapfront.go
	fine                                                bool                    // signs in the pixels of the map
	pair                                                rl.Texture2D            // the heroes on a map
	signs                                               rl.Texture2D            // on a map, see art/signs.py
	fineSheet                                           rl.Texture2D            // the signs, smoothed
	feetFor                                             string                  // the map it belongs to
	portraits                                           map[string]rl.Texture2D // of the foes on a page of the guide
	moods                                               moodFaces
	roam                                                map[string]rl.Texture2D // the free map while it is played
	faded                                               map[int]float32         // the things on it that hide somebody right now, see fade
	named                                               float32                 // where the name of the foe's move has to end, 0 if there is room, see beside
	dress, costume                                      string                  // what all four buttons show, see display, and the picture that is drawn instead of any now
	peace                                               bool                    // nobody can lose HP, see display
	gallery                                             bool                    // an audience sits above the fight
	dark                                                bool                    // the bar of the foe lies in the dark, see display
	push                                                float32                 // how far the foe stands from its place, see display
	greeting                                            bool                    // the name of a new foe is shown
	hush                                                core.Hush               // what the running fight does not show
	hidden                                              bool                    // the foe does not let anybody see what it loads
	catches                                             bool                    // the house falls, and her moves catch it
	keys                                                bool                    // the player has keys, so they are written on the buttons
}

func newHUD() *hud {
	return &hud{portraits: map[string]rl.Texture2D{}, sheet: loadTexture("ui", rl.FilterPoint), signs: loadTexture("map_signs", rl.FilterPoint), font: loadTexture("font", rl.FilterBilinear), glow: loadTexture("glow", rl.FilterBilinear), skills: loadTexture("skills", rl.FilterPoint), gear: loadTexture("gear", rl.FilterPoint),
		vessel: loadTexture("ship", rl.FilterPoint), parts: loadTexture("parts", rl.FilterBilinear), tin: loadTexture("tin", rl.FilterPoint)}
}

// pulse swings between 0 and 1, so many times a second.
func pulse(hz float64) float32 {
	return float32(0.5 + 0.5*math.Sin(rl.GetTime()*hz*2*math.Pi))
}

// with returns c with its alpha scaled.
func with(c rl.Color, alpha float32) rl.Color {
	c.A = uint8(float32(c.A) * min(max(alpha, 0), 1))
	return c
}

// stamp draws a part of the sheet, z times as large, with a dark edge.
func (h *hud) stamp(src rl.Rectangle, x, y, z, edge float32, c rl.Color) {
	to, sheet := rl.Rectangle{X: x, Y: y, Width: src.Width * z, Height: src.Height * z}, h.sheet
	if h.fine && z > 1 { // as fine as the map below
		if h.fineSheet.ID == 0 {
			h.fineSheet = canvasOf(picture("ui")).smoothed().texture(rl.FilterPoint)
		}
		sheet, src = h.fineSheet, rl.Rectangle{X: src.X * 2, Y: src.Y * 2, Width: src.Width * 2, Height: src.Height * 2}
	}
	rim(sheet, src, to, edge, c)
	rl.DrawTexturePro(sheet, src, to, rl.Vector2{}, 0, c)
}

// rim draws the dark edge that lies below a picture in the color c.
func rim(from rl.Texture2D, src, to rl.Rectangle, edge float32, c rl.Color) {
	if edge <= 0 {
		return
	}
	solid := float32(c.A) / 255 // the edge fades first, it lies below the rest
	dark := with(ink, solid*solid*solid)
	for _, d := range [...]rl.Vector2{{X: -edge, Y: -edge}, {X: edge, Y: -edge}, {X: -edge, Y: edge}, {X: edge, Y: edge}} {
		at := to
		at.X, at.Y = at.X+d.X, at.Y+d.Y
		rl.DrawTexturePro(from, src, at, rl.Vector2{}, 0, dark)
	}
}

// lines breaks s into lines that fit into width.
func lines(s string, z, width float32) []string {
	var out []string
	line := ""
	for word := range strings.FieldsSeq(s) {
		longer := strings.TrimSpace(line + " " + word)
		if line != "" && textWidth(longer, z) > width {
			out, longer = append(out, line), word
		}
		line = longer
	}
	return append(out, line)
}

// paragraph writes s in as many lines as it needs and returns the next y.
func (h *hud) paragraph(s string, x, y, z, align, width float32, c rl.Color) float32 {
	for _, line := range lines(s, z, width) {
		h.text(line, x, y, z, align, c)
		y += 9*z + 2
	}
	return y
}

func round(v float32) float32 { return float32(math.Round(float64(v))) }

// faceFor returns the smallest face that is large enough for size z.
func faceFor(z float32) *face {
	for i := range faces {
		if faces[i].size >= z {
			return &faces[i]
		}
	}
	return &faces[len(faces)-1]
}

// set goes through the letters of s in size z, put gets where each one begins,
// and returns the width.
func set(s string, z float32, put func(l letter, x, scale float32)) float32 {
	f := faceFor(z)
	scale := z / f.size
	var x float32
	var last rune
	for _, r := range s {
		if r == ' ' {
			x += f.space * scale
		} else if l, ok := f.letters[r]; ok {
			x += kerning[[2]rune{last, r}] * z
			put(l, x, scale)
			x += l.next * scale
		}
		last = r
	}
	return x
}

func textWidth(s string, z float32) float32 {
	return set(s, z, func(letter, float32, float32) {})
}

// text writes s in pixels of size z. align is the share of its width to the
// left of x: 0, 0.5 or 1.
func (h *hud) text(s string, x, y, z, align float32, c rl.Color) {
	h.write(s, x, y, z, align, 2, c)
}

// write is text with an edge of its own. If somebody speaks, the name in front gets a color.
func (h *hud) write(s string, x, y, z, align, edge float32, c rl.Color) {
	x, y = round(x-textWidth(s, z)*align), round(y)
	name := core.Speaker(s)
	named, tint := textWidth(name, z), voiceColor(name, c)
	place := func(l letter, at, scale float32) (src, to rl.Rectangle) {
		return rl.Rectangle{X: l.x, Y: l.y, Width: l.w, Height: l.h},
			rl.Rectangle{X: round(x+at) + l.left*scale, Y: y + l.top*scale, Width: l.w * scale, Height: l.h * scale}
	}
	set(s, z, func(l letter, at, scale float32) { // all edges first, so that none covers the letter before
		src, to := place(l, at, scale)
		rim(h.font, src, to, edge, c)
	})
	set(s, z, func(l letter, at, scale float32) {
		src, to := place(l, at, scale)
		color := c
		if at < named-z { // the colon may stand a little closer
			color = tint
		}
		rl.DrawTexturePro(h.font, src, to, rl.Vector2{}, 0, color)
	})
}

// voiceColor is the color of a name in front of a line in the color c. In front of dark
// words, which stand on something light, it is dark too.
func voiceColor(name string, c rl.Color) rl.Color {
	tint, deep := rl.Color{R: 126, G: 180, B: 255, A: 255}, rl.Color{R: 22, G: 56, B: 134, A: 255}
	switch name {
	case core.PartnerName:
		tint, deep = rl.Color{R: 255, G: 146, B: 46, A: 255}, rl.Color{R: 184, G: 76, B: 0, A: 255}
	case core.HeroName:
		tint, deep = rl.Color{R: 206, G: 160, B: 122, A: 255}, rl.Color{R: 108, G: 62, B: 34, A: 255}
	}
	if int(c.R)+int(c.G)+int(c.B) < 3*128 {
		tint = deep
	}
	return with(tint, float32(c.A)/255)
}

// lot is a price tag that hangs from a cord, with its middle at x, y. swing moves
// its lower end. Without a word it shows a coin.
func (h *hud) lot(word string, x, y, swing, alpha float32) {
	const tall = 44
	z := float32(4)
	if len(word) > 2 {
		z = 2
	}
	wide := max(textWidth(word, z)+20, 38)
	paper, edge := rl.Color{R: 252, G: 236, B: 192, A: 255}, rl.Color{R: 92, G: 52, B: 60, A: 255}
	for row := float32(-14); row < tall+2; row += 2 {
		at := round(x + swing*(row+14)/tall)
		w := wide
		switch { // the upper corners are cut
		case row < -2:
			box(at-1, y-tall/2+row, 2, 2, with(gold, alpha))
			continue
		case row < 12:
			w -= 2 * (12 - max(row, 0))
		}
		box(at-w/2-2, y-tall/2+row, w+4, 2, with(edge, alpha))
		if row >= 0 && row < tall {
			box(at-w/2, y-tall/2+row, w, 2, with(paper, alpha))
		}
	}
	box(round(x+swing*0.4)-2, y-tall/2+4, 4, 4, with(edge, alpha))
	if word == "" {
		h.mark("coin", x+swing*0.9, y+tall/2-5, 1.5, solid, with(rl.Color{R: 176, G: 104, B: 32, A: 255}, alpha))
		return
	}
	h.write(word, x+swing*0.8, y+tall/2-8-z*7, z, 0.5, 0, with(edge, alpha))
}

// mark draws a sign centered on x with its foot at y.
func (h *hud) mark(name string, x, y, z float32, how style, c rl.Color) {
	m := marks[name]
	c = m.tint(c)
	left, top := round(x-m.w*z/2), round(y-m.h*z)
	src := rl.Rectangle{X: 1, Y: m.row, Width: m.w, Height: m.h}
	if how != solid { // dark inside
		h.stamp(src, left, top, z, min(z, 3), with(ink, float32(c.A)/255))
		src.X += float32(how)
		h.stamp(src, left, top, z, 0, c)
		return
	}
	h.stamp(src, left, top, z, min(z, 3), c)
}

// shine is a soft light behind something that calls for attention.
func (h *hud) shine(x, y, w, height float32, c rl.Color) {
	rl.BeginBlendMode(rl.BlendAdditive)
	drawAround(h.glow, x, y, w, height, 0, c)
	rl.EndBlendMode()
}

func box(x, y, w, h float32, c rl.Color) {
	rl.DrawRectangleRec(rl.Rectangle{X: x, Y: y, Width: w, Height: h}, c)
}

func diamond(x, y, r float32, c rl.Color) {
	rl.DrawPoly(rl.Vector2{X: x, Y: y}, 4, r, 0, c)
}

// corners frame the button that the confirm key would press.
func (h *hud) corners(a core.Rect) {
	const l, t = 20, 4
	x, y, w, height := float32(a.X)+6, float32(a.Y)+6, float32(a.W)-12, float32(a.H)-12
	for _, pass := range [...]struct {
		grow float32
		c    rl.Color
	}{{2, ink}, {0, rl.White}} {
		g := pass.grow
		for _, cx := range [...]float32{0, 1} {
			for _, cy := range [...]float32{0, 1} {
				box(x+cx*(w-l)-g, y+cy*(height-t)-g, l+2*g, t+2*g, pass.c)
				box(x+cx*(w-t)-g, y+cy*(height-l)-g, t+2*g, l+2*g, pass.c)
			}
		}
	}
}

// keyNames are what is written on the buttons of the handheld.
var keyNames = [...]string{core.KeyL: "L", core.KeyX: "X", core.KeyY: "Y", core.KeyR: "R", core.KeyA: "A", core.KeySelect: "Select", core.KeyUp: "Up"}

// key draws a button of the handheld around x, y: a round one, or a flat one like
// Start and the two on the shoulders. The build for the RG 35 has pictures of them.
func (h *hud) key(name string, x, y float32) {
	if padKey(name, x, y) {
		return
	}
	if len(name) > 1 || name == "L" || name == "R" {
		w := max(textWidth(name, 2)+8, 22)
		box(x-w/2-2, y-11, w+4, 22, ink)
		box(x-w/2, y-9, w, 18, amber)
	} else {
		rl.DrawCircle(int32(x), int32(y), 13, ink)
		rl.DrawCircle(int32(x), int32(y), 11, amber)
	}
	h.write(name, x+1, y-7, 2, 0.5, 0, ink)
}

// frame shows the selected button, but only to those who need it.
func (h *hud) frame(l core.ButtonList) {
	if h.keys && l.Selected < len(l.Buttons) {
		h.corners(l.Buttons[l.Selected].Area)
	}
}

// selection is the frame of a menu, where every button also shows its key.
func (h *hud) selection(l core.ButtonList) {
	h.frame(l)
	h.keySigns(l)
}

// keySigns writes on every button which key presses it. The way back shows its own.
func (h *hud) keySigns(l core.ButtonList) {
	if !h.keys {
		return
	}
	for i, b := range l.Buttons {
		name := keyNames[b.Key]
		if i == l.Selected && b.Area != core.Corner {
			name = "A"
		}
		titled := b.Key == core.KeyR && b.Area.X < 84 && b.Area.Y == 0 // see title
		if name != "" && !b.Disabled && !titled && b.Area.W > 0 {
			h.key(name, float32(b.Area.X+b.Area.W)-keyInset, float32(b.Area.Y)+20)
		}
	}
}

// leave is the way out in the top left corner.
func (h *hud) leave(alpha float32) {
	h.mark("door", 24, 42, 2, solid, with(ivory, alpha))
	if h.keys {
		h.key("B", 54, 32)
	}
}

// trail shows the way through an area: one step per stage, the boss at the end.
func (h *hud) trail(stages, now int, x, y, gap float32, alpha float32) {
	left := x - float32(stages-1)*gap/2
	for i := 1; i <= stages; i++ {
		cx, r, c := left+float32(i-1)*gap, float32(4), groove
		if i <= now {
			c = ivory
		}
		if i == now {
			r, c = 7, amber
		}
		if i == stages {
			diamond(cx, y, 13, with(ink, alpha))
			diamond(cx, y, 10, with(c, alpha))
			continue
		}
		box(cx-r-2, y-r-2, 2*r+4, 2*r+4, with(ink, alpha))
		box(cx-r, y-r, 2*r, 2*r, with(c, alpha))
	}
}
