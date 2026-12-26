package core

import "time"

// Lid is on the crate in the finale on the market. As long as it holds, a warm gust gets
// out now and then. It hurts both, and the foe more, because she stands before it.
//
// She is never beaten. With a third of her HP left the lid flies open, and all three push
// it down together: every move that lands is a step, a perfect one is two, whatever it
// does. The summer pushes back, but nobody can lose any more.
type Lid struct {
	Open  bool
	Steps int           // of LidSteps
	Since time.Duration // it is open, or the fight began
	Gusts int
	Gust  time.Duration // since the last one

	clean, landed int // of the deeds of the hero, already counted
}

// Share is how far the lid is down, from 0 to 1.
func (l *Lid) Share() float32 { return float32(l.Steps) / LidSteps }

// crossed is how often a clock that ticks every so often has ticked in the last dt.
func (l *Lid) crossed(every, dt time.Duration) int {
	return int(l.Since/every - (l.Since-dt)/every)
}

// blow lets the summer out of the crate as long as she fights.
func (r *Run) blow(dt time.Duration) {
	l, hero, foe := r.Lid, &r.Hero, &r.Enemy
	l.Since += dt
	l.Gust += dt
	if l.crossed(gustEvery, dt) > 0 {
		l.Gusts++
		l.Gust = 0
		hero.lose(min(gustHurtsHero, hero.HP-1), noStatus)
		foe.lose(gustHurtsFoe, noStatus)
	}
	if foe.HP > foe.floor {
		return
	}
	*l = Lid{Open: true, Gusts: l.Gusts, clean: hero.Deeds.Clean, landed: hero.Deeds.Landed}
	foe.rest() // she turns around to the crate
	foe.Scarf, foe.Safe = false, true
	hero.shed(int(statusCount), cleanseOrder)
	if p := &r.game.Profile; !p.has(lidKey) {
		r.Words = Words{Lines: []string{textPushTogether}, key: lidKey}
		return
	}
	r.say(textPushTogether)
}

// shut lets all three push. The bar of the hero and all that is in it go on.
func (r *Run) shut(dt time.Duration) {
	l, hero, foe := r.Lid, &r.Hero, &r.Enemy
	r.game.autoAttack(hero, &foe.Fighter)
	hero.advance(dt, &foe.Fighter)
	foe.recover(dt)
	l.Since += dt
	l.Gust += dt
	d := &hero.Deeds
	l.Steps += d.Landed - l.landed + d.Clean - l.clean + l.crossed(nanaPushes, dt)
	l.landed, l.clean = d.Landed, d.Clean
	if l.Steps < LidSteps && l.crossed(summerPushes, dt) > 0 {
		l.Steps = max(l.Steps-summerSteps, 0)
		l.Gusts++
		l.Gust = 0
	}
	if l.Steps < LidSteps {
		r.watch(false)
		return
	}
	l.Steps = LidSteps
	hero.rest()
	foe.floor, foe.HP = 0, 0
	r.cleared()
	r.watch(true)
}
