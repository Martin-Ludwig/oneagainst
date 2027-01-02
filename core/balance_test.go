package core

import (
	"cmp"
	"flag"
	"math/rand/v2"
	"slices"
	"sync"
	"testing"
	"time"
)

// bot is a simulated player who takes what is worth most right now. It knows
// every skill only by its data, so it can play any loadout.
type bot struct {
	name     string
	reaction time.Duration // before pressing after the bar went empty
	early    int           // percent of the moves it finishes early
	answers  bool          // keeps its instants for the big moves of the enemy
	saves    bool          // never uses them for anything else, not even with full energy
	heeds    int           // percent of the auctions in which it uses the called skill
	notices  time.Duration // until it does

	sockets map[string]string // the gems in its equipment
	mould   Mould             // what it has poured
	better  []string          // the skills that the smith made better for it, by their ids
	beaten  []Area            // the bosses it has beaten, nil for those of all areas before
	apart   bool              // both never act at once, whatever it has beaten
	knows   bool              // how the finale in the opera ends
	drifts  bool              // takes the drifted roads
	behind  bool              // comes in through the back door

	dish    *Dish         // eaten before the run
	level   string        // the difficulty, Easy if empty
	parries int           // percent of the heavy moves that it tries to parry
	lazy    bool          // presses what is ready and never looks at the foe
	idles   bool          // presses nothing at all
	grows   bool          // tries out what it finds, see tries
	muddles int           // percent of its choices that are just something ready, not the best
	looks   time.Duration // how often it looks for something to press, all the time if 0

	rests      [2]time.Duration // the same as idle for each of the two while both act at once
	single     bool             // never lets both act at once, although it could
	idle, seen time.Duration
	loads      *Move         // in its bar, as it saw it last
	loaded     time.Duration // and how far that was
	glance     time.Duration // since it last looked
	plans      bool          // to finish the running move early
	keeps      bool          // the called skill
	rng        *rand.Rand
}

func (b *bot) fresh(seed uint64) *bot {
	c := *b
	c.rng = rand.New(rand.NewPCG(seed, 7))
	return &c
}

// worth is what one stack, second or point of a status is worth in damage.
var worth = [statusCount]float64{
	Poison: 8, Burn: 3.5, Bleed: 1.7, Slow: 1, Weak: 1.2, Cracked: 4, Blind: 6, Hex: 5, Shield: 0.9,
	Regen: 1.8, Haste: 3, Rage: 5, Veil: 7, Decoy: 5, Thorns: 2, Ally: 12,
}

