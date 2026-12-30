package core

import "time"

// Jump is the clock with one hand above the ring. Every time the hand comes round, both
// sides have the HP again that they had a moment before: the heroes never fewer than now,
// the foe just what it was. Bars, energy, statuses and cooldowns stay as they are. The hand
// goes on from foe to foe and stands between the fights. The constants lie in
// content_minute.go.
type Jump struct {
	noTrick
	Clock    time.Duration // since the last jump
	Hand     float64       // where the hand stands, from 0 to 1
	BackHero int           // HP of the heroes if it jumped now, where the thin line is
	BackFoe  int           // the same for the foe
	Ago      time.Duration // since the last jump of this fight, an hour if there was none
	Alone    bool          // only the foe jumps back

	now    time.Duration // in this fight
	past   []hpThen
	hits   []undone // of the foe, lately
	struck bool     // the foe has landed a move since the last frame
}

// hpThen is the HP of both at a time of the fight.
type hpThen struct {
	at        time.Duration
	hero, foe int
}

// undone is a hit that a jump may give back.
type undone struct {
	at   time.Duration
	lost int
}

// restless is a boss that changes the jump.
type restless interface {
	every() time.Duration
	keepsHeroes() bool // only its own HP jump back
	jumped(b *Bout)
}

// holder is a restless boss that can be held, so that the next jump gives it nothing back.
type holder interface{ holds() bool }

func newJump() Trick { return &Jump{Clock: jumpStart, Ago: time.Hour} }

// asking reports whether some rule has buttons up, so that the fight stands still.
func asking(b *Bout) bool {
	for _, t := range b.Foe.Tricks {
		if len(t.Offers()) > 0 {
			return true
		}
	}
	return false
}

func (j *Jump) boss(b *Bout) restless {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(restless); ok {
			return t
		}
	}
	return nil
}

func (j *Jump) every(b *Bout) time.Duration {
	if boss := j.boss(b); boss != nil {
		return boss.every()
	}
	return jumpEvery
}

func (j *Jump) Begin(b *Bout) {
	j.now, j.Ago, j.hits, j.struck = 0, time.Hour, nil, false
	j.past = []hpThen{{0, b.Heroes.HP, b.Foe.HP}}
	j.show(b)
}

func (j *Jump) Struck(*Bout, Blow) { j.struck = true }

// back is what both had so long ago, or at the start of a younger fight.
func (j *Jump) back(d time.Duration) hpThen {
	m := j.past[0]
	for _, p := range j.past {
		if p.at > j.now-d {
			break
		}
		m = p
	}
	return m
}

func (j *Jump) show(b *Bout) {
	j.Hand = float64(j.Clock) / float64(j.every(b))
	j.BackHero, j.BackFoe = b.Heroes.HP, min(j.back(jumpFoe).foe, b.Foe.MaxHP)
	boss := j.boss(b)
	if j.Alone = boss != nil && boss.keepsHeroes(); !j.Alone {
		j.BackHero = max(j.BackHero, min(j.back(jumpHeroes).hero, b.Heroes.MaxHP))
	}
	if boss, ok := boss.(holder); ok && boss.holds() {
		j.BackFoe = b.Foe.HP
	}
}

func (j *Jump) Pass(b *Bout) bool {
	if asking(b) || !b.Foe.Alive() || !b.Heroes.Alive() { // whoever has fallen stays down
		return false
	}
	j.now += b.Dt
	j.Clock += b.Dt
	j.Ago += b.Dt
	if lost := j.past[len(j.past)-1].hero - b.Heroes.HP; j.struck && lost > 0 {
		j.hits = append(j.hits, undone{j.now, lost})
	}
	j.struck = false
	j.past = append(j.past, hpThen{j.now, b.Heroes.HP, b.Foe.HP})
	for len(j.past) > 1 && j.past[1].at <= j.now-max(jumpHeroes, jumpFoe) {
		j.past = j.past[1:]
	}
	if j.Clock >= j.every(b) {
		j.jump(b)
	}
	j.show(b)
	return false
}

func (j *Jump) jump(b *Bout) {
	j.show(b)
	j.Clock, j.Ago = 0, 0
	// The newest hits first, until what comes back is used up.
	for i, back := len(j.hits)-1, j.BackHero-b.Heroes.HP; i >= 0 && back > 0 && j.hits[i].at > j.now-jumpHeroes; i-- {
		b.Count(undoneKey)
		back -= j.hits[i].lost
	}
	j.hits = nil
	b.Heroes.HP, b.Foe.HP = j.BackHero, j.BackFoe
	j.past = append(j.past, hpThen{j.now, b.Heroes.HP, b.Foe.HP})
	b.Count(jumpKey)
	if b.Once(jumpSeen, textBruiseGone) {
		b.Foe.silent = TwistShown // the answer waits until that was read
		b.Say(textRightBefore)
	}
	if boss := j.boss(b); boss != nil {
		boss.jumped(b)
	}
}
