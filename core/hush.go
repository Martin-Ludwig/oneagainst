package core

import "fmt"

// Hush is what the fights of a place do not show. It only concerns the picture: everything
// works as ever, and the player can have it all back in the options.
type Hush int

const (
	NotHushed Hush = iota
	NoNames        // of the moves
	NoNumbers      // over the figures either
	NoHealth       // nor the HP of the foe
)

// Trips is how often the player has set out for this place, this time as well.
func (r *Run) Trips() int { return r.game.Profile.Trips[r.Area.ID] }

// Hush is what the running fight does not show.
func (r *Run) Hush() Hush {
	h := r.Area.Hush
	switch {
	case r.game.Profile.ShowAll:
		return NotHushed
	case h == NoNumbers && r.Enemy.Boss:
		return NoHealth
	}
	return h
}

// dents is what the ship says about the tins that somebody has knocked with.
func (p *Profile) dents() []string {
	if p.Boosters < dentsFew {
		return []string{textFewDents}
	}
	return []string{fmt.Sprintf(textDents, p.Boosters)}
}

// TextNote is the button on the sandwich in a tin, sandwichArea is where that lies.
const TextNote = "Look under it"

var sandwichArea = Rect{534, 72, 104, 76} // right below the way out

// lift shows the note under the sandwich.
func (p *Pack) lift() {
	profile := &p.game.Profile
	p.Note = tinNotes[profile.Notes%len(tinNotes)]
	profile.Notes++
	p.game.save()
	p.layout()
	p.Selected = min(p.Selected, len(p.Buttons)-1)
}