// value is what the rest of a combo is worth, and the energy and time it takes.
func (b *bot) value(f, foe *Fighter, i int) (total float64, energy int, takes time.Duration) {
	s := f.Chains[i].Skill
	var mine, his [statusCount]int // given on the way
	have := func(onFoe bool, s Status) int {
		if onFoe {
			return foe.Has(s) + his[s]
		}
		return f.Has(s) + mine[s]
	}
	factor := f.factor(foe)
	missing := float64(f.MaxHP - f.HP)
	grown := float64(f.might(100)) / 100 // everything counts in the HP of the hero
	tally := func(effects []Effect) (total float64) {
		for _, e := range effects {
			amount := e.Amount * max(e.Hits, 1)
			if e.Per != nil {
				amount += e.Per.Amount * have(e.Per.Who == byFoe, e.Per.Status)
			}
			switch e.Do {
			case doDamage:
				damage := float64(amount) * factor * grown
				if foe.Has(Decoy) > 0 {
					damage *= 0.3
				}
				total += min(damage, float64(foe.HP+foe.Has(Shield))+4)
			case doHeal:
				healed := min(float64(amount)*grown, missing)
				if missing*10 > float64(f.MaxHP*4) {
					healed *= 1.6
				}
				total += healed
			case doApply:
				onFoe := e.To == byFoe
				room := statusRules[e.Status].most - have(onFoe, e.Status)
				if statusRules[e.Status].clock == timed {
					room = e.Amount - have(onFoe, e.Status)
				}
				room = max(min(room, e.Amount), 0)
				if s := e.Status; s == Shield || statusRules[s].clock == timed { // the room is in grown points
					room = min(int(grown)*e.Amount, int(grown)*statusRules[s].most) - have(onFoe, s)
					room = max(room, 0) / int(grown)
				}
				v := worth[e.Status] * float64(room) * grown
				if (e.Status == Blind || e.Status == Shield || e.Status == Weak) && foe.LoadsBig() {
					v *= 2
				}
				if e.Status == Regen && missing < 10 {
					v = 0
				}
				total += v
				if onFoe {
					his[e.Status] += room
				} else {
					mine[e.Status] += room
				}
			case doInterrupt:
				if foe.LoadsBig() && foe.steady == 0 {
					total += 14
				} else if foe.Bar.Move != nil && foe.steady == 0 {
					total += 3
				}
			case doConsume:
				total -= float64(have(e.Who == byFoe, e.Status)) * worth[e.Status] / 2
			case doCleanse:
				for _, s := range cleanseOrder {
					if f.Has(s) > 0 && amount > 0 {
						total, amount = total+3, amount-1
					}
				}
			case doStrip:
				for _, s := range stripOrder {
					if foe.Has(s) > 0 && amount > 0 {
						total, amount = total+5, amount-1
					}
				}
			case doGainEnergy:
				total += 2.5 * grown * float64(min(amount, MaxEnergy-f.Energy))
			case doDrainEnergy:
				total += 3 * grown * float64(min(amount, foe.Energy))
			case doLoseHP:
				if total -= 0.8 * float64(amount); f.HP*10 < f.MaxHP*4 {
					total -= 2.2 * float64(amount)
				}
			case doSpeedCooldowns:
				for _, c := range f.Chains {
					if c.Cooldown > 2*time.Second {
						total += float64(e.Seconds)
					}
				}
			}
		}
		return total
	}
	holds := func(c Condition) bool {
		if c.Is == isHas {
			return have(c.Who == byFoe, c.Status) >= c.Min
		}
		return f.holds(c, foe, b.early > 50)
	}
	for _, m := range s.Stages[f.Chains[i].Stage:] {
		takes += f.takes(m.Time)
		energy += m.Energy
		effects := slices.Clone(m.Effects)
		for _, bonus := range m.Bonus {
			if holds(bonus.If) {
				effects = append(effects, bonus.Effects...)
			}
		}
		if m.Link != nil && holds(m.Link.If) {
			effects = append(effects, m.Link.Effects...)
		}
		if f.follows(f.Waiting, &m, foe, b.early > 50) {
			effects = append(effects, f.Waiting.Follow.Effects...)
		}
		total += tally(effects)
		// What it leaves behind is worth less, because it takes another move.
		if l := m.Follow; l != nil && (f.Waiting == nil || f.Waiting.Skill != s) && (l.If == nil || holds(*l.If)) {
			total += 0.7 * tally(l.Effects)
		}
	}
	if p := s.Lasting; p != nil {
		total += lasts(p, f, f.takes(lastingTime)-f.Chains[i].power)
	}
	if f.Energy < 11 {
		total += 2.5 * grown * float64(energy)
	} else {
		total += 0.6 * grown * float64(energy)
	}
	return total, energy, takes
}

// lasts is what a lasting power is worth that gets so much more time.
func lasts(p *Passive, f *Fighter, more time.Duration) (total float64) {
	left := more.Seconds()
	for _, e := range p.Effects {
		var one float64
		switch e.Do {
		case doDamage:
			one = float64(e.Amount*f.Power) / 100
		case doHeal:
			one = float64(e.Amount)
		case doApply:
			one = worth[e.Status] * float64(e.Amount)
		case doModify:
			one = map[string]float64{statDamage: 0.12, statDamageTaken: -0.06, statHealing: 0.03, statGate: 0.1}[e.Stat] * float64(e.Amount)
		}
		every := map[string]float64{onAlways: 1, onAutoHit: 0.8, onHitTaken: 2, onEarlyFinish: 2}[p.Trigger]
		total += one * left / max(every, p.Seconds.Seconds())
	}
	return total
}

