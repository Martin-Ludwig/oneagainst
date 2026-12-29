package core

import (
	"fmt"
	"slices"
	"time"
)

// Mode is another way to fight through an area that the player has already won: with the
// same foes and the same boss, but in another order.
type Mode struct {
	Key, Name string
	Text      string
	Returns   bool // the boss leaves and comes back, see feud. Otherwise it is a crowd.
}

// Arena is the screen before a fight in a mode and after it. The player chooses the area
// there. Nothing of it is saved.
type Arena struct {
	ButtonList
	Mode    *Mode
	World   *World
	Areas   []Area // those of the world that the player has won
	Area    Area
	Outcome Outcome // Fighting as long as none is over
	Beaten  int     // foes
	Most    int     // so many fell with one blow
	Met     int     // so many times the boss was sent away
	Time    time.Duration
	Tip     Advice // after a defeat

	back func()
	game *Game
}

// arenas are the worlds whose bosses may come in a mode, with the areas the player has won.
func (p *Profile) arenas(w *World) []Area {
	return slices.DeleteFunc(slices.Clone(w.Areas), func(a Area) bool { return !p.beaten(a.ID) || sequelTo(a.ID) != nil })
}

func (g *Game) showArena(mode *Mode, back func()) {
	m := &Arena{Mode: mode, back: back, game: g}
	m.visit(&Worlds[0])
	m.Selected = 0
	g.Screen = m
}

// visit shows the areas of a world.
func (m *Arena) visit(w *World) {
	m.World, m.Areas, m.Outcome = w, m.game.Profile.arenas(w), Fighting
	if len(m.Areas) > 0 {
		m.Area = m.Areas[0]
	}
	m.layout()
}

// turn goes to the next world in which the player has won an area.
func (m *Arena) turn(by int) {
	at := slices.IndexFunc(Worlds, func(w World) bool { return w.ID == m.World.ID })
	for range arenaWorlds {
		at = (at + by + arenaWorlds) % arenaWorlds
		if len(m.game.Profile.arenas(&Worlds[at])) > 0 {
			break
		}
	}
	m.visit(&Worlds[at])
}

func (m *Arena) layout() {
	start := textStart
	if m.Outcome != Fighting {
		start = textAgain
	}
	m.Buttons = []Button{
		{Label: start, Area: Rect{328, 388, 252, 84}, Disabled: len(m.Areas) == 0, Why: textRoamShut, Do: m.start},
		{Label: textEquipment, Area: Rect{60, 388, 252, 84}, Key: KeyX, Do: func() {
			m.game.showEquipment(0, func() { m.Tip, m.game.Screen = m.game.still(m.Tip), m })
		}},
		{Label: textBack, Area: Corner, Do: m.back},
	}
	if len(m.game.Profile.arenas(&Worlds[1])) > 0 {
		m.Buttons = append(m.Buttons,
			Button{Label: "<", Area: Rect{400, 0, 96, 72}, Key: KeyL, Do: func() { m.turn(-1) }},
			Button{Label: ">", Area: Rect{544, 0, 96, 72}, Key: KeyR, Do: func() { m.turn(1) }})
	}
	wide := int32(608) / int32(max(len(m.Areas), 4))
	left := 320 - wide*int32(len(m.Areas))/2
	for i, a := range m.Areas {
		m.Buttons = append(m.Buttons, Button{Label: a.Place, Area: Rect{left + wide*int32(i) + 2, 84, wide - 4, 128}, Do: func() {
			if m.Area.ID != a.ID {
				m.Area, m.Outcome = a, Fighting
			}
			m.layout()
			if m.game.Keys {
				m.Selected = 0
			}
		}})
	}
}

// Update handles one frame of input.
func (m *Arena) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
}

func (m *Arena) start() {
	m.Outcome, m.Beaten, m.Most, m.Met, m.Time = Fighting, 0, 0, 0, 0
	r := &Run{Area: m.Area, Level: 1, Hero: m.game.Profile.hero(m.game.Profile.Loadout), game: m.game}
	if m.Mode.Returns {
		f := newFeud(m)
		r.venture, r.Area.Stages = f, len(f.steps)
		r.raise(feudLevel)
	} else {
		c := newCrowd(m)
		r.venture, r.Area.Stages, r.whole = c, len(c.steps), true
	}
	r.open()
}

