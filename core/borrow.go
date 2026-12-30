package core

import "time"

// Borrow lets both sides borrow time: every third costly move of the heroes, and every third big
// one of a foe, lands at once. The next one pays for that and loads twice as long. It is a rule
// of its own that a place adds in Area.Also, so later acts can have it too. It stays for a whole
// run. Its numbers are in content_jar.go.
type Borrow struct {
	noTrick
	Ours, Theirs Glass
	beat         bool // a borrowed move has just beaten the foe
}

// Glass is what one side has borrowed.
type Glass struct {
	Moves int  // that count so far, one line for each
	Twice bool // the next one loads twice as long
}

// Full reports whether the next move that counts is borrowed.
func (g Glass) Full() bool { return g.Moves >= borrowEvery-1 }

func newBorrow() Trick { return &Borrow{} }

func (x *Borrow) Begin(*Bout) { x.beat = false }

func (x *Borrow) Feel(b *Bout, m Blow) {
	if !m.Lent {
		return
	}
	b.Count(borrowKey)
	if x.beat = !b.Foe.Alive(); !x.beat {
		b.Once(borrowSeen, textBorrowed)
	}
}

func (x *Borrow) Won(b *Bout) {
	if x.beat {
		b.Count(byBorrow)
	}
}

// glass is that of the fighter, nil where nobody borrows, and whether the next move of skill i
// counts for it. pays is whether that move would load longer after a borrowed one.
func (f *Fighter) glass(i int, m *Move) (g *Glass, counts, pays bool) {
	tricks, theirs := f.against, false
	if len(f.Tricks) > 0 {
		tricks, theirs = f.Tricks, true
	}
	for _, t := range tricks {
		if x, ok := t.(*Borrow); ok {
			if theirs {
				return &x.Theirs, m.Big, m.Big
			}
			return &x.Ours, i > 0 && m.Energy < 0, i > 0
		}
	}
	return nil, false, false
}

// borrow is asked when a move of skill i begins. The bar is full at once if it is borrowed. A
// skill without a bar has nothing to pay with, so the next one that loads does.
func (f *Fighter) borrow(i int, m *Move, loads bool) {
	f.lent = false
	g, counts, pays := f.glass(i, m)
	switch {
	case g == nil:
	case counts && g.Full():
		g.Moves, g.Twice, f.lent = 0, true, true
		if loads {
			f.Bar.Charged = f.Bar.Time
		}
	case pays && g.Twice && loads:
		g.Twice, f.Bar.Twice = false, true
		f.Bar.Time *= borrowTwice
	}
}

// lasts is how long the next move of skill i would load now.
func (f *Fighter) lasts(i int, m *Move) time.Duration {
	g, counts, pays := f.glass(i, m)
	switch d := f.takes(m.Time); {
	case g != nil && counts && g.Full():
		return 0
	case g != nil && pays && g.Twice:
		return d * borrowTwice
	default:
		return d
	}
}

// repaid counts a move that has landed.
func (f *Fighter) repaid(i int, m *Move, lent bool) {
	if g, counts, _ := f.glass(i, m); g != nil && counts && !lent {
		g.Moves = min(g.Moves+1, borrowEvery-1)
	}
}

// owes reports whether the bar pays for a borrowed move. Until that can be finished early,
// nothing else takes its place.
func (f *Fighter) owes() bool { return f.Bar.Move != nil && f.Bar.Twice && !f.Bar.InZone() }