// reserve is the energy that nobody should spend on anything else: who has lost a lot of HP
// keeps enough for the healing skill as soon as it is ready.
func (b *bot) reserve(f *Fighter) int {
	for _, c := range f.Chains {
		if c.Skill.Slot == Heal && c.Cooldown < 2*time.Second && (f.MaxHP-f.HP)*4 > f.MaxHP {
			return c.Skill.cost()
		}
	}
	return 0
}

// next picks a skill that fills the bar, 0 if the basic attack should go on.
func (b *bot) next(f, foe *Fighter) int { return b.nextOf(f, foe, Nobody) }

// nextOf is the same with only the skills of one of the two, unless that is Nobody.
func (b *bot) nextOf(f, foe *Fighter, who Hero) int {
	best, top := 0, 0.0
	muddled := b.muddles > 0 && b.rng.IntN(100) < b.muddles
	for i, c := range f.Chains {
		total, energy, takes := b.value(f, foe, i)
		if i > 0 && who != Nobody && Pieces[i].Hers != (who == Riva) {
			continue
		}
		if c.Skill.Instant() || f.Energy+energy < 0 || i > 0 && !f.CanPress(i) {
			continue
		}
		if energy < 0 && c.Skill.Slot != Heal && f.Energy+energy < b.reserve(f) {
			continue
		}
		v := total / takes.Seconds()
		if muddled && i > 0 {
			v = 1 + 1000*b.rng.Float64()
		}
		if v > top {
			best, top = i, v
		}
	}
	return best
}

// instant returns a skill worth using at once, or -1.
func (b *bot) instant(f, foe *Fighter) int {
	for i, c := range f.Chains {
		if !c.Skill.Instant() || !f.CanPress(i) || f.InVain(i, foe) {
			continue
		}
		m := c.Next()
		answers := m.Interrupts() || m.Gives(Blind) || m.Gives(Decoy) || len(m.Bonus) > 0 && m.Bonus[0].If.Is == isFoeBigMove
		if answers && (b.saves || f.Energy < 11) && !(b.answers && foe.LoadsBig() && b.seen > 350*time.Millisecond) {
			continue
		}
		total, energy, _ := b.value(f, foe, i)
		if !answers && energy < 0 && c.Skill.Slot != Heal && f.Energy+energy < b.reserve(f) {
			continue
		}
		if total > 0.55*float64(f.might(100))/100*(3*float64(max(-energy, 0))+1.5*c.Skill.Cooldown.Seconds()) {
			return i
		}
	}
	return -1
}

// play is what the player does in one frame.
func (b *bot) play(f, foe *Fighter, dt time.Duration) Input {
	if b.lazy || b.idles {
		return b.watch(f, foe)
	}
	if foe.LoadsBig() {
		b.seen += dt
	} else {
		b.seen, b.keeps = 0, false
	}
	if b.seen == dt && slices.ContainsFunc(f.Chains, func(c Chain) bool { return c.Called }) {
		b.keeps = b.rng.IntN(100) < b.heeds
	}
	if b.seen == dt && f.MayParry(foe) && b.rng.IntN(100) < b.parries {
		b.plans = true
	}
	if b.keeps && b.seen > b.notices {
		for i, c := range f.Chains {
			if c.Called && f.CanPress(i) && (f.Bar.Move == nil || f.Strikes() || f.Bar.InZone() || foe.Bar.Progress() > 0.8) {
				return Input{Key: Key(f.Place(i) + 1)}
			}
		}
	}
	if b.glance += dt; b.glance < b.looks {
	} else if i := b.instant(f, foe); i >= 0 {
		b.glance = 0
		return Input{Key: Key(f.Place(i) + 1)}
	}
	if f.Bar.Move != b.loads || f.Bar.Charged < b.loaded { // a new move
		b.plans, b.idle = b.rng.IntN(100) < b.early || f.MayParry(foe) && b.rng.IntN(100) < b.parries, 0
	}
	b.loads, b.loaded, b.idle = f.Bar.Move, f.Bar.Charged, b.idle+dt
	if f.Duet != nil {
		return b.playBoth(f, foe)
	}
	late := f.Bar.InZone()
	if late && !b.plans || !late && (!f.Strikes() || b.idle < b.reaction) {
		return Input{}
	}
	i := b.next(f, foe)
	if i == 0 {
		if !late {
			return Input{}
		}
		// any button finishes the move, best one that does nothing else
		i = max(slices.IndexFunc(f.Chains[1:], func(c Chain) bool { return c.Cooldown > 0 })+1, 1)
	}
	return Input{Key: Key(f.Place(i) + 1)}
}

