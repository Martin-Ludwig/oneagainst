package core

import "time"

// Rings is the screen that shows the loadout as four rings on a chain. From
// here the player changes a skill or goes on to its gem.
type Rings struct {
	ButtonList
	Slot     int  // the one described
	Practice bool // the loadout of the training
	back     func()
	game     *Game
}

func (g *Game) showRings(practice bool, slot int, back func()) {
	r := &Rings{Practice: practice, back: back, game: g}
	for i, kind := range slotKinds {
		r.Buttons = append(r.Buttons, Button{Label: kind, Area: ringSlot(i), Do: func() {
			if r.Slot == i { // a second tap
				r.change()
			}
			r.Slot = i
		}})
	}
	r.Skills = len(r.Buttons)
	r.Buttons = append(r.Buttons, Button{Label: textChange, Area: Rect{454, 384, 180, 92}, Do: r.change})
	if !practice { // the workshop knows only the skills of the runs
		r.Buttons = append(r.Buttons, Button{Label: textGems, Area: Rect{454, 280, 180, 92}, Do: r.gems})
	}
	r.Buttons = append(r.Buttons, Button{Label: textBack, Area: corner, Do: back})
	r.Slot, r.Selected = slot, slot
	g.Screen = r
}

// ringSlot is the place of a ring that hangs on the chain.
func ringSlot(i int) Rect {
	return Rect{[...]int32{4, 163, 321, 480}[i], 74, 156, 178}
}

// Loadout is the one on the chain.
func (r *Rings) Loadout() *Loadout {
	if r.Practice {
		return &r.game.Profile.Practice
	}
	return &r.game.Profile.Loadout
}

// again shows the same ring after the player was elsewhere.
func (r *Rings) again() { r.game.showRings(r.Practice, r.Slot, r.back) }

func (r *Rings) change() {
	p := r.game.showPicker(r.Practice, r.again)
	p.choose(r.Slot)
	p.Selected = r.Slot
}

func (r *Rings) gems() {
	r.game.showWorkshop(r.again)
	w := r.game.Screen.(*Workshop)
	w.choose(r.Slot)
	w.Selected = r.Slot
}

// Update handles one frame of input.
func (r *Rings) Update(in Input, _ time.Duration) {
	if in.Back {
		r.back()
		return
	}
	r.press(in)
	// Whoever walks along the chain with keys sees every ring described.
	if (in.Prev || in.Next) && r.Selected < r.Skills {
		r.Slot = r.Selected
	}
}
