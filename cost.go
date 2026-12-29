package main

import (
	"math"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// What a skill costs is shown with the same three signs everywhere: a crystal for energy,
// a clock for how long it loads and an arrow in a circle for how long it rests.

// gain is the color of a crystal that a skill gives.
var gain = rl.Color{R: 70, G: 160, B: 110, A: 255}

// cost is one of the three with its number.
type cost struct{ sign, text string }

// loadTime is how long s loads, in seconds.
func loadTime(s *core.Skill) string { return seconds(s.Loads().Seconds()) }

// seconds writes v, from ten on without a fraction, for which there is no room.
func seconds(v float64) string {
	if v >= 10 {
		v = math.Round(v)
	}
	return strconv.FormatFloat(math.Round(v*100)/100, 'f', -1, 64)
}

// costs are those of all stages of s together. A sign without a name is the crystal.
func costs(s *core.Skill) []cost {
	var out []cost
	if n := s.Energy(); n > 0 {
		out = append(out, cost{"", "+" + strconv.Itoa(n)})
	} else if n < 0 {
		out = append(out, cost{"", strconv.Itoa(-n)})
	}
	out = append(out, cost{"cast", loadTime(s)})
	if s.Cooldown > 0 {
		out = append(out, cost{"recharge", seconds(s.Rests().Seconds())})
	}
	return out
}

// The sign of a cost, the room behind it and behind its number.
const (
	costSign = 13
	costGap  = 3
	costNext = 8
)

// costWidth is how wide the row of costs is.
func costWidth(all []cost) float32 {
	w := float32(-costNext)
	for _, c := range all {
		w += costSign + costGap + textWidth(c.text, 2) + costNext
	}
	return w
}

// costs writes a row of them around y. It ends at x with align 1 and begins there with 0.
func (h *hud) costs(all []cost, x, y, align float32, c rl.Color) {
	x = round(x - costWidth(all)*align)
	for _, one := range all {
		h.costSign(one.sign, one.text[0] == '+', x+costSign/2, y, c)
		x += costSign + costGap
		h.text(one.text, x, y-7, 2, 0, c)
		x += textWidth(one.text, 2) + costNext
	}
}

// costSign draws a small sign around x, y, a green crystal for energy that a skill gives.
func (h *hud) costSign(sign string, gives bool, x, y float32, c rl.Color) {
	if sign != "" {
		h.mark(sign, x, y+7, 1, solid, c)
		return
	}
	face := force
	if gives {
		face = gain
	}
	diamond(x, y, 10, ink)
	diamond(x, y, 8, face)
}