// raise brings the hero to a level before the first fight.
func (r *Run) raise(level int) {
	for r.Level < level {
		r.levelUp()
	}
	r.LevelUp = 0
}

// over is called when it is won, lost or given up.
func (m *Arena) over(r *Run) {
	if m.Outcome = r.Outcome; m.Outcome == Fighting {
		m.Outcome = Lost
	}
	if m.Tip = (Advice{}); r.Outcome == Lost {
		m.Tip = m.game.advise()
	}
	m.Time = r.Time
	m.layout()
	m.Selected = 0
	m.game.Screen = m
	m.game.save()
}

// Result says how it went, nothing before the first try.
func (m *Arena) Result() string {
	switch {
	case m.Outcome == Fighting:
		return ""
	case m.Outcome == Won && m.Mode.Returns:
		return fmt.Sprintf(textFeudWon, m.Area.Boss.Name)
	case m.Outcome == Won:
		return fmt.Sprintf(textCrowdWon, m.Beaten)
	case m.Mode.Returns:
		return fmt.Sprintf(textFeudLost, m.Area.Boss.Name, max(100-100*m.Met/feudMeetings, 0))
	}
	return fmt.Sprintf(textCrowdLost, m.Beaten)
}

// crowd are very many weak foes before the boss. It is all one fight for the hero: what
// works on the heroes stays, and the damage that a foe did not need hits the next one.
type crowd struct {
	plain
	*Arena
	swarm
	steps []crowdStep
	line  []EnemyKind // who comes at every step
}

// swarm is what weak foes have in common who come one right after the other: the damage
// that one of them did not need hits the next.
type swarm struct {
	spare int // of that damage
	row   int // so many fell in a row through the same blow
	most  int // the longest such row
}

func (s *swarm) meets(e *Enemy) {
	if s.spare > 0 {
		e.change(Hit{HP: -s.spare})
		s.spare = 0
	}
}

func (s *swarm) falls(r *Run) {
	s.spare = r.Enemy.spare
	if s.row++; s.row > 1 {
		r.say(fmt.Sprintf(textOneBlow, s.row))
	}
	if s.most = max(s.most, s.row); s.spare == 0 {
		s.row = 0
	}
}

// stands forgets the row once a foe has survived the blow that hit it.
func (s *swarm) stands(e *Enemy) {
	if e.Alive() {
		s.row = 0
	}
}

// soup is what the one brings who carries it.
func (r *Run) soup() { r.Hero.change(Hit{HP: r.Hero.MaxHP * soupHeals / 100, Tick: true}) }

type crowdStep int

const (
	weakling crowdStep = iota
	carrier            // a weak one with soup
	leader             // a usual foe at the end of a wave
	finalBoss
)

// newCrowd puts the foes in line: waves that end with a strong one, and in every wave
// somebody else carries the soup.
func newCrowd(m *Arena) *crowd {
	c := &crowd{Arena: m}
	for range crowdWaves {
		wave := make([]crowdStep, crowdWave)
		wave[1+m.game.rng.IntN(crowdWave-2)] = carrier
		wave[crowdWave-1] = leader
		c.steps = append(c.steps, wave...)
	}
	c.steps = append(c.steps, finalBoss)
	foes := m.Area.Foes()
	for range len(c.steps) - 1 {
		others := slices.DeleteFunc(slices.Clone(foes), func(k EnemyKind) bool { return len(c.line) > 0 && k.ID == c.line[len(c.line)-1].ID })
		c.line = append(c.line, others[m.game.rng.IntN(len(others))])
	}
	c.line = append(c.line, m.Area.Boss)
	return c
}

func (c *crowd) foe(r *Run) (string, Enemy) {
	step := c.steps[r.Stage-1]
	k, stages := c.line[r.Stage-1], c.Area.Stages
	if step != finalBoss {
		stages = 1 + (r.Stage-1)*(stages-1)/len(c.steps)
	}
	whole := k
	if step == weakling || step == carrier {
		k = k.grown(weakHP, weakPower)
	}
	e := newEnemy(k, stages, step == finalBoss)
	if step == carrier {
		r.say(fmt.Sprintf(textCarrier, whole.Name))
	}
	c.meets(&e)
	return whole.ID, e
}

