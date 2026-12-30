package core

// FirstTime is the rule of the whole place: every costly skill of the heroes carries a star at
// the start of each fight, and its first use does everything twice. The first move of each
// kind of the foe hits harder. Its numbers are in content_cherry.go.
type FirstTime struct {
	noTrick
	Stars []bool       // by button: the skill there still has its star
	seen  map[int]bool // the skills of the foe that have landed in this fight
}

// starry is a rule that brings stars back.
type starry interface {
	again(b *Bout, i int) // that of button i
	allAgain(b *Bout)
}

func newFirstTime() Trick { return &FirstTime{} }

func (f *FirstTime) Begin(b *Bout) {
	f.seen = map[int]bool{}
	f.Stars = make([]bool, len(b.Heroes.Chains))
	f.allAgain(b)
}

func (f *FirstTime) again(b *Bout, i int) {
	// The basic attack never has one, and neither has a skill that costs nothing.
	f.Stars[i] = i > 0 && b.Heroes.Chains[i].Next().Energy < 0
}

func (f *FirstTime) allAgain(b *Bout) {
	for i := range f.Stars {
		f.again(b, i)
	}
}

func (f *FirstTime) Pass(b *Bout) bool {
	b.Once(starSeen, textFirstTime)
	return false
}

// Times doubles a move of the heroes whose skill has its star. Feel takes it away.
func (f *FirstTime) Times(of *Fighter, m *Move) int {
	if len(of.Tricks) > 0 || m.Skill == nil {
		return 1
	}
	for i, star := range f.Stars {
		if star && of.Chains[i].Skill.ID == m.Skill.ID {
			return firstTwice
		}
	}
	return 1
}

func (f *FirstTime) Feel(b *Bout, m Blow) {
	if m.Pressed && f.Stars[m.Index] {
		f.Stars[m.Index] = false
		b.Count(starKey)
	}
}

func (f *FirstTime) Weigh(_ *Bout, m Blow) int {
	if m.Theirs && m.Move.Skill != nil && !f.seen[m.Index] {
		return m.Damage * (100 + firstFoe) / 100
	}
	return m.Damage
}

func (f *FirstTime) Struck(_ *Bout, m Blow) {
	if m.Move.Skill != nil {
		f.seen[m.Index] = true
	}
}