// playBoth is play while both act at once: the clock for a perfect finish, and a skill for
// whoever has none in the bar.
func (b *bot) playBoth(f, foe *Fighter) Input {
	lanes := f.Lanes()
	if next := f.ClockOf(); b.plans && next != Nobody {
		if bar := lanes[one(next == Riva)].Bar; bar.InZone() && !bar.Missed {
			b.plans = false
			return Input{Key: KeyA}
		}
	}
	for i, l := range lanes {
		if !l.Strikes {
			b.rests[i] = 0
			continue
		}
		if b.rests[i] += frame; l.Bar.InZone() || b.rests[i] < b.reaction {
			continue
		}
		if i := b.nextOf(f, foe, l.Hero); i > 0 {
			return Input{Key: Key(f.Place(i) + 1)}
		}
	}
	return Input{}
}

// watch is a player who presses, whenever no other skill loads, the healing skill after some
// damage or else whatever is ready.
func (b *bot) watch(f, foe *Fighter) Input {
	if b.idles || !f.Strikes() {
		return Input{}
	}
	for i := 1; i < len(f.Chains); i++ {
		if s := f.Chains[i].Skill; f.CanPress(i) && (s.Slot != Heal || f.HP*2 < f.MaxHP) {
			return Input{Key: Key(f.Place(i) + 1)}
		}
	}
	return Input{}
}

// fights counts what happened in one run.
type fights struct {
	won      bool
	stages   int
	fighting time.Duration
	boss     time.Duration
	hp       int // left at the end, percent
}

// before are the areas that come before a.
func before(a Area) []Area {
	all := Places()
	return all[:slices.IndexFunc(all, func(b Area) bool { return b.ID == a.ID })]
}

// run lets b play a whole area with the loadout. each is called in every frame
// of a fight.
func (b *bot) run(a Area, l Loadout, seed uint64, each ...func(r *Run)) *Run {
	g := NewGame(Options{})
	g.rng = rand.New(rand.NewPCG(seed, 1))
	g.Profile.Difficulty = b.level
	g.Profile.Supplies, g.Profile.Loadout, g.Profile.Sockets = a.Supplies, l, b.sockets
	beaten := b.beaten
	if beaten == nil {
		beaten = before(a)
	}
	for _, a := range beaten {
		g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
	}
	g.Profile.Mould, g.Profile.Upgrades = b.mould, b.better
	if *atOnce == "on" || *atOnce != "off" && !b.apart && slices.ContainsFunc(beaten, func(a Area) bool { return a.ID == cherryFinale.ID }) {
		g.Profile.Seen = append(g.Profile.Seen, ending.Key, sparkSeen)
	}
	g.Profile.Nights = map[string]int{a.ID: int(seed)} // whoever comes back sees all of them
	if b.dish != nil {
		g.Profile.Seen = append(g.Profile.Seen, platesKey)
		g.Profile.Dish, g.Profile.Cooked = b.dish.Key, true
		for _, d := range dishes {
			g.Profile.Dishes = append(g.Profile.Dishes, d.Key)
		}
	}
	if b.behind {
		g.startBehind(a)
	} else {
		g.startRun(a)
	}
	r := g.Screen.(*Run)
	b = b.fresh(seed)
	for range 60 * 1200 {
		if r.Outcome != Fighting {
			break
		}
		if !r.Between() && g.Screen == Screen(r) {
			for _, f := range each {
				f(r)
			}
		}
		g.Update(b.press(r), frame)
	}
	return r
}