func (c *crowd) fell(r *Run) time.Duration {
	c.Beaten++
	step := c.steps[r.Stage-1]
	if step == finalBoss {
		return 0
	}
	c.falls(r)
	c.Most = c.most
	switch step {
	case carrier:
		r.soup()
	case leader:
		for range crowdLevels {
			r.levelUp()
		}
		return stagePause
	}
	return crowdPause
}

func (c *crowd) act(r *Run, _ time.Duration) { c.stands(&r.Enemy) }

func (c *crowd) way(r *Run) (stages, stage int) {
	return crowdWaves + 1, (r.Stage-1)/crowdWave + 1
}

// feud is a boss who does not fight to the end. With every quarter of the HP it leaves, and
// after a few others it is back, with the same wounds and something new.
type feud struct {
	plain
	*Arena
	steps []bool // true where the boss waits
	hp    int    // that it still has, 0 before the first meeting
}

func newFeud(m *Arena) *feud {
	f := &feud{Arena: m}
	for _, others := range feudOthers {
		f.steps = append(f.steps, make([]bool, others)...)
		f.steps = append(f.steps, true)
	}
	return f
}

func (f *feud) foe(r *Run) (string, Enemy) {
	stages := f.Area.Stages
	if !f.steps[r.Stage-1] {
		k := r.another(f.Area.Foes())
		return k.ID, newEnemy(k, stages/2+(r.Stage-1)*(stages-stages/2)/len(f.steps), false)
	}
	k, last := f.Area.Boss, f.Met == feudMeetings-1
	if !last { // its surprise is for the last meeting
		k.little, k.naps, k.mirrors = nil, false, false
	}
	e := newEnemy(k, stages, true)
	if f.hp > 0 {
		e.HP = f.hp
	}
	e.floor = e.MaxHP * (feudMeetings - 1 - f.Met) / feudMeetings
	e.least = e.floor
	if !last { // one more skill every time
		e.Chains = e.Chains[:min(len(e.Chains), feudSkills+f.Met)]
	}
	switch f.Met {
	case 1:
		e.give(Shield, e.MaxHP*feudShield/100, &e.Fighter)
	case 2:
		e.pause = e.pause * feudHaste / 100
	case 3:
		e.Power += e.Power * feudRage / 100
	}
	if f.Met > 0 {
		r.say(fmt.Sprintf(feudReturns[f.Met-1], k.Name))
	}
	return k.ID, e
}

// act lets the boss leave as soon as it has lost its quarter.
func (f *feud) act(r *Run, _ time.Duration) {
	e := &r.Enemy
	if !e.Boss || f.Met == feudMeetings-1 || e.HP > e.least || !r.Hero.Alive() {
		return
	}
	f.hp = e.HP
	f.Met++
	e.Bar.Move = nil
	r.Leaves, r.pause = true, feudPause
	r.Hero.rest()
	r.Hero.change(Hit{HP: r.Hero.MaxHP * feudHeals / 100, Tick: true})
	r.levelUp()
	r.say(fmt.Sprintf(textFeudLeaves, e.Name))
}

func (f *feud) fell(r *Run) time.Duration {
	f.Beaten++
	if r.Enemy.Boss {
		return 0
	}
	return stagePause
}

func (f *feud) way(*Run) (stages, stage int) { return feudMeetings, f.Met + 1 }

// Waiting are the next few who stand in line behind the foe, nobody anywhere but in a crowd.
func (r *Run) Waiting() []EnemyKind {
	var line []EnemyKind
	switch v := r.venture.(type) {
	case *crowd:
		line = v.line
	case *Roam:
		if v.pack {
			line = v.foes
		}
	}
	return line[min(r.Stage, len(line)):min(r.Stage+crowdSeen, len(line))]
}

// BeforeBoss says how many foes still stand before the boss.
func BeforeBoss(n int) string { return fmt.Sprintf(textBefore, n) }

// Before is how many foes stand between the hero and the boss, in the modes where that
// matters, 0 otherwise.
func (r *Run) Before() int {
	switch v := r.venture.(type) {
	case *crowd:
		return len(v.steps) - r.Stage
	case *feud:
		if i := slices.Index(v.steps[r.Stage-1:], true); !r.Leaves {
			return i
		}
	}
	return 0
}
