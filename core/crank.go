package core

import "time"

// The rules of the sixth act of the sixth saga. Its texts and numbers are in content_crank.go.

// Bands is the rule of the whole place: a costly hit stretches a rubber band at the ring, and a
// moment later it snaps back at whoever was hit last.
type Bands struct {
	noTrick
	Left    time.Duration // until the stretched band snaps back, 0 if none is stretched
	AtUs    bool          // the heroes were hit last, so it would snap at them
	Snapped time.Duration // since the last one has snapped, AtUs says at whom
	hit     int           // of the move that has stretched it
}

func newBands() Trick { return &Bands{Snapped: time.Hour} }

// jerked is a rule that is told when the heroes are hit without a move in the bar.
type jerked interface{ hitHeroes() }

func (t *Bands) hitHeroes() { t.AtUs = true }

// Shakes reports whether the band is about to snap.
func (t *Bands) Shakes() bool { return t.Left > 0 && t.Left <= bandShakes }

func (t *Bands) Begin(*Bout) { *t = Bands{Snapped: time.Hour} }

func (t *Bands) Won(*Bout) { t.Left = 0 }

func (t *Bands) Feel(b *Bout, m Blow) {
	if m.Damage <= 0 {
		return
	}
	t.AtUs = false
	if t.Left == 0 && m.Pressed && m.Costly() && b.Foe.Alive() {
		t.Left, t.hit = bandWaits, m.Damage
	}
}

func (t *Bands) Struck(_ *Bout, m Blow) {
	if m.Damage > 0 {
		t.AtUs = true
	}
}

func (t *Bands) Pass(b *Bout) bool {
	t.Snapped += b.Dt
	if t.Left == 0 {
		return false
	}
	if t.Left = max(t.Left-b.Dt, 0); t.Left > 0 {
		return false
	}
	t.Snapped = 0
	if !t.AtUs {
		b.Count(snapKey)
		b.Harm(t.hit * bandFoe / 100)
		return false
	}
	if b.Heroes.HP > bandHero { // a band never beats anybody
		b.Heroes.hurt(bandHero, 1)
	}
	if b.Once(bandSeen, textThatWasMine) {
		b.Foe.silent = TwistShown // she answers once that is read
		b.Say(textTheySnapBack)
	}
	return false
}

// KnotOfBands gets thin again and again, and then lets go. A costly hit while it is thin opens
// it: its bar stands and it takes more.
type KnotOfBands struct {
	noTrick
	Clock time.Duration // since it got thin the last time
	Thin  Pause         // it lets go when this runs out
	Open  Pause
}

func newKnotOfBands() Trick { return &KnotOfBands{} }

func (k *KnotOfBands) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textStillForty)
	}
	open := k.Open.Pass(b.Dt)
	if k.Thin > 0 && !k.Thin.Pass(b.Dt) {
		b.Strike(knotLets)
		for _, t := range b.Foe.Tricks {
			if t, ok := t.(jerked); ok {
				t.hitHeroes()
			}
		}
	}
	if k.Clock += b.Dt; k.Clock >= knotEvery {
		k.Clock -= knotEvery
		k.Thin = Pause(knotThin)
		b.Say(textItsThinNow)
	}
	return open
}

func (k *KnotOfBands) Feel(b *Bout, m Blow) {
	if k.Thin > 0 && m.Pressed && m.Costly() && m.Damage > 0 && b.Foe.Alive() {
		k.Thin, k.Open = 0, Pause(knotOpen)
	}
}

func (k *KnotOfBands) Edges() Edges {
	if k.Open > 0 {
		return Edges{Taken: knotMore}
	}
	return Edges{}
}

// SpareKey has a bit for one of the two, which turns to the other one again and again. It
// holds the skills of that one and lets those of the other one through, until it breaks off.
type SpareKey struct {
	noTrick
	Side   Turns // Other: the bit is that of Riva, else that of Tau
	Broken bool  // the last bit is gone
}

