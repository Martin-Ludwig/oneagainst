package core

import (
	"slices"
	"time"
)

// The rules of the court in the sewing basket: every foe has a title, and whoever beats it
// wears it in the next fight. Their numbers are in content_title.go.

// Sash is one of the four titles. The interface shows it as a sash below a name.
type Sash int

const (
	NoSash Sash = iota
	SashUnmoved
	SashServed
	SashPunctual
	SashWellFed
)

// String is the title as it is written, empty for none.
func (s Sash) String() string {
	return [...]string{"", titleUnmoved, titleServed, titlePunctual, titleWellFed}[s]
}

// Titles is the rule of the place. It stays for a whole run.
type Titles struct {
	noTrick
	Foe  Sash // that the foe wears, a boss has none of these
	Worn Sash // that the heroes wear

	prize     Sash   // for the next fight
	deck      []Sash // for the foes to come
	served    bool   // the first costly hit of the heroes is over
	foeServed bool   // the same of the foe
	fed       time.Duration
}

func newTitles() Trick { return &Titles{} }

// honoured is the rule that lets the heroes take a title in the middle of a fight.
type honoured interface{ take(s Sash) }

func (t *Titles) take(s Sash) { t.Worn = s }

func (t *Titles) Begin(b *Bout) {
	t.Foe, t.Worn, t.served, t.foeServed, t.fed = NoSash, t.prize, false, false, 0
	if !b.Boss() {
		t.Foe = t.draw(b)
	}
	if t.Foe == SashUnmoved {
		b.Foe.give(Shield, unmovedFoe, &b.Foe.Fighter)
	}
	if t.Worn == SashUnmoved {
		b.Heroes.give(Shield, unmovedHero, b.Heroes)
	}
}

// draw takes the next title. The first eight of a run are each of the four twice.
func (t *Titles) draw(b *Bout) Sash {
	all := []Sash{SashUnmoved, SashServed, SashPunctual, SashWellFed}
	if t.deck == nil {
		t.deck = append(slices.Clone(all), all...)
		b.Rng.Shuffle(len(t.deck), func(i, j int) { t.deck[i], t.deck[j] = t.deck[j], t.deck[i] })
	}
	if len(t.deck) == 0 {
		return all[b.Rng.IntN(len(all))]
	}
	s := t.deck[0]
	t.deck = t.deck[1:]
	return s
}

func (t *Titles) Pass(b *Bout) bool {
	if t.Worn == SashUnmoved { // the line names it
		b.Once(titleSeen, textItSuitsYou)
	}
	if t.Foe == SashWellFed {
		feed(&t.fed, b)
	}
	return false
}

// feed heals a foe that is well fed, from time to time.
func feed(clock *time.Duration, b *Bout) {
	if *clock += b.Dt; *clock >= wellFedEvery {
		*clock -= wellFedEvery
		b.Foe.heal(wellFedHeals, true, b.Heroes)
	}
}

// first reports whether a move gets the second helping.
func (t *Titles) first(m Blow) bool {
	if !m.Pressed || !m.Costly() {
		return false
	}
	if m.Theirs {
		return t.Foe == SashServed && !t.foeServed
	}
	return t.Worn == SashServed && !t.served
}

func (t *Titles) Weigh(_ *Bout, m Blow) int {
	if t.first(m) {
		return m.Damage * (100 + servedMore) / 100
	}
	return m.Damage
}

func (t *Titles) Feel(b *Bout, m Blow) {
	if !m.Pressed || !m.Costly() || m.Damage <= 0 {
		return
	}
	t.served = t.served || t.Worn == SashServed
	if t.Worn == SashWellFed {
		b.Heroes.heal(wellFedHeals, false, &b.Foe.Fighter)
	}
}

func (t *Titles) Struck(_ *Bout, m Blow) {
	if m.Costly() && m.Damage > 0 {
		t.foeServed = t.foeServed || t.Foe == SashServed
	}
}

func (t *Titles) Won(b *Bout) {
	if t.Worn != NoSash {
		b.Count(titleKey)
	}
	if t.Foe != NoSash {
		t.prize = t.Foe
	} else {
		t.prize = t.Worn
	}
}

func (t *Titles) Edges() (e Edges) {
	if t.Foe == SashPunctual {
		e.FoeSpeed = punctualFast
	}
	if t.Worn == SashPunctual {
		e.HeroSpeed = punctualFast
	}
	return e
}

// Bodkin is Duke Bodkin. He wears three titles at once and loses one at every quarter of his
// HP and with every move that is stolen from him. The heroes wear the one he lost last.
type Bodkin struct {
	noTrick
	Wears []Sash // that he still has

	quarters, stolen int
	fed              time.Duration
}

func newBodkin() Trick {
	return &Bodkin{Wears: []Sash{SashUnmoved, SashPunctual, SashWellFed}}
}

