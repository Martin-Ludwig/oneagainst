package main

import (
	"fmt"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// parcelMarks are the signs of what is in a parcel.
var parcelMarks = map[core.Parcel]string{core.Lunch: "star", core.ScrapParcel: "gear", core.Tip: "scout"}

// fork is the choice between two roads. The foe that was just beaten is gone, and
// behind the two halves the fight stands still.
func (h *hud) fork(r *core.Run) {
	f := r.Fork
	in := smooth(float32(f.Age) / float32(200*time.Millisecond))
	box(0, 0, screenWidth, screenHeight, with(ink, 0.72*in))
	h.keepPortraits([]string{lookIn(r.Area.Place, f.Roads[0].Foe.Name).figure, lookIn(r.Area.Place, f.Roads[1].Foe.Name).figure})
	if r.Paused {
		h.paused(r)
		return
	}
	for i := range f.Roads {
		h.road(r, &f.Roads[i], r.Buttons[i], in)
	}
	if r.Fleeing() {
		h.confirm(r.Buttons[len(r.Buttons)-1])
	} else {
		h.leave(0.6)
		h.text(core.TextFork, 320, 28, 4, 0.5, with(rl.White, in))
	}
	h.pause(0.6)
	h.text(fmt.Sprintf(core.TextHealth, r.Hero.HP, r.Hero.MaxHP), 320, 392, 3, 0.5, with(ivory, in))
	if f.Line != "" {
		h.text(f.Line, 320, 436, 2, 0.5, with(ivory, in))
	}
	h.frame(r.ButtonList)
}

// road is one half of a fork: who waits there and what lies beside.
func (h *hud) road(r *core.Run, road *core.Road, b core.Button, in float32) {
	h.plate(b.Area)
	x, y := float32(b.Area.X+b.Area.W/2), float32(b.Area.Y)
	c := ivory
	if road.Drifted {
		c = amber
	}
	if textWidth(b.Label, 4) > float32(b.Area.W-16) {
		h.text(b.Label, x, y+22, 3, 0.5, with(c, in))
	} else {
		h.text(b.Label, x, y+18, 4, 0.5, with(c, in))
	}
	if road.Drifted && r.Fork.First {
		h.text(core.TextStronger, x, y+54, 2, 0.5, with(ivory, in))
	}
	h.portraitOf(lookIn(r.Area.Place, road.Foe.Name), true, x, y+220, 280, 144)
	if d := sceneryOf(r.Area.Place).drift; road.Drifted && d.dark.A > 0 {
		d.heap(x, y+223, 200, 26, in)
		d.fall(x, y+222, 220, 120, in)
	}
	if d := sceneryOf(r.Area.Place).drift; road.Drifted && d.dims.A > 0 {
		box(x-140, y+70, 280, 156, with(ink, 0.55*in))
	}
	h.text(road.Foe.Name, x, y+230, 3, 0.5, with(rl.White, in))
	if !road.Drifted {
		h.text(core.TextEasier, x, y+266, 2, 0.5, with(ivory, in))
		return
	}
	name := road.Parcel.Name()
	left := x - (textWidth(name, 2)+58)/2
	h.mark("parcel", left+10, y+283, 1.2, solid, with(gold, in))
	h.mark(parcelMarks[road.Parcel], left+38, y+282, 1.5, solid, with(gold, in))
	h.text(name, left+58, y+266, 2, 0, with(gold, in))
}
