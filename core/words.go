package core

import (
	"slices"
	"strings"
	"time"
)

// Words are what a boss and the hero say to each other before they fight for the
// first time: who that is, why the boss has what the hero needs, and why it is not
// simply given back. The time stands still, and every press brings the next line.
type Words struct {
	Lines []string      // those still to come, with who says them
	Age   time.Duration // of the first of them
	key   string        // how it is saved that they were heard
}

// Button is what the player has to do before it goes on, or empty.
func (w Words) Button() string {
	if len(w.Lines) == 0 {
		return ""
	}
	label, ok := strings.CutPrefix(w.Lines[0], "> ")
	if !ok {
		return ""
	}
	return label
}

// next goes on to the line after this one.
func (w *Words) next() { *w = Words{Lines: w.Lines[1:], key: w.key} }

// onward shows the rest of a line, or goes on to the next one.
func (w *Words) onward() {
	if w.Button() != "" || !rush(w.Lines[0], &w.Age) {
		w.next()
	}
}

// skip ends the words, or goes to what the player has to do.
func (r *Run) skip() {
	for r.Speaking() && r.Words.Button() == "" {
		r.Words.next()
	}
	if !r.Speaking() {
		r.heard()
	}
}

// wordsKey is how it is saved that the words of an area were heard.
func wordsKey(a Area) string { return "words/" + a.ID }

// speak starts the words of the boss if they are new to the player.
func (r *Run) speak() {
	if r.Enemy.Boss && !r.Behind && !slices.Contains(r.game.Profile.Seen, wordsKey(r.Area)) {
		r.Words = Words{Lines: r.Area.Words, key: wordsKey(r.Area)}
	}
	if r.hails() {
		r.Words = Words{Lines: r.Area.Hails, key: hailsKey(r.Area)}
	}
}

// hailsKey is the same as wordsKey for what the first foe says.
func hailsKey(a Area) string { return "hails/" + a.ID }

// hails reports whether the first foe of the area has something to say: once, and only
// to those who are new there.
func (r *Run) hails() bool {
	return r.Stage == 1 && len(r.Area.Hails) > 0 && !r.Passes() && !r.game.Profile.has(hailsKey(r.Area)) && !r.game.Profile.beaten(r.Area.ID)
}

// Speaking reports whether the fight waits for the end of the words.
func (r *Run) Speaking() bool { return len(r.Words.Lines) > 0 }

// hear goes on, and after the last line to the fight.
func (r *Run) hear() {
	r.Words.onward()
	if !r.Speaking() {
		r.heard()
	}
}

// heard ends the words, so that they do not come again.
func (r *Run) heard() {
	r.game.Profile.Seen = append(r.game.Profile.Seen, r.Words.key)
	if r.Words.key == wordsKey(r.Area) {
		r.Intro = introShown
	}
	r.Words = Words{}
	r.Selected = 0
	r.game.save()
}

// talk handles one frame while somebody speaks.
func (r *Run) talk(in Input, dt time.Duration) {
	if in.Back {
		if r.Words.Age >= slideAfter { // a stray press must not take them away for good
			r.skip()
		}
	} else {
		if in.Pause || in.Key != NoKey { // whatever is pressed, it goes on
			in = Input{Confirm: true}
			r.Selected = 0
		}
		r.press(in)
	}
	r.Words.Age += dt
	r.layout()
}
