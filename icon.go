package main

import (
	"cmp"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// cell is the top left corner of a picture in the sheet of the skills.
type cell struct{ x, y float32 }

// The size of the pictures in the sheet.
const (
	skillCell  = 48
	statusCell = 16
	skillRow   = 12 // pictures in a row
	fineRow    = 42 // and in a row of the fine sheet
)

// skillSheet is the sheet for a picture that is shown in this size, where the picture at c lies in it, and how many
// pixels of it stand for one of a cell. The fine one is painted twice as large; until it is there, the other one helps out.
func (h *hud) skillSheet(c cell, size float32) (rl.Texture2D, cell, float32) {
	if size <= skillCell || !h.fineSkillsThere() {
		return h.skills, c, 1
	}
	n := int(c.y/skillCell)*skillRow + int(c.x/skillCell)
	return h.fineSkills, cell{x: float32(n%fineRow) * skillCell * 2, y: float32(n/fineRow) * skillCell * 2}, 2
}

// statusSheet is the same for the sign of a status. They lie in a row below the skills.
func (h *hud) statusSheet(c cell, size float32) (rl.Texture2D, cell, float32) {
	if size <= statusCell || !h.fineSkillsThere() {
		return h.skills, c, 1
	}
	return h.fineSkills, cell{x: c.x * 2, y: float32(h.fineSkills.Height) - statusCell*2}, 2
}

// fineSkillsThere tells whether the fine sheet is there.
func (h *hud) fineSkillsThere() bool {
	if h.fineSkills.ID == 0 && have("skills_fine") {
		h.fineSkills = loadTexture("skills_fine", rl.FilterBilinear)
	}
	return h.fineSkills.ID != 0
}

// hues remembers the colors that core names like #FF5A1F.
var hues = map[string]rl.Color{}

func hue(name string) rl.Color {
	c, known := hues[name]
	if !known {
		c = rl.White
		if n, err := strconv.ParseUint(name[min(1, len(name)):], 16, 32); err == nil {
			c = rl.Color{R: uint8(n >> 16), G: uint8(n >> 8), B: uint8(n), A: 255}
		}
		hues[name] = c
	}
	return c
}

// lightOf is the color in which a move glows, sparkOf that of its sparks.
func lightOf(m *core.Move) rl.Color { return hue(m.Skill.Color) }
func sparkOf(m *core.Move) rl.Color { return hue(m.Skill.Spark) }

// statusColors are for the numbers that a status causes.
var statusColors = map[core.Status]rl.Color{
	core.Poison: {R: 160, G: 240, B: 110, A: 255},
	core.Burn:   {R: 255, G: 160, B: 70, A: 255},
	core.Bleed:  {R: 255, G: 120, B: 130, A: 255},
	core.Hex:    {R: 206, G: 140, B: 255, A: 255},
	core.Thorns: {R: 190, G: 220, B: 90, A: 255},
	core.Ally:   {R: 150, G: 236, B: 222, A: 255},
	core.Regen:  {R: 150, G: 255, B: 150, A: 255},
}

// picture draws the icon of a stage of a skill with its center at x, y. A skill
// without one shows its first letter.
func (h *hud) picture(s *core.Skill, stage int, x, y, size float32, tint rl.Color) {
	h.pictureShare(s, stage, x, y, size, 1, tint)
}

// pictureShare draws only the lower part of the icon, from below up to share.
func (h *hud) pictureShare(s *core.Skill, stage int, x, y, size, share float32, tint rl.Color) {
	left, top, cut := round(x-size/2), round(y-size/2), round(size*(1-share))
	cells := skillIcons[cmp.Or(h.costume, iconOf(s))]
	if len(cells) == 0 {
		box(left, top+cut, size, size-cut, tinted(hue(s.Color), tint))
		if share == 1 {
			h.write(s.Name[:1], x, y-size*0.2, size/18, 0.5, 2, tint)
		}
		return
	}
	c := cells[min(stage, len(cells)-1)]
	sheet, c, k := h.skillSheet(c, size)
	skip := cut * skillCell / size
	rl.DrawTexturePro(sheet, rl.Rectangle{X: c.x, Y: c.y + skip*k, Width: skillCell * k, Height: (skillCell - skip) * k},
		rl.Rectangle{X: left, Y: top + cut, Width: size, Height: size - cut}, rl.Vector2{}, 0, tint)
}

// tinted multiplies two colors, alpha included.
func tinted(a, b rl.Color) rl.Color {
	c := times(a, b)
	c.A = uint8(int(a.A) * int(b.A) / 255)
	return c
}

// framed draws an icon with a border of the given color.
func (h *hud) framed(s *core.Skill, stage int, x, y, size, edge float32, c, tint rl.Color) {
	half := round(size / 2)
	box(round(x)-half-edge-2, round(y)-half-edge-2, size+2*edge+4, size+2*edge+4, with(ink, float32(tint.A)/255))
	box(round(x)-half-edge, round(y)-half-edge, size+2*edge, size+2*edge, c)
	h.picture(s, stage, x, y, size, tint)
	if s.Upgraded {
		rivetHead(round(x)+round(size*0.16), round(y)-half, max(round(size/14), 3), tint)
	}
}

// statusOrder is the most important first, for there is not room for all.
var statusOrder = [...]core.Status{
	core.Shield, core.Decoy, core.Blind, core.Hex, core.Burn, core.Poison, core.Bleed, core.Rage, core.Veil,
	core.Cracked, core.Ally, core.Weak, core.Slow, core.Haste, core.Thorns, core.Regen,
}

// watch notices when a fighter gets more of a status, so that it can jump out.
type watch struct {
	of    *core.Fighter
	had   [len(statusOrder)]int
	since [len(statusOrder)]time.Duration
}

const statusesShown = 5

// statuses stacks up what works on a fighter on its outer side: a picture and
// how many stacks, seconds or points are left.
func (h *hud) statuses(w *watch, f *core.Fighter, x, side float32) {
	if w.of != f {
		*w = watch{of: f}
	}
	step := time.Duration(rl.GetFrameTime() * float32(time.Second))
	foot, shown := float32(322), 0
	for i := range f.Chains { // the powers that last for a while
		if c := &f.Chains[i]; c.On() && shown < statusesShown {
			shown++
			h.framed(c.Skill, 0, x, foot-16, 24*pop(sinceOn(f, c)), 2, hue(c.Skill.Color), rl.White)
			h.text(strconv.Itoa(c.Lasts()), x+side*20, foot-26, 3, 0.5-side*0.5, ivory)
			foot -= 36
		}
	}
	for i, s := range statusOrder {
		n := f.Carries(s) // also what waits below a cloth
		if n > w.had[i] {
			w.since[i] = 0
		}
		w.had[i] = n
		w.since[i] += step
		if n == 0 || shown == statusesShown {
			continue
		}
		shown++
		size := 32 * pop(w.since[i])
		h.status(s, x, foot-16, size, rl.White)
		if f.Covered {
			checker(x, foot-16, size)
		}
		if s != core.Blind && s != core.Veil {
			c := ivory
			if w.since[i] < 200*time.Millisecond {
				c = rl.White
			}
			h.text(strconv.Itoa(n), x+side*20, foot-26, 3, 0.5-side*0.5, c)
		}
		foot -= 36
	}
}

// sinceOn is how long ago the power of c began, or long enough.
func sinceOn(f *core.Fighter, c *core.Chain) time.Duration {
	if l := f.Last; l.TurnedOn && l.Move.Skill == c.Skill {
		return l.Age
	}
	return time.Second
}

// status draws the sign of a status with its center at x, y.
func (h *hud) status(s core.Status, x, y, size float32, tint rl.Color) {
	c, ok := statusIcons[s.String()]
	if !ok {
		h.text(s.String()[:2], x, y-7, 2, 0.5, tint)
		return
	}
	sheet, c, k := h.statusSheet(c, size)
	src := rl.Rectangle{X: c.x, Y: c.y, Width: statusCell * k, Height: statusCell * k}
	left, top := round(x-size/2), round(y-size/2)
	rl.DrawTexturePro(sheet, src, rl.Rectangle{X: left + 2, Y: top + 2, Width: size, Height: size}, rl.Vector2{}, 0, with(ink, float32(tint.A)/255))
	rl.DrawTexturePro(sheet, src, rl.Rectangle{X: left, Y: top, Width: size, Height: size}, rl.Vector2{}, 0, tint)
}

// colorOf is the color of a status, ivory if it has none of its own.
func colorOf(s core.Status) rl.Color {
	if c, ok := statusColors[s]; ok {
		return c
	}
	return ivory
}

// iconOf names the picture of a skill. The Timekeeper borrows one of his own set.
func iconOf(s *core.Skill) string {
	if s.ID == "keeper_midnight" {
		return "clock_rewind"
	}
	if other, ok := sameIcon[s.ID]; ok {
		return other
	}
	return s.ID
}

// sameIcon are moves of bosses that have the picture of a skill, see icons in actLook.
var sameIcon = map[string]string{}
