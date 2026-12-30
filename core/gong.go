package core

import (
	"fmt"
	"strconv"
	"time"
)

// Chalkmark is the rule of the Gong. His bar has swingParts equal parts, and a costly skill
// of the heroes leaves a chalk cross in the part where his bar stands. The next one does less
// in that part and more in another. There is only one cross, the new one replaces the old.
type Chalkmark struct {
	noTrick
	Cross   int           // the part with the cross, from 1 to swingParts, 0 for none
	Crossed time.Duration // since it is there
	Part    int           // the part in which the bar stands, 1 while it is empty
	Change  int           // percent of the last hit that was stronger or weaker, 0 before one
	Changed time.Duration // since that hit
}

func newChalkmark() Trick { return &Chalkmark{Part: 1} }

// partAt is the part of a bar that is so full. A bar right on a line is in the later part.
func partAt(progress float32) int {
	return min(int(progress*swingParts+1e-4), swingParts-1) + 1
}

// crosses reports whether a move leaves a cross.
func crosses(m Blow) bool { return !m.Theirs && m.Pressed && m.Costly() }

// part is the part that a move of the heroes meets. A swing that the move has broken is
// gone from the bar, so that one is remembered.
func (c *Chalkmark) part(b *Bout, m Blow) int {
	if m.Stopped {
		return partAt(b.Foe.Lost.Progress)
	}
	return partAt(b.Foe.Bar.Progress())
}

// against is the percent for a costly move in part, with the cross in cross.
func against(cross, part int) int {
	switch cross {
	case 0:
		return 0
	case part:
		return -sameLess
	}
	return otherMore
}

func (c *Chalkmark) Weigh(b *Bout, m Blow) int {
	if !crosses(m) {
		return m.Damage
	}
	// Moves that have landed in this frame and are not felt yet have drawn their cross.
	cross := c.Cross
	for _, p := range b.Heroes.blows {
		if crosses(p) {
			cross = c.part(b, p)
		}
	}
	return m.Damage * (100 + against(cross, c.part(b, m))) / 100
}

func (c *Chalkmark) Feel(b *Bout, m Blow) {
	if !crosses(m) {
		return
	}
	part := c.part(b, m)
	if c.Cross == 0 {
		b.Once(fightNumberKey, fmt.Sprintf(textFightNumber, withCommas(b.Foe.Fought)))
	}
	if change := against(c.Cross, part); change != 0 && m.Damage > 0 {
		c.Change, c.Changed = change, 0
		if change > 0 {
			b.Count(strongerKey)
		}
	}
	c.Cross, c.Crossed = part, 0
}

func (c *Chalkmark) Pass(b *Bout) bool {
	c.Crossed += b.Dt
	c.Changed += b.Dt
	c.Part = partAt(b.Foe.Bar.Progress())
	if b.Halved() {
		b.Say(textStrikeThere)
	}
	return false
}

// withCommas writes a number with a comma before every three digits.
func withCommas(n int) string {
	s := strconv.Itoa(n)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}
