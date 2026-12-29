package core

import "time"

// Vigil is the rule of Old Tusk: he leans in front of the empty chair by turns, and what
// somebody presses hits him only half meanwhile. Below a quarter of his HP the fight rests
// until the two sit down. Its numbers are in content_lamps.go.
type Vigil struct {
	noTrick
	Clock    time.Duration // of the fight, it sets when he leans
	Flipper  bool          // his flipper lies on the table: he is about to lean
	Leaning  bool          // he leans in front of the empty chair
	Touched  bool          // a pressed skill has hit the empty side in this fight
	Resting  bool          // the fight rests: no bars, only the button to sit down
	Waited   time.Duration // since it rests
	RivaSits bool          // Riva sits in the snow
	TauSits  bool          // Tau sits in the snow
}

// tauFollows is how long after Riva it takes Tau to sit down by himself.
const tauFollows = time.Second

func newVigil() Trick { return &Vigil{} }

func (v *Vigil) Begin(b *Bout) {
	*v = Vigil{}
	b.Keep(100 / restsAt)
}

// rest ends the fighting once he is down to what he keeps.
func (v *Vigil) rest(b *Bout) {
	if v.Resting || b.Foe.HP > b.Foe.floor {
		return
	}
	v.Resting, v.Flipper, v.Leaning = true, false, false
	b.Heroes.rest()
}

func (v *Vigil) Pass(b *Bout) bool {
	if v.rest(b); !v.Resting {
		v.Clock += b.Dt
		phase := v.Clock % leansEvery
		v.Leaning = v.Clock >= leansEvery && phase < leansFor
		v.Flipper = phase >= leansEvery-leansFirst
		return false
	}
	v.Waited += b.Dt
	v.RivaSits = v.RivaSits || v.Waited >= sitsAlone
	if v.Waited >= sitsAlone+tauFollows {
		v.sit(b)
	}
	return true
}

// sit is how the fight is won, by the button or by itself.
func (v *Vigil) sit(b *Bout) {
	v.RivaSits, v.TauSits = true, true
	b.Win()
}

// halves reports whether a move hits the empty side.
func (v *Vigil) halves(m Blow) bool { return v.Leaning && !m.Theirs && m.Pressed }

func (v *Vigil) Weigh(_ *Bout, m Blow) int {
	if v.halves(m) {
		return m.Damage * leansHurt / 100
	}
	return m.Damage
}

func (v *Vigil) Feel(b *Bout, m Blow) {
	if v.halves(m) && m.Raw > 0 {
		v.Touched = true
		b.Say(textMindHisTea)
	}
	v.rest(b)
}

func (v *Vigil) Offers() []string {
	if v.Resting {
		return []string{buttonSitDown}
	}
	return nil
}

func (v *Vigil) Pressed(b *Bout, _ int) { v.sit(b) }

func (v *Vigil) Won(b *Bout) {
	if !v.Touched {
		b.Count(seatKey)
	}
}
