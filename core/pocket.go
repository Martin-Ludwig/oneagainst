package core

import (
	"slices"
	"time"
)

// Small is somebody who can travel along in the pocket. One of them does, in every fight.
type Small struct {
	Key   string // saved, and the name of the picture: never rename it
	Name  string
	Text  string // what comes of it
	After string // the scene from which on this one is there
}

// smalls came with the acts, in that order.
var smalls []Small

// The keys that the rules ask for.
const (
	smallEmber  = "ember"
	smallDot    = "dot"
	smallBobbin = "bobbin"
	smallTack   = "old_tack"
	smallHush   = "hush"
)

// Smalls are those who can travel along by now.
func (p *Profile) Smalls() []*Small {
	var all []*Small
	for i := range smalls {
		if p.has(smalls[i].After) {
			all = append(all, &smalls[i])
		}
	}
	return all
}

// Riding is who travels along, nil if there is nobody yet. Before the player has chosen, that
// is the one who came last.
func (p *Profile) Riding() *Small {
	all := p.Smalls()
	if i := slices.IndexFunc(all, func(s *Small) bool { return s.Key == p.Pocket }); i >= 0 {
		return all[i]
	}
	if len(all) == 0 {
		return nil
	}
	return all[len(all)-1]
}

// Pocket is what the one who travels along does. It stays for a whole run, in every place.
type Pocket struct {
	noTrick
	Who  *Small
	Age  time.Duration // since it helped
	Done bool          // it does not help any more in this fight, or in this run if it wakes the heroes
}

func newPocket(who *Small) *Pocket { return &Pocket{Who: who, Age: time.Hour} }

func (k *Pocket) is(key string) bool { return k.Who.Key == key }

func (k *Pocket) helped() { k.Age = 0 }

func (k *Pocket) Begin(b *Bout) {
	if !k.is(smallHush) {
		k.Done = false
	}
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(*Knot); ok && k.is(smallBobbin) {
			t.Saves = bobbinSaves
		}
	}
}

func (k *Pocket) Pass(b *Bout) bool {
	k.Age += b.Dt
	return false
}

func (k *Pocket) Feel(b *Bout, m Blow) {
	if !k.is(smallEmber) || k.Done || m.Damage <= 0 || !b.Foe.Alive() {
		return
	}
	k.Done = true
	k.helped()
	burn := &b.Foe.states[Burn]
	left := burn.left
	b.Foe.give(Burn, 1, b.Heroes)
	burn.left = max(left, emberBurns)
	b.Once(biteSeen, textOnlyBiteOnce)
}

func (k *Pocket) Struck(b *Bout, m Blow) {
	if k.is(smallTack) && m.Damage > 0 && b.Foe.Alive() {
		k.helped()
		b.Harm(tackPricks)
	}
}

func (k *Pocket) Won(b *Bout) {
	if k.is(smallDot) {
		k.helped()
		b.Heroes.change(Hit{HP: dotHeals})
	}
}

// wake lets the heroes get up again if somebody can do that, once in a run.
func (r *Run) wake() {
	if r.Hero.Alive() {
		return
	}
	if k := r.pocket(); k != nil && k.is(smallHush) && !k.Done {
		k.Done = true
		k.helped()
		r.Hero.change(Hit{HP: hushWakes})
	}
}

// pocket is the one of this run, nil if nobody travels along.
func (r *Run) pocket() *Pocket {
	for _, t := range r.place {
		if k, ok := t.(*Pocket); ok {
			return k
		}
	}
	return nil
}

// Pockets is the screen on which the player chooses who travels along.
type Pockets struct {
	ButtonList
	Smalls []*Small // their buttons come first
	Focus  *Small   // the one described
	back   func()
	game   *Game
}

func (g *Game) showPockets(back func()) {
	m := &Pockets{Smalls: g.Profile.Smalls(), Focus: g.Profile.Riding(), back: back, game: g}
	m.Selected = slices.Index(m.Smalls, m.Focus)
	m.layout()
	g.Screen = m
}

func (m *Pockets) layout() {
	m.Buttons = m.Buttons[:0]
	left := int32(320 - 61*len(m.Smalls))
	for i, s := range m.Smalls {
		m.Buttons = append(m.Buttons, Button{Label: s.Name, Area: Rect{left + 122*int32(i), 96, 118, 176}, Do: func() {
			m.Focus = s
			if m.layout(); m.game.Keys {
				m.Selected = len(m.Smalls)
			}
		}})
	}
	p := &m.game.Profile
	take := Button{Label: textTakeAlong, Area: actionArea, Do: func() {
		p.Pocket = m.Focus.Key
		m.game.save()
		m.layout()
		m.Selected = slices.Index(m.Smalls, m.Focus)
	}}
	if p.Riding() == m.Focus {
		take.Disabled, take.Why = true, textIsInPocket
	}
	m.Buttons = append(m.Buttons, take, Button{Label: textBack, Area: Corner, Do: m.back})
}

// Update handles one frame of input.
func (m *Pockets) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
	if in.moved() && m.Selected < len(m.Smalls) && m.Focus != m.Smalls[m.Selected] {
		m.Focus = m.Smalls[m.Selected]
		m.layout()
	}
}
