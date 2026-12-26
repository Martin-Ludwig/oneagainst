package core

import (
	"iter"
	"slices"
	"time"
)

// What people say runs through a window at the bottom of the screen, letter by letter and
// one line after the other. A press shows the rest of a line at once, the next one goes on.

// Said splits a line into who says it and what. Nobody says what is only told.
func Said(line string) (who, what string) {
	if who = Speaker(line); who == "" {
		return "", line
	}
	return who, line[len(who)+len(": "):]
}

// moments are when the letters of a line appear, without the name in front. A comma takes a
// breath, the end of a sentence a longer one.
func moments(line string) iter.Seq[time.Duration] {
	return func(yield func(time.Duration) bool) {
		_, what := Said(line)
		var at time.Duration
		var last rune
		for _, r := range what {
			if r == ' ' {
				switch last {
				case ',', ';', ':':
					at += breath
				case '.', '!', '?':
					at += 2 * breath
				}
			}
			if at += perLetter; !yield(at) {
				return
			}
			last = r
		}
	}
}

// Heard is how many letters of a line there are after a while, and whether that is all.
func Heard(line string, age time.Duration) (letters int, all bool) {
	for at := range moments(line) {
		if at > age {
			return letters, false
		}
		letters++
	}
	return letters, true
}

// rush shows the rest of a line at once. It reports whether there was any.
func rush(line string, age *time.Duration) bool {
	before := *age
	for at := range moments(line) {
		*age = max(*age, at)
	}
	return *age > before
}

// Talk is a conversation on top of a screen, which waits for its end.
type Talk struct {
	Words
	then func()
}

// say starts a conversation and goes on with then.
func (t *Talk) say(lines []string, then func()) { *t = Talk{Words: Words{Lines: lines}, then: then} }

// Speaking reports whether somebody still says something.
func (t *Talk) Speaking() bool { return len(t.Lines) > 0 }

// listen handles one frame of it: whatever is pressed, it goes on, and B or "Skip" ends it.
func (t *Talk) listen(in Input, dt time.Duration) {
	ready := t.Age >= slideAfter
	switch t.Age += dt; {
	case !ready:
	case in.Back, in.Tap != nil && skipArea.Contains(*in.Tap):
		t.Lines = nil
	case in.pressed() || in.Pause:
		t.onward()
	}
	if !t.Speaking() {
		t.then()
	}
}

// skipArea is where the rest of a conversation can be skipped.
var skipArea = Rect{528, 0, 112, 72}

// hears is what people say in a town now: all of it the first time, and only how it begins
// for whoever has heard it before.
func (g *Game) hears(s *Spot) []string {
	key, lines := g.saying(s)
	p := &g.Profile
	if len(lines) < 2 || slices.Contains(p.Heard, key) {
		return lines[:1]
	}
	p.Heard = append(p.Heard, key)
	g.save()
	return lines
}