// press is what the player does in one frame of a run.
func (b *bot) press(r *Run) Input {
	if r.Drills() { // nobody gets around that
		return Input{Key: KeyA}
	}
	if r.Forking() {
		r.take(one(b.drifts))
		return Input{}
	}
	if s, ok := r.game.Screen.(*Story); ok { // in the middle of the run
		deed := s.Slide().Button != "" && len(s.Slide().Looks) == 0
		return Input{Back: !deed, Confirm: deed}
	}
	if r.Speaking() || r.Enemy.Trail.Opens() {
		return Input{Confirm: true}
	}
	if r.Offered() > 0 { // it answers, whatever that is
		if !r.Buttons[0].Disabled {
			r.Buttons[0].Do()
		}
		return Input{}
	}
	if r.Hero.Polite && !r.Between() && r.fights() { // a foe who never attacks: every second one is left in peace
		return Input{Key: [...]Key{KeyA, KeySelect}[b.rng.IntN(2)]}
	}
	if a := r.AtOnce(); a != nil && !b.single && r.fights() && !r.Between() && r.notAtOnce(a) == "" {
		return Input{Up: true}
	}
	in := b.play(&r.Hero, &r.Enemy.Fighter, frame)
	if r.Hall != nil && r.Hall.Tired && (r.Hall.Almost > 0 || b.knows) { // it has understood
		return Input{}
	}
	return in
}

// explore plays like run and counts what happened.
func (b *bot) explore(a Area, l Loadout, seed uint64) fights {
	var out fights
	r := b.run(a, l, seed, func(r *Run) {
		if r.Offered() > 0 { // it is said, not fought
			return
		}
		out.fighting += frame
		if r.Enemy.Boss || r.aside != nil { // with its little ones
			out.boss += frame
		}
	})
	out.won, out.stages, out.hp = r.Outcome == Won, r.Stage, r.Hero.HP*100/r.Hero.MaxHP
	return out
}

var bots = []bot{
	{name: "slow", parries: 25, reaction: 400 * time.Millisecond, heeds: 40, notices: 1500 * time.Millisecond},
	{name: "average", parries: 60, reaction: 200 * time.Millisecond, early: 30, answers: true, heeds: 75, notices: 800 * time.Millisecond},
	{name: "good", parries: 90, reaction: 100 * time.Millisecond, early: 80, answers: true, heeds: 95, notices: 400 * time.Millisecond},
}

// casual is a real player on a phone: slow to see things, often late, and with an eye on the
// fight instead of the numbers. Normal has to be fair for them, see TestNormalIsFair.
var casual = bot{name: "casual", parries: 25, reaction: 600 * time.Millisecond, early: 20, answers: true, heeds: 50, notices: 1200 * time.Millisecond, muddles: 60, looks: 1200 * time.Millisecond}

// The areas must be winnable with the skills everyone starts out with, the
// first one by anybody, and a boss should take a while.
func TestBalance(t *testing.T) {
	const runs = 60
	for i, a := range Areas {
		t.Run(a.ID, func(t *testing.T) {
			t.Parallel()
			for _, b := range bots {
				wins, stages, hp, bosses := 0, 0, 0, 0
				var fighting, boss time.Duration
				for seed := range uint64(runs) {
					f := b.explore(a, defaultLoadout, seed)
					stages += f.stages
					fighting += f.fighting
					if f.won {
						wins++
						hp += f.hp
					}
					if f.stages == a.Stages {
						bosses++
						boss += f.boss
					}
				}
				perBoss := boss.Seconds() / float64(max(bosses, 1))
				t.Logf("%-13s %-8s won %2d of %d, %4.1f stages, %4.1f s per fight, boss %4.1f s, %2d%% HP left",
					a.Place, b.name, wins, runs, float64(stages)/runs, fighting.Seconds()/float64(stages), perBoss, hp/max(wins, 1))
				switch {
				case i == 0 && wins < runs*3/4:
					t.Errorf("%s: the %s player won only %d of %d", a.Place, b.name, wins, runs)
				case b.name == "good" && wins < runs/2:
					t.Errorf("%s: the good player won only %d of %d", a.Place, wins, runs)
				case b.name == "good" && i > 0 && !a.Boss.peaceful && (perBoss < 15 || perBoss > 45):
					t.Errorf("%s: the boss took %.1f s", a.Place, perBoss)
				}
			}
		})
	}
}

