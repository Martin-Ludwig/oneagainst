package core

import "time"

// The rules on board of the white ship: Agreement in every area, and what the Maître, the
// Toast and Agreeable do. Their numbers are in content_table.go.

// Agreement makes the costly skill glow that was used the most in this run. It ends
// perfectly by itself, and whoever uses it too often forgets it for a while. It is the rule
// of the place, so it sees every foe of a run.
type Agreement struct {
	noTrick
	Lit       int           // the button that glows, 0 if none
	Level     int           // of AgreeFull
	Forgotten int           // the button that is forgotten, 0 if none
	Left      time.Duration // until it comes back anyway
	Others    int           // other costly skills since it was forgotten, of AgreeOthers
	uses      []int         // costly moves of every button in this run
	last      []int         // and which of all of them was the newest
	moves     int
}

func newAgreement() Trick { return &Agreement{} }

// Glows is the button that glows, 0 if none.
func (a *Agreement) Glows() int { return a.Lit }

// Forgot reports whether a skill is forgotten right now.
func (a *Agreement) Forgot() bool { return a.Forgotten > 0 }

// Begin brings back what the new foe has lost: a fight starts with no sure skill.
func (a *Agreement) Begin(b *Bout) { a.apply(b) }

func (a *Agreement) Pass(b *Bout) bool {
	if a.Forgotten > 0 {
		if a.Left = max(a.Left-b.Dt, 0); a.Left == 0 {
			a.remember(b)
		}
	}
	a.apply(b)
	return false
}

func (a *Agreement) Feel(b *Bout, m Blow) {
	if !m.Pressed || !m.Costly() {
		return
	}
	if a.uses == nil {
		a.uses, a.last = make([]int, len(b.Heroes.Chains)), make([]int, len(b.Heroes.Chains))
	}
	a.moves++
	a.uses[m.Index]++
	a.last[m.Index] = a.moves
	// Judged by what glowed when it was pressed. The very first one counts as glowing.
	lit := a.Lit
	if lit == 0 && a.moves == 1 {
		lit = m.Index
	}
	if m.Index != lit {
		b.Count(otherKey)
	}
	switch {
	case a.Forgotten > 0:
		if m.Index != a.Forgotten {
			if a.Others++; a.Others >= AgreeOthers {
				a.remember(b)
			}
		}
	case m.Index == lit:
		a.Level++
	default:
		a.Level = max(a.Level-1, 0)
	}
	if a.Forgotten == 0 {
		a.light(b, a.top())
	}
	if a.Level >= AgreeFull && a.Forgotten == 0 {
		a.forget(b)
	}
	if a.Lit > 0 && b.Once(agreementKey, textSuitsYou) {
		b.Foe.silent = TwistShown // whatever else is said waits for it
	}
}

// top is the button that was used the most, the newest of those on a tie.
func (a *Agreement) top() (best int) {
	for i, n := range a.uses {
		if n > 0 && (best == 0 || n > a.uses[best] || n == a.uses[best] && a.last[i] > a.last[best]) {
			best = i
		}
	}
	return best
}

func (a *Agreement) light(b *Bout, i int) {
	if a.Lit > 0 && a.Lit != i {
		b.Skill(a.Lit).Sure = false
	}
	a.Lit = i
	a.apply(b)
}

// apply holds the buttons the way the rule wants them.
func (a *Agreement) apply(b *Bout) {
	if a.Lit > 0 {
		b.Skill(a.Lit).Sure = true
	}
	if a.Forgotten > 0 {
		b.Skill(a.Forgotten).Rests = true
	}
}

func (a *Agreement) forget(b *Bout) {
	i := a.Lit
	a.light(b, 0)
	a.Forgotten, a.Left, a.Others = i, AgreeForgets, 0
	a.apply(b)
	b.Count(forgotKey)
	if b.Once(forgotKey, textItsGone) {
		b.Foe.silent = TwistShown // the answer waits for the first line
		b.Say(textDoElse)
	}
}

func (a *Agreement) remember(b *Bout) {
	b.Skill(a.Forgotten).Rests = false
	a.Forgotten, a.Left, a.Others, a.Level = 0, 0, 0, 0
	a.light(b, a.top())
}

// Maitre writes on his sign for a while and then shows one of the skills. That one misses
// him, and everything else hits him harder.
type Maitre struct {
	noTrick
	Side   Turns // Other while his sign shows a skill
	Shows  int   // the button that he foretells, 0 while he writes
	Spared bool  // that skill was loading when the sign changed, so it hits
}

func newMaitre() Trick { return &Maitre{Side: Turns{Every: maitreWrites}} }

func (m *Maitre) Pass(b *Bout) bool {
	m.Spared = m.Spared && b.Heroes.Charging(m.Shows)
	if m.Side.Pass(b.Dt) {
		m.Shows, m.Spared, m.Side.Every = 0, false, maitreWrites
		if m.Side.Other {
			m.Side.Every = MaitreShows
			var fit []int
			for i := 1; i < len(b.Heroes.Chains); i++ {
				if c := b.Skill(i); !c.Empty && !c.Rests {
					fit = append(fit, i)
				}
			}
			if len(fit) > 0 {
				m.Shows = fit[b.Rng.IntN(len(fit))]
				m.Spared = b.Heroes.Charging(m.Shows)
			}
		}
	}
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(interface{ Forgot() bool }); ok && t.Forgot() {
			b.Say(textYouOrdered)
		}
	}
	return false
}

func (m *Maitre) Misses(_ *Bout, blow Blow) bool {
	return !blow.Theirs && blow.Pressed && m.Shows > 0 && blow.Index == m.Shows && !m.Spared
}

