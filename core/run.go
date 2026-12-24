package core

import (
	"fmt"
	"time"
)

// Outcome says whether a run is still going.
type Outcome int

const (
	Fighting Outcome = iota
	Won
	Lost
)

// Run is one trip into an area, from the first stage to the boss.
type Run struct {
	ButtonList
	Area    Area
	Hero    Fighter
	Enemy   Fighter
	Stage   int // 1 to Area.Stages
	Level   int
	Outcome Outcome
	Message string

	xp       int // towards the next level
	gold     int // paid out only on victory
	health   int // sum of HP percent after each stage, becomes rank XP
	pause    time.Duration
	fleeAsks bool
	game     *Game
}

var abilities = [...]Action{Attack, Heal, Drain, Poison}

func (g *Game) startRun(a Area) {
	g.Profile.Supplies -= a.Supplies
	g.save()
	r := &Run{
		Area:  a,
		Level: 1,
		Hero: Fighter{
			Name: HeroName, HP: heroHP, MaxHP: heroHP,
			DamageMin: heroDamageMin, DamageMax: heroDamageMax,
			Energy: startEnergy, Times: heroTimes,
		},
		game: g,
	}
	r.nextStage()
	r.layout()
	g.Screen = r
}

func (r *Run) nextStage() {
	r.Stage++
	kind := r.Area.Boss
	if r.Stage < r.Area.Stages {
		kind = r.Area.Enemies[r.game.rng.IntN(len(r.Area.Enemies))]
	}
	up := r.Stage - 1
	hp := kind.HP + up*enemyHPPerStage
	r.Enemy = Fighter{
		Name: kind.Name, HP: hp, MaxHP: hp,
		DamageMin: kind.DamageMin + up*kind.DamagePerStage,
		DamageMax: kind.DamageMax + up*kind.DamagePerStage,
		Energy:    startEnergy, Times: kind.Times,
	}
	r.Hero.rest()
}

// layout rebuilds the buttons to match the state of the run.
func (r *Run) layout() {
	if r.Outcome != Fighting {
		r.ButtonList = ButtonList{Buttons: []Button{
			{Label: textContinue, Area: column(0, 392), Do: r.game.showTown},
		}}
		return
	}
	buttons := r.Buttons[:0]
	for i, a := range abilities {
		buttons = append(buttons, Button{
			Label:    a.String(),
			Area:     Rect{8 + int32(i)*158, 392, 150, 80},
			Disabled: a != Attack && r.Hero.Energy < abilityCost,
			Do:       func() { r.fleeAsks = false; r.Hero.start(a) },
		})
	}
	flee := textFlee
	if r.fleeAsks {
		flee = textConfirm
	}
	r.Buttons = append(buttons, Button{Label: flee, Area: Rect{500, 4, 132, 72}, Do: r.flee})
}

// flee gives up the run. It asks once, so that a stray tap does no harm.
func (r *Run) flee() {
	if !r.fleeAsks {
		r.fleeAsks = true
		return
	}
	r.game.showTown()
}

// Update handles one frame: input first, then time passes.
func (r *Run) Update(in Input, dt time.Duration) {
	if in.Back && r.Outcome == Fighting {
		r.flee()
	} else {
		r.press(in)
	}
	if r.game.Screen != Screen(r) || r.Outcome != Fighting {
		return
	}
	r.advance(dt)
	r.layout()
}

func (r *Run) advance(dt time.Duration) {
	if r.pause > 0 {
		r.pause -= dt
		if r.pause <= 0 {
			r.Message = ""
			r.nextStage()
		} else {
			r.Hero.Action = Idle
		}
		return
	}
	rng := r.game.rng
	if r.game.Profile.AutoAttack && r.Hero.Action == Idle {
		r.Hero.start(Attack)
	}
	if r.Enemy.Action == Idle {
		r.Enemy.start(choose(&r.Enemy, &r.Hero))
	}

	// The hero acts first; whoever falls does not strike back.
	r.Hero.charge(&r.Enemy, dt, rng)
	r.Enemy.suffer(&r.Hero, dt, rng)
	if r.Enemy.Alive() {
		r.Enemy.charge(&r.Hero, dt, rng)
		r.Hero.suffer(&r.Enemy, dt, rng)
	}

	switch {
	case !r.Hero.Alive():
		r.Outcome = Lost
		r.Message = "Defeated - everything from this run is lost."
	case !r.Enemy.Alive():
		r.cleared()
	}
}

// cleared rewards a fallen enemy and moves on, or ends the run after the boss.
func (r *Run) cleared() {
	share := r.Hero.HP * 100 / r.Hero.MaxHP
	r.health += share
	r.xp += share
	for r.xp >= runXPPerLevel {
		r.xp -= runXPPerLevel
		r.levelUp()
	}

	if r.Stage < r.Area.Stages {
		r.gold += r.Area.Gold
		r.pause = stagePause
		r.Message = r.Enemy.Name + " defeated!"
		return
	}

	r.gold += r.Area.Gold * bossGoldFactor
	points := r.Level - 1
	xp := r.health / r.Area.Stages
	p := &r.game.Profile
	p.Gold += r.gold
	p.Points += points
	p.addXP(xp)
	r.game.save()
	r.Outcome = Won
	r.Message = fmt.Sprintf("Victory! +%d gold  +%d XP  +%d points", r.gold, xp, points)
}

func (r *Run) levelUp() {
	r.Level++
	r.Hero.MaxHP += heroHPPerLevel
	r.Hero.HP = min(r.Hero.HP+heroHPPerLevel, r.Hero.MaxHP)
	r.Hero.DamageMin += heroDamagePerLvl
	r.Hero.DamageMax += heroDamagePerLvl
}
