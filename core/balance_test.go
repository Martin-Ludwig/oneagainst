package core

import (
	"flag"
	"math/rand/v2"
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

	idle, seen time.Duration
	plans      bool // to finish the running move early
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
	more := map[bool]map[Status]int{true: {}, false: {}} // given on the way, true for the foe
	have := func(onFoe bool, s Status) int {
		if onFoe {
			return foe.Has(s) + more[true][s]
		}
		return f.Has(s) + more[false][s]
	}
	factor := f.factor(foe)
	missing := float64(f.MaxHP - f.HP)
	for _, m := range s.Stages[f.Chains[i].Stage:] {
		takes += m.Time
		energy += m.Energy
		effects := m.Effects
		for _, bonus := range m.Bonus {
			if bonus.If.Is == isHas && have(bonus.If.Who == byFoe, bonus.If.Status) >= bonus.If.Min || bonus.If.Is != isHas && f.holds(bonus.If, foe, b.early > 50) {
				effects = append(effects[:len(effects):len(effects)], bonus.Effects...)
			}
		}
		for _, e := range effects {
			amount := e.Amount * max(e.Hits, 1)
			if e.Per != nil {
				amount += e.Per.Amount * have(e.Per.Who == byFoe, e.Per.Status)
			}
			switch e.Do {
			case doDamage:
				damage := float64(amount) * factor
				if foe.Has(Decoy) > 0 {
					damage *= 0.3
				}
				total += min(damage, float64(foe.HP+foe.Has(Shield))+4)
			case doHeal:
				healed := min(float64(amount), missing)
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
				v := worth[e.Status] * float64(room)
				if (e.Status == Blind || e.Status == Shield || e.Status == Weak) && foe.LoadsBig() {
					v *= 2
				}
				if e.Status == Regen && missing < 10 {
					v = 0
				}
				total += v
				more[onFoe][e.Status] += room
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
				total += 2.5 * float64(min(amount, MaxEnergy-f.Energy))
			case doDrainEnergy:
				total += 3 * float64(min(amount, foe.Energy))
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
	}
	if f.Energy < 11 {
		total += 2.5 * float64(energy)
	} else {
		total += 0.6 * float64(energy)
	}
	return total, energy, takes
}

// next picks a skill that fills the bar.
func (b *bot) next(f, foe *Fighter) int {
	for i, c := range f.Chains {
		if i > 0 && c.Stage > 0 && !c.Skill.Hold && f.CanPress(i) {
			return i
		}
	}
	best, top := 0, 0.0
	for i, c := range f.Chains {
		total, energy, takes := b.value(f, foe, i)
		if c.Skill.Instant() || c.Cooldown > 0 || f.Energy+energy < 0 && c.Stage == 0 || !f.CanPress(i) {
			continue
		}
		if v := total / takes.Seconds(); v > top {
			best, top = i, v
		}
	}
	return best
}

// instant returns a skill worth using at once, or -1.
func (b *bot) instant(f, foe *Fighter) int {
	for i, c := range f.Chains {
		if !c.Skill.Instant() || !f.CanPress(i) {
			continue
		}
		m := c.Next()
		answers := m.Interrupts() || m.Gives(Blind) || m.Gives(Decoy) || len(m.Bonus) > 0 && m.Bonus[0].If.Is == isFoeBigMove
		if answers && f.Energy < 11 && !(b.answers && foe.LoadsBig() && b.seen > 350*time.Millisecond) {
			continue
		}
		total, energy, _ := b.value(f, foe, i)
		if total > 0.55*(3*float64(max(-energy, 0))+1.5*c.Skill.Cooldown.Seconds()) {
			return i
		}
	}
	return -1
}

// play is what the player does in one frame.
func (b *bot) play(f, foe *Fighter, dt time.Duration) Input {
	if foe.LoadsBig() {
		b.seen += dt
	} else {
		b.seen = 0
	}
	if i := b.instant(f, foe); i >= 0 {
		return Input{Skill: i + 1}
	}
	if f.Bar.Move != nil {
		b.idle = 0
		if !b.plans || !f.Bar.InZone() {
			return Input{}
		}
	} else if b.idle += dt; b.idle < b.reaction {
		return Input{}
	}
	b.plans = b.rng.IntN(100) < b.early
	return Input{Skill: b.next(f, foe) + 1}
}

// fights counts what happened in one run.
type fights struct {
	won      bool
	stages   int
	fighting time.Duration
	boss     time.Duration
	hp       int // left at the end, percent
}

// explore lets b play a whole area with the loadout.
func (b *bot) explore(a Area, l Loadout, seed uint64) fights {
	g := NewGame(Options{})
	g.rng = rand.New(rand.NewPCG(seed, 1))
	g.Profile.Supplies, g.Profile.Loadout = a.Supplies, l
	g.startRun(a)
	r := g.Screen.(*Run)
	b = b.fresh(seed)
	var out fights
	for range 60 * 1200 {
		if r.Outcome != Fighting {
			break
		}
		if !r.Between() {
			out.fighting += frame
			if r.Enemy.Boss {
				out.boss += frame
			}
		}
		g.Update(b.play(&r.Hero, &r.Enemy.Fighter, frame), frame)
	}
	out.won, out.stages, out.hp = r.Outcome == Won, r.Stage, r.Hero.HP*100/r.Hero.MaxHP
	return out
}

var bots = []bot{
	{name: "slow", reaction: 400 * time.Millisecond},
	{name: "average", reaction: 200 * time.Millisecond, early: 30, answers: true},
	{name: "good", reaction: 100 * time.Millisecond, early: 80, answers: true},
}

// The areas must be winnable with the skills everyone starts out with, the
// first one by anybody, and a boss should take a while.
func TestBalance(t *testing.T) {
	const runs = 60
	for i, a := range Areas {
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
			case b.name == "good" && i > 0 && (perBoss < 15 || perBoss > 45):
				t.Errorf("%s: the boss took %.1f s", a.Place, perBoss)
			}
		}
	}
}

var search = flag.Bool("search", false, "try many loadouts, takes minutes")

// TestLoadouts looks for loadouts that beat everything and for useless skills:
// go test ./core -run Loadouts -search -v
func TestLoadouts(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	var reachable []*Skill
	for _, a := range Areas {
		for _, s := range Skills {
			if s.Set == a.ID {
				reachable = append(reachable, s)
			}
		}
	}
	rng := rand.New(rand.NewPCG(5, 5))
	pick := func(kind string) string {
		for {
			if s := reachable[rng.IntN(len(reachable))]; s.Slot == kind {
				return s.ID
			}
		}
	}
	b, a := bots[1], Areas[len(Areas)-1]
	type score struct{ tries, wins, stages int }
	scores := map[string]*score{}
	for n := range 1500 {
		l := Loadout{pick(Auto), pick(Heal), pick(Free), pick(Free)}
		if !l.valid() {
			continue
		}
		wins, stages := 0, 0
		for seed := range uint64(4) {
			f := b.explore(a, l, seed)
			stages += f.stages
			if f.won {
				wins++
			}
		}
		if wins == 4 {
			t.Logf("%d: %v wins always", n, l)
		}
		for _, id := range l {
			if scores[id] == nil {
				scores[id] = &score{}
			}
			scores[id].tries += 4
			scores[id].wins += wins
			scores[id].stages += stages
		}
	}
	for _, s := range reachable {
		if c := scores[s.ID]; c != nil {
			t.Logf("%-16s %-4s wins %3d%%, %4.1f stages", s.ID, s.Slot, c.wins*100/c.tries, float64(c.stages)/float64(c.tries))
		}
	}
}