func (d *Bodkin) Begin(b *Bout) {
	if slices.Contains(d.Wears, SashUnmoved) {
		b.Foe.give(Shield, unmovedFoe, &b.Foe.Fighter)
	}
}

func (d *Bodkin) Pass(b *Bout) bool {
	d.shed(b)
	if slices.Contains(d.Wears, SashWellFed) {
		feed(&d.fed, b)
	}
	return false
}

func (d *Bodkin) Feel(b *Bout, _ Blow) { d.shed(b) }

func (d *Bodkin) robbed(b *Bout, _ *Move) {
	d.stolen++
	d.shed(b)
}

// shed takes from him what he has lost by now.
func (d *Bodkin) shed(b *Bout) {
	if !b.Foe.Alive() {
		return
	}
	for d.quarters < titlesOfTheDuke && b.Foe.HP*4 <= b.Foe.MaxHP*(3-d.quarters) {
		d.quarters++
	}
	for len(d.Wears) > max(titlesOfTheDuke-d.quarters-d.stolen, 0) {
		lost := d.Wears[0]
		d.Wears = d.Wears[1:]
		for _, t := range b.Foe.Tricks {
			if t, ok := t.(honoured); ok {
				t.take(lost)
			}
		}
		if lost == SashUnmoved { // at the start of a fight it would come by itself
			b.Heroes.give(Shield, unmovedHero, b.Heroes)
		}
		if len(d.Wears) == titlesOfTheDuke-1 {
			b.Say(textItPinchedMe)
		}
		if len(d.Wears) == 0 {
			b.Say(textAllThereIs)
		}
	}
}

func (d *Bodkin) Edges() (e Edges) {
	switch {
	case len(d.Wears) == 0:
		e.FoeSpeed, e.FoeForce = bareFaster, -bareSofter
	case slices.Contains(d.Wears, SashPunctual):
		e.FoeSpeed = punctualFast
	}
	return e
}

// Pinking is Madam Pinking. Again and again she cuts a costly skill short: the next time it
// loads faster and hits less hard, and if it hits she snaps at nothing.
type Pinking struct {
	noTrick
	Aim   int     // the button that the scissors lie on, 0 if none
	Cut   [5]bool // the buttons whose skill is cut short
	Snaps Pause   // she snaps at nothing

	wait   time.Duration // until she cuts
	due    bool          // she cuts as soon as the skill has left the bar
	heroes *Fighter
}

func newPinking() Trick { return &Pinking{wait: snipFirst} }

func (p *Pinking) Begin(b *Bout) { p.heroes = b.Heroes }

func (p *Pinking) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textMuchTooQui)
	}
	if p.wait -= b.Dt; p.wait <= snipShows && p.Aim == 0 {
		p.aim(b)
	}
	if p.wait <= 0 {
		p.wait += snipEvery
		p.due = p.Aim > 0
	}
	if p.due && !inBar(b, p.Aim) {
		p.Cut[p.Aim], p.Aim, p.due = true, 0, false
		b.Say(textCutItShort)
	}
	return p.Snaps.Pass(b.Dt)
}

// aim lays the scissors on a costly skill that is whole.
func (p *Pinking) aim(b *Bout) {
	var whole []int
	for i := 1; i < len(b.Heroes.Chains) && i < len(p.Cut); i++ {
		if !p.Cut[i] && b.Skill(i).Next().Energy < 0 {
			whole = append(whole, i)
		}
	}
	if len(whole) > 0 {
		p.Aim = whole[b.Rng.IntN(len(whole))]
		p.wait = max(p.wait, snipShows) // however late there was one
	}
}

// short reports whether a move of the heroes is one that she has cut.
func (p *Pinking) short(m Blow) bool {
	return !m.Theirs && m.Pressed && m.Index < len(p.Cut) && p.Cut[m.Index]
}

func (p *Pinking) Weigh(_ *Bout, m Blow) int {
	if p.short(m) {
		return m.Damage * snipHits / 100
	}
	return m.Damage
}

func (p *Pinking) Feel(b *Bout, m Blow) {
	if !p.short(m) {
		return
	}
	p.Cut[m.Index] = false
	if m.Damage > 0 {
		p.Snaps = Pause(snipStops)
		b.Count(snipKey)
	}
}

func (p *Pinking) Edges() Edges {
	if p.heroes == nil || p.heroes.Bar.Move == nil {
		return Edges{}
	}
	for i := 1; i < len(p.heroes.Chains) && i < len(p.Cut); i++ {
		if p.Cut[i] && p.heroes.Chains[i].Skill == p.heroes.Bar.Move.Skill {
			return Edges{HeroSpeed: 100*100/snipLoads - 100}
		}
	}
	return Edges{}
}
