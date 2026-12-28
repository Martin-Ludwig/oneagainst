package main

import (
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules that are stamped on the floor, see core.Stamps.

// ruleMarks are the signs of the rules. Their shapes differ, so nobody has to read.
var ruleMarks = [...]string{core.SmallSteps: "small", core.NoRepeats: "twice", core.PleaseWait: "hourglass"}

var (
	inkRed = rl.Color{R: 214, G: 48, B: 56, A: 255}
	paper  = rl.Color{R: 255, G: 240, B: 214, A: 255}
	pale   = rl.Color{R: 150, G: 132, B: 140, A: 255} // there was no ink left
)

// Where the stamps lie between the fighters.
const (
	stampX, stampY = 320, 293
	stampW, stampH = 72, 25
	stampFalls     = 130 * time.Millisecond
)

// stamped draws the rules on the floor. The ink dries from the edge to the middle.
func (h *hud) stamped(s *core.Stamps) {
	if s == nil {
		return
	}
	for i := range s.Active {
		a := &s.Active[i]
		x := float32(stampX)
		if len(s.Active) > 1 {
			x += float32(2*i-1) * 58
		}
		size := float32(1)
		if len(s.Active) > 1 {
			size = 0.78
		}
		fall := min(float32(a.Age)/float32(stampFalls), 1)
		z, alpha := size*(1.8-0.8*fall), fall
		wet := inkRed
		if a.Empty {
			wet = pale
		}
		w, tall := stampW*z, stampH*z
		disc := func(share float32, c rl.Color) {
			rl.DrawEllipse(int32(x), stampY, w*share, tall*share, c)
		}
		disc(1.09, with(ink, 0.7*alpha))
		disc(1, with(paper, 0.95*alpha))
		disc(0.93, with(rl.ColorLerp(wet, ink, 0.62), 0.95*alpha)) // where it is dry
		if !a.Empty {
			disc(0.93*max(a.Share(), 0.05), with(wet, alpha))
		}
		h.flatMark(ruleMarks[a.Rule], x, stampY, 3.2*z, with(paper, alpha))
		if out := float32(a.Age-stampFalls) / float32(260*time.Millisecond); out > 0 && out < 1 { // it lands with a thud
			for k := range 10 {
				side := float32(k%2*2 - 1)
				reach := w * (1 + 0.5*smooth(out)) * (0.6 + 0.4*cos(float32(k)))
				box(x+side*reach-3, stampY+tall*0.5*sin(float32(k)*1.7)-14*sin(out*3.1), 6, 6, with(paper, 0.8*(1-out)))
			}
		}
	}
}

// flatMark draws a sign that lies on the floor.
func (h *hud) flatMark(name string, x, y, z float32, c rl.Color) {
	m := marks[name]
	w, tall := m.w*z*1.25, m.h*z*0.62
	lean := float32(0.12) * w // away from the viewer things get narrower
	drawQuad(h.sheet, rl.Rectangle{X: 1, Y: m.row, Width: m.w, Height: m.h}, [4]rl.Vector2{
		{X: x - w/2 + lean, Y: y - tall/2}, {X: x - w/2, Y: y + tall/2}, {X: x + w/2, Y: y + tall/2}, {X: x + w/2 - lean, Y: y - tall/2},
	}, c)
}

// ruling says what the stamp means while it is new, and that an objection was heard.
func (h *hud) ruling(s *core.Stamps) {
	const named, y = 1300 * time.Millisecond, 226
	if s == nil {
		return
	}
	if s.Objected > 0 {
		age := core.ObjectionShown - s.Objected
		c := with(inkRed, 4*float32(s.Objected)/float32(core.ObjectionShown))
		z := 4 * pop(age)
		h.write(core.TextObjection, stampX, y-z*3.5, z, 0.5, 3, rl.ColorLerp(c, with(paper, float32(c.A)/255), 0.25))
		h.seal(s.Lifted, stampX, y+34-50*smooth(float32(age)/float32(core.ObjectionShown)), 15, float32(c.A)/255)
		return
	}
	for i := range s.Active {
		a := &s.Active[i]
		if a.Age < named && !a.Empty {
			h.text(a.Rule.Name(), stampX, y-14+float32(i)*26, 2.5*pop(a.Age), 0.5, with(paper, 4*(1-float32(a.Age)/float32(named))))
		}
	}
}

// seal is the small sign of a rule, on whatever it changes.
func (h *hud) seal(r core.Rule, x, y, size, alpha float32) {
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, size+5, with(ink, alpha))
	rl.DrawCircleV(at, size+3, with(paper, alpha))
	rl.DrawCircleV(at, size+1, with(inkRed, alpha))
	name := ruleMarks[r]
	z := size * 1.6 / marks[name].h
	h.stamp(rl.Rectangle{X: 1, Y: marks[name].row, Width: marks[name].w, Height: marks[name].h}, x-marks[name].w*z/2, y-marks[name].h*z/2, z, 0, with(paper, alpha))
}

