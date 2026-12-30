package main

import (
	"strings"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of core/mood.go: the face beside the HP of a foe, how a mood
// goes over to the next one, the question that wants an answer and the two signs at the
// old laugh.

const (
	moodSize  = 48 // twice as large as painted
	faceX     = foeX - 126
	faceY     = 314
	stumbles  = 1500 * time.Millisecond // how long one sees what an answer did
	coinsFly  = 900 * time.Millisecond
	bubbleTop = 128
)

// looks of a face in the picture that art/mood.py paints.
const (
	faceCalm = iota
	faceHalf
	faceGlad
	faceCross
)

var (
	gladHue  = rl.Color{R: 248, G: 200, B: 56, A: 255}
	crossHue = rl.Color{R: 176, G: 168, B: 244, A: 255}
)

// moodFaces is what the hud remembers about the faces between two frames.
type moodFaces struct {
	sheet rl.Texture2D
	face  int
	away  float32 // 0 beside the HP of the foe, 1 above the one that has fallen
	fell  time.Duration
}

// faceOf is how a foe with moods looks right now.
func faceOf(t *core.Temper) int {
	switch {
	case t.Mood == core.Glad:
		return faceGlad
	case t.Mood == core.Cross:
		return faceCross
	case t.Half():
		return faceHalf
	}
	return faceCalm
}

// moodPose names what a foe there does while it loads nothing.
func moodPose(e *core.Enemy) string {
	if a := e.Asking; a != nil {
		switch {
		case a.Reply == core.CostlyReply && a.Age < stumbles:
			return "fallen"
		case a.Reply == core.SmallReply && a.Age < stumbles/2:
			return "stall"
		case a.Asks:
			return "wait"
		case e.Telling() > 0:
			return "ask"
		}
		return ""
	}
	if e.Bar.Move != nil {
		return ""
	}
	if e.Temper.Reversed && e.Temper.Turned < time.Second {
		return "fake"
	}
	return [...]string{faceCalm: "calm", faceHalf: "half", faceGlad: "glad", faceCross: "sour"}[faceOf(e.Temper)]
}

// lingers reports whether a pose goes on although the foe loads a move.
func lingers(pose string) bool {
	return pose == "ask" || pose == "wait" || pose == "stall" || pose == "caught" || pose == "spilled" ||
		pose == "off" || pose == "curve" || pose == "brake" || pose == "quick" || pose == "slow" ||
		pose == "lowers" || pose == "rubs" || pose == "lifts" || pose == "post" || pose == "bobble" || pose == "locks" || pose == "snowed" || pose == "yawn" || pose == "build" || pose == "dry" || pose == "pull" || pose == "tea" || pose == "shock" || pose == "tremble" || pose == "ajar" || pose == "dodge" || pose == "ears" || pose == "tuck" || pose == "wave" || pose == "tickle" ||
		pose == "rises" || pose == "drops" || pose == "wrings" || pose == "swallows" || strings.HasPrefix(pose, "fat_") || strings.HasPrefix(pose, "fetch_")
}

// drawFace draws one of the faces around x, y, z times as large as usual.
func (h *hud) drawFace(face int, x, y, z, alpha float32) {
	if h.moods.sheet.ID == 0 {
		if !have("moods") {
			fetch([]string{"moods"})
			return
		}
		h.moods.sheet = loadTexture("moods", rl.FilterPoint)
	}
	size := moodSize * z
	rl.DrawTexturePro(h.moods.sheet, rl.Rectangle{X: float32(face) * 24, Width: 24, Height: 24},
		rl.Rectangle{X: round(x - size/2), Y: round(y - size/2), Width: size, Height: size}, rl.Vector2{}, 0, white(alpha))
}

// mood keeps the face beside the HP. When a foe falls, the face leaves it and lands on
// the next one.
func (h *hud) mood(r *core.Run) {
	t, m := r.Enemy.Temper, &h.moods
	if t == nil {
		return
	}
	step := rl.GetFrameTime()
	if r.Enemy.Alive() {
		m.fell = 0
		if m.away = approach(m.away, 0, 5, step); m.away < 0.02 {
			m.away = 0
		}
		m.face = faceOf(t)
	} else {
		m.fell += time.Duration(step * float32(time.Second))
		m.away = approach(m.away, 1, 6, step)
	}
	z := float32(1)
	if t.Since < 200*time.Millisecond && t.Mood != core.Calm {
		z = pop(t.Since)
	}
	x, y := faceX+(foeX-faceX)*m.away, faceY-190*m.away-40*m.away*(1-m.away)
	switch now := float32(rl.GetTime()); {
	case m.face == faceGlad:
		y -= 2 * round(1.5*abs(sin(now*6)))
	case m.face == faceCross && t.Since < 500*time.Millisecond:
		x += 2 * round(sin(now*50))
	}
	if m.away > 0.1 && m.face != faceCalm {
		c := gladHue
		if m.face == faceCross {
			c = crossHue
		}
		h.shine(x, y, 130, 130, with(c, 0.6*m.away))
	}
	h.drawFace(m.face, x, y, z, 1)
	if m.face == faceGlad && m.fell > 0 && m.fell < coinsFly {
		h.doubled(float32(m.fell) / float32(coinsFly))
	}
}

// doubled lets two coins jump out of a foe that was beaten in a good mood.
func (h *hud) doubled(age float32) {
	for _, side := range [...]float32{-1, 1} {
		x, y := foeX+side*(26+30*age), 236-float32(84)*sin(age*3)
		h.mark("coin", x, y, 3, solid, with(gold, 4*(1-age)))
	}
}

// question shows what the Straight Man says and what he waits for: a bubble that fills up
// while he asks, and an empty one beside the heroes that runs out until they answer.
func (h *hud) question(e *core.Enemy) {
	a := e.Asking
	const his, theirs = foeX - 104, heroX + 104
	switch told := e.Telling(); {
	case told > 0:
		bubble(his, bubbleTop, 1, white(1))
		bubbleFill(his, bubbleTop, told)
		h.text("?", his, bubbleTop-19, 5.5, 0.5, ink)
	case a.Asks:
		left := a.Waits()
		bubble(his, bubbleTop, 1, gladHue)
		h.text("?", his, bubbleTop-19, 5.5, 0.5, ink)
		c := white(1)
		if left < 0.4 {
			c = rl.ColorLerp(bad, rl.White, pulse(5))
		}
		h.shine(theirs, bubbleTop+18, 150, 130, rl.Fade(gladHue, 0.5))
		bubble(theirs, bubbleTop+18, -1, c)
		bubbleEdge(theirs, bubbleTop+18, left)
	case a.Reply != core.NoReply && a.Age < 700*time.Millisecond:
		alpha := 4 * (1 - float32(a.Age)/float32(700*time.Millisecond))
		if a.Reply == core.Silence {
			bubble(theirs, bubbleTop+18, -1, with(locked, alpha))
			for i := range 3 {
				box(theirs-13+float32(10*i), bubbleTop+16, 6, 6, with(ink, alpha))
			}
			return
		}
		bubble(theirs, bubbleTop+18, -1, with(gladHue, alpha))
		z := 5 * min(pop(a.Age), 1.2)
		h.text("!", theirs, bubbleTop+18-3.5*z, z, 0.5, with(ink, alpha))
	}
}

const (
	bubbleWide = 64
	bubbleHigh = 52
)

// bubble is what somebody says, around x, y. Its tail points to the side of the speaker.
func bubble(x, y, side float32, c rl.Color) {
	dark := with(ink, float32(c.A)/255)
	const w, t = bubbleWide, bubbleHigh
	for i := range 6 { // the tail, in steps like everything else
		k := float32(i)
		box(x+side*(w/2-18+2*k)-7, y+t/2+2*k-1, 14-k*2+3, 5, dark)
	}
	for _, r := range [...]struct {
		grow float32
		c    rl.Color
	}{{3, dark}, {0, c}} {
		g := r.grow
		box(x-w/2+4-g, y-t/2-g, w-8+2*g, t+2*g, r.c)
		box(x-w/2-g, y-t/2+4-g, w+2*g, t-8+2*g, r.c)
	}
	for i := range 5 {
		k := float32(i)
		box(x+side*(w/2-18+2*k)-4, y+t/2+2*k-2, 11-k*2, 3, c)
	}
}

// bubbleFill colors the lower part of a bubble.
func bubbleFill(x, y, share float32) {
	tall := 2 * round((bubbleHigh-8)*share/2)
	box(x-bubbleWide/2+4, y+bubbleHigh/2-4-tall, bubbleWide-8, tall, gladHue)
}

// bubbleEdge runs around a bubble as long as there is time.
func bubbleEdge(x, y, left float32) {
	const w, t, thick = bubbleWide - 8, bubbleHigh - 8, 5
	x, y = x-w/2, y-t/2
	run := left * 2 * (w + t)
	part := func(whole float32) float32 {
		n := min(max(run, 0), whole)
		run -= whole
		return n
	}
	c := rl.Color{R: 214, G: 120, B: 32, A: 255}
	box(x, y, part(w), thick, c)
	box(x+w-thick, y, thick, part(t), c)
	n := part(w)
	box(x+w-n, y+t-thick, n, thick, c)
	n = part(t)
	box(x, y+t-n, thick, n, c)
}

// tempered are the two signs at the old laugh: what a basic attack does to his mood, and
// what a move that costs energy does. At half of his HP the faces change places.
func (h *hud) tempered(t *core.Temper) {
	small, costly := faceGlad, faceCross
	swap := float32(0)
	if t.Reversed {
		swap = smooth(min(float32(t.Turned)/float32(time.Second), 1))
	}
	const top, gap, wide, high = 178, 50, 100, 44
	for i := range 2 {
		y := float32(top + gap*i)
		box(tokenX-wide/2-3, y-high/2-3, wide+6, high+6, with(ink, 0.88))
		edge := with(locked, 0.6)
		if t.Reversed && t.Turned < 2*time.Second {
			edge = rl.ColorLerp(gold, rl.White, pulse(3))
		}
		rl.DrawRectangleLinesEx(rl.Rectangle{X: tokenX - wide/2, Y: y - high/2, Width: wide, Height: high}, 2, edge)
		if i == 0 {
			h.mark("swords", tokenX-30, y+14, 1.6, solid, ivory)
		} else {
			diamond(tokenX-30, y, 16, force)
			box(tokenX-36, y-2, 12, 4, rl.White)
		}
		h.mark("onward", tokenX-4, y+7, 1.4, solid, ivory)
	}
	x, bow := float32(tokenX+26), 22*sin(swap*3.1416)
	h.drawFace(small, x+bow, top+gap*swap, 0.75, 1)
	h.drawFace(costly, x-bow, top+gap*(1-swap), 0.75, 1)
}

// drawCloud is the laugh as long as it hides in the sky.
func (s *scene) drawCloud(t rl.Texture2D, sky rl.Color) {
	now := float32(s.now.Seconds())
	x, y := 322+14*sin(now*0.4)-s.sway*0.5, 118+4*sin(now*0.9)+2*round(abs(sin(now*7))*max(sin(now*0.8), 0)) // now and then it giggles
	rl.DrawTexturePro(t, whole(t), rl.Rectangle{X: round(x - float32(t.Width)/2), Y: round(y - float32(t.Height)/2), Width: float32(t.Width), Height: float32(t.Height)}, rl.Vector2{}, 0, sky)
}

// soured lets the shield of a foe drop when it takes something amiss.
func (s *scene) soured(t *core.Temper) {
	if t == nil {
		s.sour = false
		return
	}
	cross := t.Mood == core.Cross
	if cross && !s.sour && t.Since < 200*time.Millisecond {
		for i := range 7 {
			k := float32(i) - 3
			s.add(particle{x: s.foe.home + 20*k, y: 200 + 6*abs(k), vx: 30 * k, vy: -60, gravity: 620, life: 0.7, size: 8, color: rl.Color{R: 160, G: 208, B: 255, A: 255}})
		}
	}
	s.sour = cross
}