func (m *Maitre) Feel(_ *Bout, blow Blow) {
	if blow.Index == m.Shows {
		m.Spared = false
	}
}

func (m *Maitre) Edges() Edges {
	if m.Shows > 0 {
		return Edges{Taken: maitreWrong}
	}
	return Edges{}
}

// Toast holds a speech. Every pressed skill takes a third of it, and after the last one he
// has to begin again.
type Toast struct {
	noTrick
	Sheets   int   // that have fallen from the speech that loads, of speechThirds
	Speaking bool  // the speech is in his bar
	Lost     Pause // he has lost his place, for all to see
	begun    bool  // he has begun the first one, from then on one follows the other
}

const speechID = "toast_speech"

func newToast() Trick { return &Toast{} }

func (t *Toast) Pass(b *Bout) bool {
	t.Lost.Pass(b.Dt)
	switch move := b.Loads(); {
	case move != nil && move.Skill.ID == speechID:
		if !t.Speaking {
			t.Sheets, t.Speaking, t.begun = 0, true, true
		}
	case move == nil && t.begun:
		for i, c := range b.Foe.Chains {
			if c.Skill.ID == speechID {
				t.Sheets, t.Speaking = 0, true
				b.Foe.charging, b.Foe.begun, b.Foe.Parried = i, false, false
				b.Foe.Bar.start(c.Next(), b.Foe.takes(c.Next().Time))
			}
		}
	default:
		t.Speaking = false
	}
	return false
}

func (t *Toast) Weigh(_ *Bout, m Blow) int {
	if !m.Theirs || m.Move.Skill == nil || m.Move.Skill.ID != speechID {
		return m.Damage
	}
	return m.Damage * (speechThirds - t.Sheets) / speechThirds
}

// Feel takes a third. An interrupting skill is a pressed one like any other.
func (t *Toast) Feel(b *Bout, m Blow) {
	if move := b.Loads(); !m.Pressed || move == nil || move.Skill.ID != speechID {
		return
	}
	if t.Sheets++; t.Sheets < speechThirds {
		return
	}
	b.Foe.Bar.Move, b.Foe.Bar.Charged = nil, 0
	t.Sheets, t.Speaking, t.Lost = 0, false, toastLost
	b.Count(speechKey)
	b.Say(textAndFinally)
}

func (t *Toast) Edges() Edges { return Edges{Firm: t.Speaking} }

// Agreeable is healed by what hits her, until friends call from the table. At a third of her
// HP the fight is won, and what is left is to disagree with her.
type Agreeable struct {
	noTrick
	Calls   int           // that have come from the table
	Open    Pause         // she takes more damage after a call
	Arguing bool          // the fight stands still
	Talking bool          // lines are read, there is no button
	Answers int           // presses of the button, after the fifth Riva turns her head
	Left    time.Duration // until the next line comes by itself
}

func newAgreeable() Trick { return &Agreeable{} }

// threshold is the HP at which call i comes, and after the last one the end.
func threshold(b *Bout, i int) int {
	return int(float64(b.Foe.MaxHP)*(callsFrom-float64(i)*callEvery) + 0.5 + 1e-6)
}

func (a *Agreeable) Begin(b *Bout) { b.Foe.floor = threshold(b, 0) }

func (a *Agreeable) Feel(b *Bout, m Blow) {
	if a.Calls == 0 && b.Foe.HP > b.Foe.floor {
		b.Foe.change(Hit{HP: m.Damage * agreeHeals / 100, Tick: true})
	}
}

// Weigh makes the skills that do not glow stronger once the table has called.
func (a *Agreeable) Weigh(b *Bout, m Blow) int {
	if a.Calls == 0 || m.Theirs || !m.Pressed {
		return m.Damage
	}
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(interface{ Glows() int }); ok && t.Glows() == m.Index {
			return m.Damage
		}
	}
	return m.Damage * (100 + unlitHurts) / 100
}

func (a *Agreeable) Edges() Edges {
	if a.Open > 0 {
		return Edges{Taken: callHurts}
	}
	return Edges{}
}

func (a *Agreeable) Pass(b *Bout) bool {
	switch {
	case !a.Arguing:
		a.Open.Pass(b.Dt)
		if b.Foe.HP > b.Foe.floor {
			return false
		}
		if a.Calls < len(callsOf) {
			b.Say(callsOf[a.Calls])
			a.Calls++
			a.Open = Pause(callOpens)
			b.Foe.floor = threshold(b, a.Calls)
			return false
		}
		a.Arguing, a.Talking, a.Open = true, true, 0
		b.Empty()
		b.Say(textWhatNow)
	case a.Talking:
		if len(b.Foe.saying) == 0 && b.Foe.silent == 0 { // everything was read
			a.Talking, a.Left = false, disagreeWaits
			if a.Answers == len(disagreements) {
				b.Win()
			}
		}
	default:
		if a.Left = max(a.Left-b.Dt, 0); a.Left == 0 {
			a.Pressed(b, 0)
		}
	}
	return true
}

func (a *Agreeable) Offers() []string {
	switch {
	case !a.Arguing:
		return nil
	case a.Talking || a.Answers == len(disagreements):
		return []string{""}
	}
	return []string{textDisagree}
}

func (a *Agreeable) Pressed(b *Bout, _ int) {
	if !a.Arguing || a.Talking || a.Answers == len(disagreements) {
		return
	}
	a.Talking, a.Left = true, 0
	b.Say(disagreements[a.Answers]...)
	a.Answers++
}
