package main

import (
	"math"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of the place where everything lands twice, see core/yesterday.go:
// what is still on the way to either side, and what the bosses there make of it.

var (
	oursPost = rl.Color{R: 255, G: 233, B: 168, A: 255}
	hisPost  = rl.Color{R: 169, G: 184, B: 255, A: 255}
	moonlit  = rl.Color{R: 255, G: 240, B: 176, A: 255}
	unlit    = rl.Color{R: 106, G: 98, B: 136, A: 255}
	linen    = rl.Color{R: 244, G: 236, B: 220, A: 255}
	weave    = rl.Color{R: 152, G: 188, B: 208, A: 255}
	weaves   = rl.Color{R: 60, G: 108, B: 152, A: 255}
	goblet   = rl.Color{R: 224, G: 200, B: 255, A: 255}
)

var (
	envelope = [...]string{
		"wwwwwwwww",
		"ww     ww",
		"w w   w w",
		"w  www  w",
		"w       w",
		"wwwwwwwww"}
	moon = [...]string{
		"   www   ",
		"  www    ",
		" www     ",
		" www     ",
		" wwww   w",
		"  wwwwww ",
		"   wwww  "}
	glass = [...]string{
		"wwwwwww",
		"w     w",
		"wwwwwww",
		" wwwww ",
		"  www  ",
		"   w   ",
		"   w   ",
		" wwwww "}
	tipped = [...]string{
		"",
		"",
		"",
		"w  wwwww",
		"w wwww w",
		"wwwwww w",
		"w wwww w",
		"w  wwwww"}
	bell = [...]string{
		"      ww      ",
		"    wwwwww    ",
		"   wwwwwwww   ",
		"   wwwwwwww   ",
		"   wwwwwwww   ",
		"  wwwwwwwwww  ",
		"  wwwwwwwwww  ",
		" wwwwwwwwwwww ",
		"wwwwwwwwwwwwww",
		"     wwww     ",
		"      ww      "}
	sun = [...]string{
		"     w     ",
		" w   w   w ",
		"  w     w  ",
		"    www    ",
		"   wwwww   ",
		"ww wwwww ww",
		"   wwwww   ",
		"    www    ",
		"  w     w  ",
		" w   w   w ",
		"     w     "}
	mouth = [...]string{
		"wwwwwwwwwww",
		"w w w w w w",
		"wwwwwwwwwww",
		" wwwwwwwww ",
		" www   www ",
		"  w     w  ",
		"   wwwww   "}
)

// The sign of open post is this large, in pixels of the figures.
const (
	postW, postH = 26, 14
	postApart    = 54 // from one to the next, on the screen
	postsShown   = 3
)

// part is what a pixel of such a sign belongs to.
type part int

const (
	outside part = iota
	edging
	inside
	border
	pointed
)

// postShape says what every pixel is, and for the rim where on the way around it lies.
type postShape [postH][postW]struct {
	part
	turn float32
}

// A round one is ours and points to the foe, an angular one is his and points to the heroes.
var ourPost, hisPosts = shapePost(true), shapePost(false)

func shapePost(ours bool) (s postShape) {
	const r, e = 10.4, 10.2
	drawn := func(x, y int) bool {
		if x < 0 || y < 0 || x >= postW || y >= postH {
			return false
		}
		p := s[y][x].part
		return p != outside && p != edging
	}
	for j := range s {
		for i := range s[j] {
			x, y := float64(i)-12.5, (float64(j)-6.5)*1.75
			var d, turn float64
			if ours {
				d = math.Hypot(x, y) - r
				turn = math.Mod(math.Atan2(x, -y)/(2*math.Pi)+1, 1)
			} else {
				d = max(math.Abs(x), math.Abs(y)) - e
				a, b := min(max(x, -e), e), min(max(y, -e), e)
				switch {
				case math.Abs(y) >= math.Abs(x) && y < 0:
					turn = math.Mod(a/(8*e)+1, 1)
				case math.Abs(x) > math.Abs(y) && x > 0:
					turn = 0.125 + (b+e)/(8*e)
				case math.Abs(y) >= math.Abs(x):
					turn = 0.375 + (e-a)/(8*e)
				default:
					turn = 0.625 + (e-b)/(8*e)
				}
			}
			switch {
			case math.Abs(x) > r && math.Abs(y) < 3.4-1.2*(math.Abs(x)-r) && (x > 0) == ours:
				s[j][i].part = pointed
			case d < -1:
				s[j][i].part = inside
			case d < 1.05:
				s[j][i].part = border
			}
			s[j][i].turn = float32(turn)
		}
	}
	for j := range s {
		for i := range s[j] {
			if s[j][i].part == outside && (drawn(i-1, j) || drawn(i+1, j) || drawn(i, j-1) || drawn(i, j+1)) {
				s[j][i].part = edging
			}
		}
	}
	return s
}

// draw paints a sign with the middle of its upper edge at x, y. The rim closes with share.
// Below the cloth one only sees where it is.
func (s *postShape) draw(x, y, share float32, c rl.Color, covered bool) {
	dull := rl.ColorLerp(c, ink, 0.45)
	color := func(i, j int) rl.Color {
		p := s[j][i]
		if p.part == outside {
			return rl.Color{}
		}
		if covered {
			if (i/3+j/3)%2 == 0 {
				return rl.Color{R: 212, G: 232, B: 240, A: 255}
			}
			return ink
		}
		switch p.part {
		case edging:
			return ink
		case inside:
			return rl.Color{R: c.R/4 + 10, G: c.G/4 + 8, B: c.B/4 + 16, A: 222}
		case border:
			if p.turn >= share {
				return dull
			}
		}
		return c
	}
	left := x - postW*pixel/2
	for j := range s {
		for i := 0; i < postW; {
			from, now := i, color(i, j)
			for i < postW && color(i, j) == now {
				i++
			}
			if now.A > 0 {
				box(left+float32(from)*pixel, y+float32(j)*pixel, float32(i-from)*pixel, pixel, now)
			}
		}
	}
	sketch(envelope[:], x-9, y+8, c)
}

// posts are all moves that will land once more, for both sides.
func (h *hud) posts(hero, foe *core.Fighter) {
	for _, side := range [...]struct {
		f      *core.Fighter
		shape  *postShape
		x, y   float32
		dir    float32
		c      rl.Color
		target float32
	}{{hero, &ourPost, 262, 230, 1, oursPost, foeX}, {foe, &hisPosts, 366, 260, -1, hisPost, heroX}} {
		p := side.f.Post
		if p == nil {
			continue
		}
		for i := range min(len(p.Open), postsShown) {
			side.shape.draw(side.x+side.dir*postApart*float32(i), side.y, p.Open[i].Share(), side.c, side.f.Covered)
		}
		if n := len(p.Open) - postsShown; n > 0 {
			h.text("+"+strconv.Itoa(n), side.x+side.dir*(postApart*postsShown-16), side.y+8, 2, 0.5, side.c)
		}
		const flies = 220 * time.Millisecond // before one sees the number
		if p.Brought > 0 && p.Since < flies {
			q := float32(p.Since) / float32(flies)
			sketch(envelope[:], side.x+(side.target-side.x)*q-9, side.y+8-90*q-60*sin(q*math.Pi)*(1-q), side.c)
		}
	}
}

// mailed draws what lies on the floor there: the cloth over the ring and the post.
func (h *hud) mailed(r *core.Run) {
	if r.Hero.Post == nil || r.Outcome != core.Fighting {
		return
	}
	if c := r.Enemy.Cloth; c != nil {
		const spreads = 260 * time.Millisecond
		q := min(float32(c.Clock)/float32(spreads), 1)
		switch {
		case c.Lies:
			tablecloth(smooth(q))
		case q < 1 && r.Enemy.Cloth.Pulls > 0:
			tablecloth(1 - smooth(q))
		}
	}
	h.posts(&r.Hero, &r.Enemy.Fighter)
}

// tablecloth lies over the ring, as much of it as open says.
func tablecloth(open float32) {
	const top, high = 252, 84
	for y := float32(0); y < high*open; y += pixel {
		v := y / high
		half := 232 + 66*v
		wave := func(u float32) float32 { return u + 0.012*sin(v*22)*u }
		left, right := 320+half*wave(-1), 320+half*wave(1)
		row := int(v * 5)
		box(left-pixel, top+y, right-left+2*pixel, pixel, rl.Color{R: 255, G: 252, B: 244, A: 255})
		if y < pixel || y >= high*open-pixel {
			continue
		}
		for i := range 14 {
			c := linen
			switch i%2 + row%2 {
			case 1:
				c = weave
			case 2:
				c = weaves
			}
			fold := 3 * v * sin(float32(i)*2.7)
			a, b := left+(right-left)*float32(i)/14+fold, left+(right-left)*float32(i+1)/14+3*v*sin(float32(i+1)*2.7)
			if i == 0 {
				a = left
			}
			if i == 13 {
				b = right
			}
			box(round(a), top+y, round(b)-round(a), pixel, c)
		}
	}
}

// flood lets the sea of the blue noon climb up to the feet, over everything that stands there.
func (h *hud) flood(s *core.Sand) {
	if s == nil {
		return
	}
	share := s.Tide()
	const drains = 700 * time.Millisecond
	if s.Waves > 0 && s.Clock < drains { // the wave runs over and goes back
		share = max(share, 1.45*(1-smooth(float32(s.Clock)/float32(drains))))
	}
	t := float32(rl.GetTime())
	top := 334 - 66*share
	for x := float32(0); x < screenWidth; x += pixel {
		y := top + 2*round(2.4*sin(x/26+t*0.9)+1.4*sin(x/11+1-t*1.3))
		if y >= 338 {
			continue
		}
		box(x, y+4, pixel, 338-y-4, rl.Color{R: 44, G: 120, B: 184, A: 150})
		box(x, y, pixel, 4, rl.Color{R: 244, G: 252, B: 255, A: 235})
		if mod(x+30+t*8, 74) < 26 && y+12 < 338 {
			box(x, y+10, pixel, pixel, rl.Color{R: 164, G: 216, B: 240, A: 220})
		}
	}
}

// drawTower is what the prince has built in front of him. A storey falls with each third.
func (s *scene) drawTower() {
	b, fig := s.sand, s.figures["sandtower"]
	if b == nil || fig == nil || b.Whole == 0 {
		return
	}
	const x, y = foeX - 84, groundY + 2
	name, tint := "", rl.White
	switch share := float32(b.HP) / float32(b.Whole); {
	case b.HP == 0 && b.Fell < 900*time.Millisecond:
		name, tint = "down", with(rl.White, 1-smooth(float32(b.Fell)/float32(900*time.Millisecond)))
	case b.HP == 0:
		return
	case share > 0.66:
		name = "idle"
	case share > 0.33:
		name = "two"
	default:
		name = "one"
	}
	up := float32(0)
	if age, _ := b.Built(); b.HP > 0 && age < 160*time.Millisecond {
		up = 10 * (1 - float32(age)/float32(160*time.Millisecond))
	}
	drawAround(s.shadow, x, y, 90, 20, 0, white(0.6))
	drawFrame(fig.base, at(fig.anim(name), 0), x, y+up, tint)
}

// checker is the pattern of the cloth over a sign that does nothing while it lies there.
func checker(x, y, size float32) {
	const n = 5
	z := size / n
	for i := range n {
		for j := range n {
			if (i+j)%2 == 0 {
				box(x-size/2+float32(i)*z, y-size/2+float32(j)*z, z, z, with(weave, 0.9))
			}
		}
	}
}

// yesterdays draws the sign of these bosses between the two.
func (h *hud) yesterdays(r *core.Run) {
	const y = 200 // above the post
	switch e := &r.Enemy; {
	case e.Sleepy != nil:
		for i := range core.YawnsToNap {
			c := unlit
			if i < e.Sleepy.Yawns {
				c = moonlit
			}
			sketch(moon[:], tokenX-37+float32(i)*28, y, c)
		}
		if e.Sleepy.Nap > 0 {
			h.snore(foeX+46, groundY-170)
		}
	case e.Cloth != nil:
		fell := !e.Cloth.Lies && e.Cloth.Pulls > 0 && !e.Cloth.Clean && e.Cloth.Clock < 1200*time.Millisecond
		if !e.Cloth.Lies && !fell && (e.Cloth.Pulls == 0 || e.Cloth.Clock > 1200*time.Millisecond) {
			return
		}
		for i := range 3 {
			rows := glass[:]
			if fell && i == 1 {
				rows = tipped[:]
			}
			sketch(rows, tokenX-33+float32(i)*26, y, goblet)
		}
	case e.Trail != nil && e.Trail.Closed:
		h.bell(r)
	case e.Trail != nil:
		if gift, share := e.Trail.Announced(); gift != core.NoGift {
			h.gift(gift, share, hisPost, ivory)
		} else if left := e.Trail.Laughing(); left > 0 { // a hit answers it
			h.shine(tokenX, giftY, 150, 150, with(gold, 0.4+0.3*pulse(3)))
			h.gift(core.OneLaugh, left, rl.ColorLerp(gold, rl.White, pulse(3)), gold)
		}
	}
}

// giftY is the middle of the sign of a parcel, above the post.
const giftY = 190

// gift shows what the Postmaster fetches, in a ring that closes with share.
func (h *hud) gift(g core.Gift, share float32, edge, c rl.Color) {
	at := rl.Vector2{X: tokenX, Y: giftY}
	rl.DrawCircleV(at, tokenR+6, with(ink, 0.88))
	rl.DrawRing(at, tokenR+1, tokenR+3, 0, 360, 40, with(locked, 0.6))
	rl.DrawRing(at, tokenR+1, tokenR+6, -90, -90+360*min(share, 1), 40, edge)
	switch g {
	case core.OneAugust:
		sketch(sun[:], tokenX-11, giftY-11, c)
	case core.OneLaugh:
		sketch(mouth[:], tokenX-11, giftY-7, c)
	case core.OneBlue:
		h.mark("wave", tokenX, giftY+10, 2, solid, c)
	}
}

// bell is the last button of the finale. It takes the place of all skills.
func (h *hud) bell(r *core.Run) {
	if !r.Enemy.Trail.Opens() || len(r.Buttons) == 0 || r.Fleeing() {
		return
	}
	a := core.BellArea
	x, y, w, high := float32(a.X), float32(a.Y), float32(a.W), float32(a.H)
	h.shine(x+w/2, y+high/2, w*1.2, high*2.4, with(gold, 0.25+0.2*pulse(1)))
	box(x, y, w, high, rl.Color{R: 255, G: 240, B: 192, A: 255})
	box(x+4, y+4, w-8, high-8, rl.Color{R: 92, G: 60, B: 40, A: 255})
	box(x+4, y+4, w-8, 36, rl.Color{R: 116, G: 80, B: 58, A: 255})
	label := r.Buttons[0].Label
	left := x + w/2 - (28+20+textWidth(label, 4))/2
	for i, row := range bell {
		for j, dot := range row {
			if dot == 'w' {
				box(left+float32(j)*pixel*1.5-2, y+high/2-17+float32(i)*pixel*1.5, pixel*1.5, pixel*1.5, gold)
			}
		}
	}
	h.text(label, left+58, y+high/2-15, 4, 0, ivory)
	if h.keys {
		h.key("A", x+w, y+8)
	}
}

// yesterdayPose names what these bosses do that others do not.
func yesterdayPose(r *core.Run) string {
	switch e := &r.Enemy; {
	case e.Sleepy != nil && e.Sleepy.Nap > 0:
		return "nap"
	case e.Sleepy != nil && e.Sleepy.Yawns > 0 && e.Sleepy.Since < 700*time.Millisecond:
		return "yawn"
	case e.Sand != nil && e.Sand.Stare > 0:
		return "stare"
	case e.Sand != nil:
		if age, stands := e.Sand.Built(); stands && age < 700*time.Millisecond {
			return "build"
		}
	case e.Cloth != nil && !e.Cloth.Lies && e.Cloth.Pulls > 0 && e.Cloth.Clock < 500*time.Millisecond:
		return "pulled"
	case e.Trail != nil:
		return trailPose(r, e.Trail)
	}
	return ""
}

func trailPose(r *core.Run, t *core.Trail) string {
	switch g, _ := t.Announced(); {
	case r.Hero.Deeds.Rang:
		return "ring"
	case t.Closed && t.Since < 500*time.Millisecond:
		return "hide"
	case t.Closed:
		return "shut"
	case g != core.NoGift:
		return [...]string{core.OneAugust: "fetch_august", core.OneLaugh: "fetch_laugh", core.OneBlue: "fetch_blue"}[g]
	case !t.Wet():
		return "dry"
	}
	return ""
}

// young reports whether the heroes are children where r takes place.
func young(g *core.Game) bool {
	r, ok := g.Screen.(*core.Run)
	return ok && r.Hero.Post != nil
}

// kids are what the two wear as children.
var kids = [...]string{"hero_child", "partner_child"}