// atOnce measures with and without the rule: "auto" has it wherever the story does.
var atOnce = flag.String("atonce", "auto", "whether both can act at once: on, off or auto")

var (
	search = flag.Bool("search", false, "try many loadouts, takes a minute")
	harder = flag.Int("harder", 130, "power of the enemies in percent for the search")
)

// tougher is an area whose enemies hit harder, to tell strong loadouts apart.
func tougher(a Area, power int) Area {
	set := *a.Set
	set.Enemies = slices.Clone(set.Enemies)
	for i := range set.Enemies {
		set.Enemies[i].Power = set.Enemies[i].Power * power / 100
	}
	set.Boss.Power = set.Boss.Power * power / 100
	a.Set = &set
	return a
}

// TestLoadouts looks for loadouts that beat everything and for useless skills:
// go test ./core -run Loadouts -search -v
func TestLoadouts(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	var reachable []*Skill
	for _, a := range Areas {
		for _, s := range Skills {
			if s.Set == a.ID && s.ready(someday()) {
				reachable = append(reachable, s)
			}
		}
	}
	rng := rand.New(rand.NewPCG(5, 5))
	pick := func(kind string) string {
		for {
			if s := reachable[rng.IntN(len(reachable))]; s.Kind() == kind {
				return s.ID
			}
		}
	}
	b, a := bots[1], tougher(Areas[len(Areas)-1], *harder)
	b.beaten = Places() // so that every skill is of use
	type score struct{ tries, wins, stages int }
	type result struct {
		l            Loadout
		stages, wins int
		fighting     time.Duration
	}
	var results []result
	scores := map[string]*score{}
	for range 2000 {
		l := Loadout{pick(Auto), pick(Heal), pick(Elite), pick(Support), pick(Attack)}
		wins, stages := 0, 0
		fighting := time.Duration(0)
		for seed := range uint64(4) {
			f := b.explore(a, l, seed)
			stages += f.stages
			fighting += f.fighting
			if f.won {
				wins++
			}
		}
		results = append(results, result{l, stages, wins, fighting / time.Duration(stages)})
		for _, id := range l {
			if scores[id] == nil {
				scores[id] = &score{}
			}
			scores[id].tries += 4
			scores[id].wins += wins
			scores[id].stages += stages
		}
	}
	slices.SortFunc(results, func(a, b result) int { return cmp.Or(b.wins-a.wins, b.stages-a.stages, int(a.fighting-b.fighting)) })
	for _, r := range results[:20] {
		t.Logf("%v: %d wins, %d stages, %.1f s per fight", r.l, r.wins, r.stages, r.fighting.Seconds())
	}
	for _, s := range reachable {
		if c := scores[s.ID]; c != nil {
			t.Logf("%-16s %-7s wins %3d%%, %4.1f stages", s.ID, s.Kind(), c.wins*100/c.tries, float64(c.stages)/float64(c.tries))
		}
	}
}

