package core

import "time"

// Rush Hour holds four bars at once, and whatever one of the two takes from it is back before
// the other one hits. The first fight against it ends by the clock: nobody wins, and the game
// keeps nothing of it. The constants are in content_jar.go.

const (
	throngBars  = 4
	throngMends = time.Second // until what it lost is back

	nowTakes = 28 // percent of all HP, for each of its three strikes
	nowMost  = 20 // HP that are left when both go down on their knees
)

// Throng is what Rush Hour does in every fight against it: a part of the rule of that fight.
type Throng struct {
	Bars [throngBars]ThrongBar

	hp     int // after the last frame
	wounds []wound
}

// ThrongBar is one of its bars. They all load at the same time.
type ThrongBar struct{ Charged, Time time.Duration }

// Progress is how full it is, from 0 to 1.
func (c ThrongBar) Progress() float32 {
	if c.Time <= 0 {
		return 0
	}
	return min(float32(c.Charged)/float32(c.Time), 1)
}

// wound is what it lost in one moment.
type wound struct {
	hp   int
	left time.Duration
}

func (c *Throng) begin(b *Bout) {
	c.hp, c.wounds = b.Foe.HP, nil
	b.Keep(1)
}

// load lets the time of all bars go by.
func (c *Throng) load(dt time.Duration) {
	for i := range c.Bars {
		c.Bars[i].Charged += dt
	}
}

// mend brings back what was lost a second ago, whatever took it.
func (c *Throng) mend(b *Bout) {
	back := 0
	for i := range c.wounds {
		c.wounds[i].left -= b.Dt
	}
	for len(c.wounds) > 0 && c.wounds[0].left <= 0 {
		back += c.wounds[0].hp
		c.wounds = c.wounds[1:]
	}
	if lost := c.hp - b.Foe.HP; lost > 0 {
		c.wounds = append(c.wounds, wound{lost, throngMends})
	}
	b.Foe.change(Hit{HP: back, Tick: true})
	c.hp = b.Foe.HP
}

// RushHour is its first fight.
type RushHour struct {
	noTrick
	Throng
	Clock   time.Duration
	Strikes int  // strikes so far
	Over    bool // both are down on their knees
}

// nowStrikes are when it strikes, and what it calls.
var nowStrikes = [...]struct {
	at   time.Duration
	line string
}{{5 * time.Second, textNow}, {9 * time.Second, textAndNow}, {14 * time.Second, textAlsoNow}}

func newRushHour() Trick { return &RushHour{} }

func (r *RushHour) Begin(b *Bout) {
	r.begin(b)
	b.Heroes.floor = nowLeast
	r.times()
}

// times sets when each bar is full.
func (c *Throng) times() {
	for i := range c.Bars {
		c.Bars[i] = ThrongBar{Time: nowLasts} // the last one is only ready when it is over
		if i < len(nowStrikes) {
			c.Bars[i].Time = nowStrikes[i].at
		}
	}
}

// Pass never lets it do anything else.
func (r *RushHour) Pass(b *Bout) bool {
	if r.Over {
		return true
	}
	r.Clock += b.Dt
	r.load(b.Dt)
	r.mend(b)
	if i := r.Strikes; i < len(nowStrikes) && r.Clock >= nowStrikes[i].at {
		r.Strikes++
		r.Bars[i] = ThrongBar{Time: nowLasts - r.Clock} // in the end all four are full at once
		b.Heroes.hurt(b.Heroes.MaxHP*nowTakes/100, 1)
		b.Say(nowStrikes[i].line)
	}
	if r.Clock >= nowLasts {
		r.Over = true
		b.Heroes.lose(max(b.Heroes.HP-nowMost, 0), noStatus)
	}
	return true
}

// stand is a fight that belongs to a scene (Scene.Fight). It ends when its rule says so, and
// brings nothing.
type stand struct {
	plain
	then func()
	left func() // the player gave up
}

// hold begins the fight of a scene.
func (g *Game) hold(s Scene, then func()) {
	a := *s.Fight
	r := &Run{Area: a, Level: 1, Hero: g.Profile.hero(g.Profile.Loadout), game: g}
	r.venture = &stand{then: then, left: func() { g.showMap(s.After) }}
	r.open()
}

func (*stand) foe(r *Run) (string, Enemy) { return r.Area.Boss.ID, newEnemy(r.Area.Boss, 1, true) }
func (*stand) fell(*Run) time.Duration    { return 0 }
func (*stand) way(*Run) (int, int)        { return 1, 1 }

func (*stand) act(r *Run, _ time.Duration) {
	for _, t := range r.Enemy.Tricks {
		if t, ok := t.(*RushHour); ok && t.Over {
			r.Outcome, r.Leaves = Lost, true // nobody has won
			r.say("")                        // or its last line would stand there as the result
		}
	}
}

func (s *stand) over(r *Run) {
	if r.Outcome == Fighting {
		s.left()
		return
	}
	s.then()
}
