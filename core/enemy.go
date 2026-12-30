package core

import (
	"math/rand/v2"
	"slices"
	"time"
)

// Enemy is a fighter that acts on its own.
type Enemy struct {
	Fighter
	Boss     bool
	Overtime int                         // how often it grew stronger because the fight takes so long
	tells    func(key, line string) bool // see Bout.Once
	easy     bool                        // see Bout.Easy
	Fought   int                         // how many fights the two have had with this one, over all runs
	Peaceful bool                        // it never attacks, see peace.go
	yields   bool                        // the fight is won although it still stands
	pause    time.Duration               // between two moves
	wait     time.Duration               // until the next one
	shy      int                         // the skill that was interrupted, 0 for none
	plan     int                         // the skill it saves up for, 0 for none
	fighting time.Duration

	Late  bool          // it lost half of its HP and sells the morning
	Dawn  int           // so much of that the hero kept, up to DawnSteps
	Since time.Duration // it is late
	lot   int           // the skill it called last
	kept  int           // the hero had kept so many

	Asleep  time.Duration // for how long it has been napping, 0 while it is awake
	naps    bool          // it still will, once half of its HP is gone
	waits   string        // the skill that is kept for the low tide
	answer  string        // the skill that answers big moves
	line    string        // what it says about its own rule, for the run to show
	said    []string      // what it has said already
	saying  []string      // what waits until the line before was read
	silent  time.Duration // left until then
	mirrors bool          // it still turns the hero around, at the same moment

	formLeft time.Duration // until it changes its form
	stamps   stampPlan     // its own rules, empty if it goes by those of the area
	inspects bool          // it runs out of ink in the end

	Dozes time.Duration // time left asleep, because of a helper
	Herd  *Herd         // nil if it does not count
	taped bool          // it has taped a skill of the hero
	tapes bool          // it is about to
	seen  int           // of its own moves that landed, for its rule
	told  int           // and of its empty drawers

	// Of the first world of the second saga, see august.go.
	Heaps    bool // it heaps up snow
	Lifts    bool // he lifts one load after the other, see picnic.go
	lifting  bool // since the last frame
	Nibbles  bool // it eats carrots
	Carrots  int  // that are left
	Scarves  int  // that were finished
	knits    bool
	stitches int // that were on the needles before
	fallen   int // of what was spilled, already seen to

	little      []EnemyKind // those it sends once half of its HP is gone
	past        []moment    // the last seconds, the oldest first
	sinceMoment time.Duration
}

