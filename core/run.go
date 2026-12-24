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
	Enemy   Enemy
	Stage   int // 1 to Area.Stages
	Level   int
	Outcome Outcome
	Message string

	xp       int // towards the next level
	gold     int // paid out only on victory
	health   int // sum of HP percent after each stage, becomes rank XP
	pause    time.Duration
	fleeAsks time.Duration // time left to confirm
	game     *Game
}

func (g *Game) startRun(a Area) {
	g.Profile.Supplies -= a.Supplies
	g.save()
	r := &Run{Area: a, Level: 1, Hero: newHero(), game: g}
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
	r.Enemy = newEnemy(kind, r.Stage)
}

// layout rebuilds the buttons to match the state of the run.
func (r *Run) layout() {
	if r.Outcome != Fighting {
		r.ButtonList = ButtonList{Buttons: []Button{
			{Label: textContinue, Area: column(0, 392), Do: r.game.showTown},
		}}
		return
	}
	r.setSkills(&r.Hero, &r.Enemy.Fighter)
	flee := textFlee
	if r.fleeAsks > 0 {
		flee = textConfirm
	}
	r.Buttons = append(r.Buttons, Button{Label: flee, Area: Rect{482, 4, 150, 72}, Do: r.flee})
}

// flee gives up the run. It asks once, so that a stray tap does no harm.
func (r *Run) flee() {
	if r.fleeAsks == 0 {
		r.fleeAsks = fleeConfirm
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
	if r.game.Screen != Screen(r) {
		return
	}
	if r.Outcome != Fighting {
		r.Hero.recover(dt)
		r.Enemy.recover(dt)
		return
	}
	r.fleeAsks = max(r.fleeAsks-dt, 0)
	r.advance(dt)
	r.layout()
}

func (r *Run) advance(dt time.Duration) {
	hero, enemy := &r.Hero, &r.Enemy
	if r.pause > 0 {
		hero.recover(dt)
		enemy.recover(dt)
		r.pause -= dt
		if r.pause <= 0 {
			r.Message = ""
			r.nextStage()
		}
		return
	}

	// The hero acts first; whoever falls does not strike back.
	r.game.autoAttack(hero, &enemy.Fighter)
	hero.advance(dt, &enemy.Fighter)
	if enemy.Alive() {
		enemy.act(dt, hero, r.game.rng)
		enemy.advance(dt, hero)
	}

	switch {
	case !hero.Alive():
		r.Outcome = Lost
		r.Message = "Defeated - everything from this run is lost."
	case !enemy.Alive():
		hero.rest()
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
	r.Hero.Power += heroPowerPerLevel
}