func newSpareKey() Trick { return &SpareKey{Side: Turns{Every: bitTurns}} }

// Bit is whose bit it shows, Nobody once it has broken off.
func (s *SpareKey) Bit() Hero {
	switch {
	case s.Broken:
		return Nobody
	case s.Side.Other:
		return Riva
	}
	return Tau
}

// Turning reports whether it is about to show the other bit.
func (s *SpareKey) Turning() bool { return !s.Broken && s.Side.Left() <= bitShows }

// sharing is a rule that makes some moves those of both.
type sharing interface{ shares(m Blow) bool }

func bothMake(b *Bout, m Blow) bool {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(sharing); ok && t.shares(m) {
			return true
		}
	}
	return false
}

func (s *SpareKey) Weigh(b *Bout, m Blow) int {
	if s.Broken || m.Theirs || !m.Pressed {
		return m.Damage
	}
	switch {
	case bothMake(b, m): // half of it is from each of them
		return m.Damage * (bitHolds + 100 + bitMore) / 200
	case m.Of() == Nobody:
		return m.Damage
	case m.Of() == s.Bit():
		return m.Damage * bitHolds / 100
	}
	return m.Damage * (100 + bitMore) / 100
}

func (s *SpareKey) Feel(b *Bout, m Blow) {
	if !s.Broken && m.Pressed && m.Damage > 0 && (bothMake(b, m) || m.Of() != Nobody && m.Of() != s.Bit()) {
		b.Count(bitKey)
	}
	s.breaks(b)
}

func (s *SpareKey) breaks(b *Bout) {
	if !s.Broken && b.Foe.Alive() && b.Foe.HP*3 < b.Foe.MaxHP {
		s.Broken = true
		b.Say(textMuchLighter)
	}
}

func (s *SpareKey) Pass(b *Bout) bool {
	if s.breaks(b); s.Broken {
		return false
	}
	s.Side.Pass(b.Dt)
	if s.Turning() {
		b.Say(textThreeOfThese)
	}
	return false
}

func (s *SpareKey) Edges() Edges {
	if s.Broken {
		return Edges{FoeSpeed: bitless}
	}
	return Edges{}
}

// SugarCoach is pulled by clips that costly hits knock off. Below two thirds sugar trickles,
// below a third she stands and only makes her big move.
type SugarCoach struct {
	noTrick
	Clips         int // still on
	Sweet, Stands bool
}

func newSugarCoach() Trick { return &SugarCoach{Clips: clips} }

func (s *SugarCoach) Pass(b *Bout) bool {
	b.Say(textKnockOffTheClips)
	s.phase(b)
	if s.Stands {
		for i := range b.Foe.Chains {
			if c := &b.Foe.Chains[i]; c.Skill.Stages[0].Big {
				c.Cooldown, c.Free = 0, true
			} else {
				c.Rests = true
			}
		}
	}
	return false
}

func (s *SugarCoach) phase(b *Bout) {
	if !b.Foe.Alive() {
		return
	}
	if !s.Sweet && b.Foe.HP*3 < b.Foe.MaxHP*2 {
		s.Sweet = true
		b.Say(textVerySweet)
	}
	if !s.Stands && b.Foe.HP*3 < b.Foe.MaxHP {
		s.Stands = true
		b.Say(textWhyIsNobody)
	}
}

func (s *SugarCoach) Feel(b *Bout, m Blow) {
	if m.Pressed && m.Costly() && m.Damage > 0 {
		s.Clips = max(s.Clips-1, 0)
	}
	s.phase(b)
}

func (s *SugarCoach) Edges() (e Edges) {
	e.FoeSpeed = -clipSlows * (clips - s.Clips)
	if s.Sweet {
		e.HeroSpeed = sugarFast
	}
	if s.Stands {
		e.FoeSpeed -= lidSlower
		e.FoeForce = lidHarder
	}
	return e
}
