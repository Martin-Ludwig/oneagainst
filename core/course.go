package core

// The rules of the bosses of the act, their numbers stand in content_course.go.

// OldOnion takes off one coat after the other. It gets faster with every one, and its core is soft.
type OldOnion struct {
	noTrick
	Fallen int // coats, of coats
}

func newOldOnion() Trick { return &OldOnion{} }

func (o *OldOnion) Pass(b *Bout) bool {
	o.peel(b)
	return false
}

func (o *OldOnion) Feel(b *Bout, _ Blow) { o.peel(b) }

// peel drops the coats that the lost HP ask for, with one line for all that fall at once.
func (o *OldOnion) peel(b *Bout) {
	n := min((b.Foe.MaxHP-b.Foe.HP)*100/(b.Foe.MaxHP*coatIs), coats)
	if n <= o.Fallen {
		return
	}
	switch {
	case n == coats:
		b.Say(textThatOneWasPrivate)
	case o.Fallen == 0:
		b.Say(textLookAwayPlease)
	}
	o.Fallen = n
}

func (o *OldOnion) Edges() Edges {
	e := Edges{FoeSpeed: coatFaster * o.Fallen}
	if o.Fallen == coats {
		e.Taken = coreTaken
	}
	return e
}

// Crust is tough while the flame is low, and crisp and fierce while it is high.
type Crust struct {
	noTrick
	Cold, Golden bool // for the picture
	stove        stove
}

func newCrust() Trick { return &Crust{} }

func (c *Crust) Begin(b *Bout) { c.stove = stoveOf(b) }

func (c *Crust) cold() bool   { return c.stove != nil && c.stove.step() <= crustCold }
func (c *Crust) golden() bool { return c.stove != nil && c.stove.step() >= crustHot }

func (c *Crust) Pass(b *Bout) bool {
	if c.Cold, c.Golden = c.cold(), c.golden(); c.Cold {
		b.Say(textTurningIntoABoard)
	} else if c.Golden {
		b.Say(textNowImGolden)
	}
	return false
}

func (c *Crust) Edges() Edges {
	switch {
	case c.cold():
		return Edges{Taken: -crustLess}
	case c.golden():
		return Edges{Taken: crustMore, FoeForce: crustForce}
	}
	return Edges{}
}

const (
	thymeSlip  = 3 // moves on the slip of paper
	thymeEvery = 4 // every so many moves of the list is the big one
)

// MissThyme does what her list says. Later she turns the stove herself, and at last she has no
// list any more and only swings her handbag.
type MissThyme struct {
	noTrick
	Slip   [thymeSlip]*Move // the list, empty once she has none
	Done   int              // how many of them are crossed out
	Stove  Turns            // until she turns it, runs below two thirds
	Turns  bool             // she does turn it
	Listed bool             // she still has the list
	Still  Pause            // she stands there
	Bag    Turns            // until the next swing, once the list is gone
	moves  int              // done in this fight
}

func newMissThyme() Trick {
	return &MissThyme{Stove: Turns{Every: thymeStove}, Bag: Turns{Every: thymeBag}}
}

func (t *MissThyme) Begin(b *Bout) {
	t.Listed = true
	t.write(b)
	t.follow(b)
}

// big reports whether the move with this number on the list is the big one.
func thymeBig(n int) bool { return n%thymeEvery == thymeEvery-1 }

// write puts the next moves on a fresh slip.
func (t *MissThyme) write(b *Bout) {
	for i := range t.Slip {
		c := 0
		if thymeBig(t.moves + i) {
			c = 1
		}
		t.Slip[i] = &b.Foe.Chains[c].Skill.Stages[0]
	}
	t.Done = 0
}

// follow holds her to the list: the big move rests until its turn, and is ready then.
func (t *MissThyme) follow(b *Bout) {
	big := &b.Foe.Chains[1]
	if big.Rests = !thymeBig(t.moves); !big.Rests {
		big.Cooldown = 0
		b.Foe.Energy = max(b.Foe.Energy, -big.Skill.Stages[0].Energy)
	}
}

func (t *MissThyme) Struck(b *Bout, _ Blow) {
	if !t.Listed {
		return
	}
	if t.Done == thymeSlip {
		t.write(b)
	}
	t.moves++
	t.Done++
	b.Say(textThatsDone)
}

func (t *MissThyme) Pass(b *Bout) (idle bool) {
	if !t.Turns && b.Foe.HP*3 < b.Foe.MaxHP*2 {
		t.Turns = true
		b.Say(textNeverOnceLate)
	}
	if t.Listed && b.Foe.HP*3 < b.Foe.MaxHP {
		t.Listed, t.Slip, t.Done, t.Still = false, [thymeSlip]*Move{}, 0, Pause(thymeStill)
		b.Empty()
		b.Say(textWhereToBuyThat)
		return true
	}
	if t.Still > 0 {
		t.Still.Pass(b.Dt)
		return true
	}
	if s := stoveOf(b); s != nil && t.Turns && t.Stove.Pass(b.Dt) {
		s.turnUp(b, textNotOnTheList)
	}
	if t.Listed {
		if b.Loads() == nil {
			if t.Done == thymeSlip {
				t.write(b)
			}
			t.follow(b)
		}
		return false
	}
	if t.Bag.Pass(b.Dt) && b.Foe.Alive() {
		b.Strike(b.Foe.Chains[0].Skill.Stages[0].Effects[0].Amount)
	}
	return true
}

// For the picture of Miss Thyme.
const (
	ThymeSlip  = thymeSlip
	ThymeStove = thymeStove
	ThymeBag   = thymeBag
)

// OnionCoats is how many coats Old Onion wears.
const OnionCoats = coats