// newEnemy returns an enemy of the given kind as it appears on a stage.
func newEnemy(k EnemyKind, stage int, boss bool) Enemy {
	up := stage - 1
	hp := (k.HP + up*enemyHPPerStage) * enemyHP / 100
	if boss {
		hp = hp * bossHP / 100
	}
	e := Enemy{
		Boss: boss,
		Fighter: Fighter{
			Name: k.Name, HP: hp, MaxHP: hp,
			Power: ((k.Power+up*enemyPowerPerStage)*enemyPower + 50) / 100, Energy: startEnergy,
			Chains: append(equip(k.Skills), chainsOf(k.own)...), announces: true,
		},
		pause: k.Pause, wait: k.Pause, little: k.little, naps: k.naps, mirrors: k.mirrors, waits: k.waits,
	}
	e.Peaceful = k.peaceful
	e.drifts, e.mimics, e.stamps = k.drifts, k.mimics, k.stamps
	e.inspects = len(k.stamps.rules) == int(ruleCount)
	if k.stretches {
		e.Form, e.formLeft = 1, stretchLasts
	}
	if k.files {
		e.Cabinet = &Cabinet{shut: cabinetShut}
	}
	switch {
	case k.wraps:
		e.Paper = &Paper{Layers: PaperLayers}
	case k.counts:
		e.Herd = &Herd{landed: -1}
	case k.sits:
		e.Barrel = &Barrel{}
	}
	e.Heaps, e.Nibbles, e.knits, e.Lifts = k.heaps, k.nibbles, k.knits, k.lifts
	if k.nibbles {
		e.Carrots = CarrotsAtFirst
	}
	if k.whistles {
		e.Whistle = &Whistle{}
	}
	if k.heats {
		e.Oven = &Oven{}
	}
	if k.echoes {
		e.Ears, e.wait = &Ears{}, 0
	}
	switch {
	case k.paints:
		e.Paint = &Paint{Rubbed: time.Hour}
	case k.flies:
		e.Flag = &Flag{}
	case k.sloshes:
		e.Slosh = &Slosh{}
	case k.asks:
		e.Asking = &Asking{Clock: asksFirst, Age: time.Hour}
	case k.tips:
		e.House = &House{Tips: true, Lean: Forward}
	case k.drives:
		e.Rails = &Rails{At: -1}
	case k.ends:
		e.Ends = newEnds(hp)
	case k.sleepy:
		e.Sleepy = &Sleepy{Since: time.Hour}
	case k.builds:
		e.Sand = &Sand{Fell: time.Hour}
	case k.covers:
		e.Cloth = &Cloth{}
	case k.crawls:
		e.Trail = &Trail{}
	case k.turns:
		e.Hedge = &Hedge{}
	case k.shares:
		e.Sweater = &Sweater{Since: time.Hour}
	case k.votes:
		e.Votes = &Votes{Since: time.Hour}
	case k.nods:
		e.Nodder = &Nodder{Since: time.Hour}
		e.floor = hp * nodKeeps / 100
	case k.trick != nil:
		e.Tricks = []Trick{k.trick()}
	case k.insists:
		e.Manners = &Manners{Waits: mannersWait, Since: time.Hour, opens: true}
	case k.folds:
		e.Hem = &Hem{Since: time.Hour}
		e.Chains[tuckMove].Empty = true // or she would choose it
		e.floor = e.mark()
	case k.laughs:
		e.Temper = &Temper{need: laughNeeds, laughs: true}
	}
	if k.answer != nil {
		e.answer, e.even = k.answer.ID, true
		e.Chains = append(e.Chains, Chain{Skill: k.answer})
	}
	return e
}

// act starts the next move after a pause. An interrupted enemy is dazed for a
// moment and leaves that skill alone until it is steady again.
func (e *Enemy) act(dt time.Duration, hero *Fighter, rng *rand.Rand) {
	if e.Post != nil && e.repeat(dt, hero) {
		return
	}
	if e.Hem != nil {
		e.dress(dt)
	}
	if e.agree(dt, hero) || !e.Alive() {
		return
	}
	if e.play(dt, hero, rng) || !e.Alive() || !hero.Alive() || e.Peaceful {
		return
	}
	e.house(dt, hero, rng)
	if e.Oven != nil {
		e.Oven.glow(dt)
		if e.halved() {
			e.remark(textSmellsGood)
		}
	}
	if e.Ears != nil {
		e.listen(dt, hero)
		if !hero.Alive() {
			return
		}
	}
	switch {
	case e.Paint != nil:
		e.dry(dt, hero)
	case e.Flag != nil:
		e.fly(dt, hero)
	case e.Slosh != nil:
		e.slosh(dt, hero)
	case e.Asking != nil:
		if e.ask(dt, hero); !hero.Alive() || !e.Alive() {
			return
		}
	case e.Temper != nil:
		e.brood(dt, hero)
	}
	if e.Whistle != nil {
		e.Whistle.pass(dt)
	}
	if e.House != nil && e.House.Tips && e.sway(dt, hero) {
		return
	}
	switch {
	case e.Rails != nil:
		e.brake(dt, hero)
	case e.Ends != nil:
		e.dangle(dt)
	}
	if e.Asleep > 0 {
		e.nap(dt, hero)
		return
	}
	if e.Dozes = max(e.Dozes-dt, 0); e.Dozes > 0 {
		return
	}
	e.fighting += dt
	e.stretch(dt)
	e.file(dt, hero)
	e.inspect()
	if e.Hides() {
		e.remark(textLookAway)
	}
	e.bargain(dt, hero)
	e.remember(dt, hero)
	if e.fighting >= overtimeAfter {
		e.fighting -= overtimeEvery
		e.Power += e.Power * overtimePower / 100
		e.Overtime++
	}
	if e.Interrupted > 0 {
		e.shy, e.plan, e.wait = e.charging, 0, e.pause
		return
	}
	if e.Adrift() {
		e.remark(textDrifts)
	}
	if e.replies(hero) {
		return
	}
	if e.Bar.Move != nil {
		e.hold(dt, hero)
		return
	}
	if e.Drift > 0 || e.Halt > 0 { // it does not get to do anything
		return
	}
	e.wait -= dt
	if e.wait > 0 {
		return
	}
	e.press(e.choose(hero, rng), hero)
	e.departs()
	e.call(hero, rng)
	e.wait = e.pause
}

