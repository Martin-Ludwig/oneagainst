package core

import (
	"fmt"
	"slices"
	"time"
)

// Status is something that works on a fighter for a while.
type Status int

const (
	noStatus Status = iota
	Poison
	Burn
	Bleed
	Slow
	Weak
	Cracked
	Blind
	Hex
	Shield
	Regen
	Haste
	Rage
	Veil
	Decoy
	Thorns
	Ally
	statusCount
)

// clock says how the time of a status runs.
type clock int

const (
	timed   clock = iota // the amount is the time itself, the longer one counts
	shared               // stacks that end together, new ones start the time over
	own                  // every stack has its own time
	forever              // until the fight ends or something uses it up
)

// statusRule describes a status. The table is in content.go.
type statusRule struct {
	key    string // in skills.json and among the icons
	buff   bool
	clock  clock
	lasts  time.Duration // of stacks
	most   int           // stacks, seconds or points
	tick   int           // HP per tick and stack
	every  time.Duration // between two ticks
	amount int           // percent or HP, whatever the status is about
}

func (s Status) String() string {
	return statusRules[s].key
}

// Buff reports whether s helps the one who has it.
func (s Status) Buff() bool {
	return statusRules[s].buff
}

// UnmarshalText finds the status by its key.
func (s *Status) UnmarshalText(text []byte) error {
	i := slices.IndexFunc(statusRules[:], func(r statusRule) bool { return r.key == string(text) })
	if i <= 0 {
		return fmt.Errorf("unknown status %q", text)
	}
	*s = Status(i)
	return nil
}

// state is one status on one fighter.
type state struct {
	n      int           // stacks or points
	left   time.Duration // until it ends
	since  time.Duration // since the last tick
	tick   int           // HP per tick and stack, with the power of who gave it; hundredths if shared
	owed   int           // hundredths of HP that did not make a whole one yet
	stacks []stack       // if every one has its own time
}

// stack is one of several that run out one by one.
type stack struct {
	ticks int // still to come
	tick  int // HP
	since time.Duration
}

// Has is how much of a status works on the fighter: stacks, seconds or points.
func (f *Fighter) Has(s Status) int {
	if f.Covered {
		return 0
	}
	return f.Carries(s)
}

// Carries is the same for a status that may lie under the tablecloth and wait.
func (f *Fighter) Carries(s Status) int {
	st := &f.states[s]
	switch statusRules[s].clock {
	case timed:
		return int((st.left + time.Second - 1) / time.Second)
	case own:
		return len(st.stacks)
	}
	return st.n
}

// give puts a status on the fighter. by is who did it, ticks have its power.
func (f *Fighter) give(s Status, amount int, by *Fighter) {
	r, st := &statusRules[s], &f.states[s]
	st.tick = by.powered(r.tick)
	if r.buff {
		st.tick = r.tick
	}
	switch r.clock {
	case timed:
		st.left = max(st.left, by.takes(time.Duration(min(amount, r.most))*time.Second))
	case shared:
		most := r.most
		if s == Shield {
			most = by.might(most)
		}
		st.n, st.left = min(st.n+amount, most), by.takes(f.Weather.lasts(s, r.lasts))
		st.tick = r.tick * by.Power // rounded, the burn of a weak enemy would do nothing
	case forever:
		st.n = min(st.n+amount, r.most)
	case own:
		for range amount {
			st.stacks = append(st.stacks, stack{ticks: int(by.takes(f.Weather.lasts(s, r.lasts)) / r.every), tick: by.powered(r.tick)})
		}
		st.stacks = st.stacks[max(len(st.stacks)-r.most, 0):] // the oldest make room
	}
}

// harms reports whether s takes HP from the one who has it, again and again.
func (s Status) harms() bool { return !s.Buff() && statusRules[s].tick > 0 }

// passesKey is how it is saved that the player knows what passes on.
const passesKey = "passes"

// passOn gives the new enemy what still took HP from the last one when it fell, with the time
// that is left. So nothing is wasted on somebody who falls soon. Nobody begins like that with
// a foe who does not fight.
func (r *Run) passOn(last *Enemy) {
	if last.Alive() || last.Parted || r.Enemy.Peaceful {
		return
	}
	for s := range statusCount {
		if st := last.states[s]; s.harms() && st.on() {
			st.stacks = slices.Clone(st.stacks)
			r.Enemy.states[s] = st
			r.sayOnce(passesKey, fmt.Sprintf(textPassesOn, effectNames[s]))
		}
	}
}

// drop removes a status altogether.
func (f *Fighter) drop(s Status) {
	f.states[s] = state{}
}

// use takes one stack away. The time of the others goes on.
func (f *Fighter) use(s Status) {
	if f.states[s].n--; f.states[s].n <= 0 {
		f.drop(s)
	}
}

// shed removes up to n statuses in the given order and returns how many.
func (f *Fighter) shed(n int, order []Status) (gone int) {
	for _, s := range order {
		if gone < n && f.states[s].on() {
			f.drop(s)
			gone++
		}
	}
	return gone
}

func (st *state) on() bool {
	return st.n > 0 || st.left > 0 || len(st.stacks) > 0
}

// pass lets time go by for one status and returns the HP of the ticks due.
func (f *Fighter) pass(s Status, dt time.Duration) int {
	r, st := &statusRules[s], &f.states[s]
	if !st.on() {
		return 0
	}
	due := 0
	if r.clock == own {
		for i := range st.stacks {
			k := &st.stacks[i]
			if k.since += dt; k.since >= r.every {
				k.since -= r.every
				k.ticks--
				due += k.tick
			}
		}
		st.stacks = slices.DeleteFunc(st.stacks, func(k stack) bool { return k.ticks == 0 })
		return due
	}
	if r.every > 0 {
		if st.since += dt; st.since >= r.every {
			st.since -= r.every
			if r.clock == shared {
				st.owed += st.tick * st.n
				due, st.owed = st.owed/100, st.owed%100
			} else {
				due = st.tick
			}
		}
	}
	if r.clock != forever {
		if st.left -= dt; st.left <= 0 {
			f.drop(s)
		}
	}
	return due
}