// unknown takes the place of a move that the foe hides.
func (h *hud) unknown(x, y, size float32, c rl.Color) {
	alpha := float32(c.A) / 255
	box(x-size/2-4, y-size/2-4, size+8, size+8, with(ink, alpha))
	box(x-size/2-2, y-size/2-2, size+4, size+4, c)
	box(x-size/2, y-size/2, size, size, with(rl.Color{R: 176, G: 156, B: 132, A: 255}, alpha))
	z := size / 12
	h.text(core.TextHidden, x, y-z*3.5, z, 0.5, with(ivory, alpha))
}

// formOf names the form that a foe has taken: it follows the name of its figure.
func formOf(r *core.Run) string {
	for _, s := range signsOf(r) {
		if s.form != "" {
			return s.form
		}
	}
	switch e := &r.Enemy; {
	case e.Form < 0: // it stretches and pulls together
		return "_short"
	case e.Paper != nil && e.Boss && e.Paper.Layers < core.PaperLayers:
		return "_" + strconv.Itoa(e.Paper.Layers)
	case e.Barrel != nil && e.HP*2 < e.MaxHP: // the barrel has a leak
		return "_leak"
	case r.Area.Rescue && r.Outcome == core.Won:
		return "_0"
	case e.Nibbles && e.Carrots < core.CarrotsAtFirst:
		return "_" + strconv.Itoa(e.Carrots)
	case e.Oven != nil:
		if n := (e.Oven.Strokes()*heatForms + core.OvenHeat/2) / core.OvenHeat; n > 0 {
			return "_" + strconv.Itoa(n)
		}
	case e.Ends != nil:
		return mailForm(e.Ends)
	case e.Paint != nil || e.Flag != nil || e.Slosh != nil:
		if n, ok := bayForm(e); ok {
			return "_" + strconv.Itoa(n)
		}
	case e.Hem != nil:
		return hemForm(e)
	case e.Drawers() && e.Size() < core.DrawerSizes:
		return "_" + strconv.Itoa(e.Size())
	}
	return ""
}

// pulls are the poses for the drawers.
var pulls = map[string]string{"claimant_august": "pull_a", "claimant_echo": "pull_e", "claimant_laugh": "pull_l"}

// poseOf names what a foe does that others do not.
func poseOf(r *core.Run) string {
	for _, s := range signsOf(r) {
		if s.pose != "" {
			return s.pose
		}
	}
	switch e := &r.Enemy; {
	case e.Rises():
		return "ovation"
	case e.Hedge != nil || e.Sweater != nil || e.Votes != nil || e.Nodder != nil:
		return nodPose(e)
	case e.Manners != nil:
		return queuePose(e)
	case r.Area.Rescue && r.Outcome == core.Won:
		return "home"
	case e.Barrel != nil && e.Barrel.Aloft > 0:
		return "air"
	case r.Lid != nil && r.Lid.Open:
		return "push"
	case e.Lifts || e.Heaps || e.Nibbles || e.Whistle != nil || r.Lid != nil:
		return hostPose(r)
	case e.Oven != nil || e.Ears != nil:
		return roundsPose(e)
	case e.Sleepy != nil || e.Sand != nil || e.Cloth != nil || e.Trail != nil:
		return yesterdayPose(r)
	case e.Bar.Move == nil && r.Area.ID == "picnic" && lookOf(e.Name).figure == "gnome":
		return "frozen" // as if it had always stood there
	case e.Paint != nil || e.Flag != nil:
		return bayPose(e)
	case e.Rails != nil || e.Ends != nil:
		return mailPose(e)
	case e.Temper != nil || e.Asking != nil:
		return moodPose(e)
	case e.House != nil && e.House.Tips:
		return housePose(e)
	case e.Empty() && r.Pull.Lies():
		return "pull"
	case e.Bar.Move != nil:
		return pulls[e.Bar.Move.Skill.ID]
	}
	return ""
}

// takeForm changes the figure of a foe with several forms.
func (s *scene) takeForm(foe *core.Fighter) {
	name := lookIn(s.visits.Place, foe.Name).figure
	if s.figures[name+s.form] != nil {
		name += s.form
	}
	if fig := s.figure(name); fig != s.foe.fig {
		s.foe.fig, s.foe.ring = fig, ringOf(name)
	}
}

// drawCabinet is where the Archivist files what is wrong with him.
func (s *scene) drawCabinet(foe *core.Fighter) {
	c, fig := foe.Cabinet, s.figures["cabinet"]
	if c == nil || fig == nil || !foe.Alive() {
		return
	}
	const x, y = foeX + 104, groundY - 12
	f := loop(fig.anim("idle"), s.now, 260*time.Millisecond)
	switch {
	case c.Fell:
		f = at(fig.anim("down"), 0.99)
	case c.Open > 0:
		f = at(fig.anim("open"), 0.99)
	}
	drawAround(s.shadow, x, y+1, 110, 24, 0, white(0.7))
	drawFrame(fig.base, f, x+s.foe.x*0.2, y, rl.White)
	if c.Open > 0 {
		s.light(func() { drawAround(s.glow, x, y-60, 150, 150, 0, rl.Fade(gold, 0.35+0.15*pulse(2))) })
	}
}