// choose picks the next skill. An enemy goes on with an open combo. Otherwise
// it plans one and attacks until it has the energy for all of it, so that the
// hero can see the big moves coming.
func (e *Enemy) choose(hero *Fighter, rng *rand.Rand) int {
	if e.steady == 0 {
		e.shy = 0
	}
	if e.Ears.opens() {
		e.Ears.began = true
		return firstMove
	}
	var ready []int
	for i, c := range e.Chains {
		if i == 0 || i == e.shy || c.Cooldown > 0 || c.Empty || c.Rests || c.Skill.ID == e.answer {
			continue
		}
		if c.Stage > 0 {
			if e.CanPress(i) {
				return i
			}
		} else if e.sensible(c.Skill, hero) {
			ready = append(ready, i)
		}
	}
	if e.waits != "" && e.halved() { // it comes as soon as it hits at low tide, and not before
		if i := slices.IndexFunc(ready, func(i int) bool { return e.Chains[i].Skill.ID == e.waits }); i >= 0 {
			if e.CanPress(ready[i]) && e.wouldLandLow(e.Chains[ready[i]].Next()) {
				return ready[i]
			}
			e.remark(textWaits)
			ready = slices.Delete(ready, i, i+1)
		}
	}
	for _, i := range ready { // an auction does not wait, and neither does what was kept
		if m := &e.Chains[i].Skill.Stages[0]; m.Sells() || m.Kept() || m.Floods() && e.low() {
			return i
		}
	}
	planned := false
	for _, i := range ready {
		planned = planned || i == e.plan
	}
	if !planned {
		if e.plan = 0; len(ready) > 0 {
			e.plan = ready[rng.IntN(len(ready))]
		}
	}
	if i := e.plan; i > 0 && e.Energy >= e.cost(e.Chains[i].Skill) {
		e.plan = 0
		return i
	}
	return 0
}

// sensible reports whether s does any good now: no healing while in good
// health, and nothing that uses up stacks when there are hardly any.
func (e *Enemy) sensible(s *Skill, hero *Fighter) bool {
	if s.Slot == Heal && e.HP*4 > e.MaxHP*3 {
		return false
	}
	if len(s.Stages) > 1 {
		return true
	}
	for _, effect := range s.Stages[0].Effects {
		switch {
		case effect.Do == doSell && (e.fighting < firstCall || len(hero.lots()) == 0):
			return false
		case effect.Do == doTake && !slices.ContainsFunc(stripOrder, func(s Status) bool { return hero.Has(s) > 0 }):
			return false
		}
		if (effect.Do == doRewind || effect.Do == doHold) && !e.halved() {
			return false
		}
		if effect.Do != doConsume {
			continue
		}
		who, enough := &e.Fighter, 2
		if effect.Who == byFoe {
			who = hero
		}
		if effect.Status == Shield {
			enough = 10
		}
		if who.Has(effect.Status) < enough {
			return false
		}
	}
	return true
}