// Hiding behind shields must not be the best way through the areas: loadouts
// that also strike should get at least as far, and be faster.
func TestTurtlesAreNotTheBest(t *testing.T) {
	turtles := []Loadout{
		{"basic_blade", "basic_breather", "basic_poison", "wild_shell", "basic_kick"},
		{"basic_blade", "basic_breather", "basic_poison", "basic_guard", "basic_kick"},
		{"basic_blade", "basic_breather", "basic_poison", "basic_guard", "ritual_ward"},
		{"basic_blade", "basic_recovery", "basic_poison", "fire_ash", "basic_kick"},
		{"basic_blade", "basic_breather", "fire_kindling", "wild_shell", "basic_kick"},
		{"basic_blade", "wild_bear", "fire_kindling", "basic_guard", "ritual_ward"},
		{"clock_gears", "clock_oil", "clock_spring", "clock_shell", "basic_kick"},
		{"clock_gears", "clock_oil", "basic_poison", "basic_guard", "basic_kick"},
		{"wild_claw", "wild_bear", "wild_croc", "wild_shell", "basic_kick"},
		{"fire_gloves", "wild_bear", "fire_kindling", "fire_ash", "basic_kick"},
		{"ritual_bell", "basic_recovery", "ritual_howl", "basic_guard", "ritual_ward"},
	}
	strikers := []Loadout{
		{"wild_claw", "basic_breather", "wild_croc", "basic_guard", "fire_haze"},
		{"basic_blade", "wild_bear", "wild_croc", "basic_guard", "basic_kick"},
		{"fire_gloves", "basic_breather", "fire_sunfall", "basic_guard", "wild_roar"},
		{"ritual_bell", "ritual_meal", "ritual_howl", "wild_wolves", "basic_kick"},
		{"fire_gloves", "fire_sear", "fire_kindling", "basic_guard", "fire_flash"},
		{"basic_blade", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"},
		{"wild_claw", "basic_breather", "wild_croc", "basic_guard", "basic_kick"},
		{"basic_blade", "wild_bear", "basic_heavy", "basic_guard", "basic_kick"},
		{"basic_blade", "basic_blood", "basic_heavy", "basic_guard", "basic_kick"},
		{"basic_blade", "wild_bear", "fire_sunfall", "basic_guard", "wild_roar"},
		{"basic_blade", "basic_blood", "basic_poison", "basic_guard", "basic_kick"},
		{"clock_gears", "basic_breather", "clock_pendulum", "basic_guard", "basic_kick"},
		{"clock_gears", "wild_bear", "clock_spring", "basic_guard", "clock_cuckoo"},
		{"fire_gloves", "fire_sear", "clock_pendulum", "basic_guard", "basic_kick"},
		{"neon_pistol", "neon_patch", "neon_rail", "basic_guard", "neon_glitch"},
		{"neon_pistol", "fire_sear", "neon_rail", "neon_drone", "basic_kick"},
	}
	// The enemies hit much harder here, or everybody would win.
	b := bots[1]
	b.beaten = Places()
	areas := someAreas(24)
	measure := func(l Loadout) (stages float64) {
		var fighting time.Duration
		wins, count := 0, 0
		for _, a := range areas {
			for seed := range uint64(12) {
				f := b.explore(tougher(a, 140), l, seed)
				stages += float64(f.stages) / float64(a.Stages)
				count += f.stages
				fighting += f.fighting
				if f.won {
					wins++
				}
			}
		}
		runs := float64(12 * len(areas))
		stages /= runs
		t.Logf("%v: %3.0f%% of the way, won %2d of %.0f, %.1f s per fight", l, 100*stages, wins, runs, fighting.Seconds()/float64(count))
		return stages + float64(wins)/runs
	}
	best := func(all []Loadout) float64 {
		found := make([]float64, len(all))
		var wait sync.WaitGroup
		for i, l := range all {
			wait.Go(func() { found[i] = measure(l) })
		}
		wait.Wait()
		return slices.Max(found)
	}
	if hide, strike := best(turtles), best(strikers); hide > strike {
		t.Errorf("turtles %.2f, strikers %.2f", hide, strike)
	}
}

// someAreas are n of all areas, spread evenly over the acts. What compares pieces of equipment
// needs no more, and does not take longer with every act.
func someAreas(n int) (some []Area) {
	n = min(n, len(Areas))
	for i := range n {
		some = append(some, Areas[i*len(Areas)/n])
	}
	return some
}
