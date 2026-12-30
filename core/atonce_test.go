package core

import (
	"flag"
	"fmt"
	"strings"
	"testing"
	"time"
)

// The skills of the first loadout: 1 and 4 of one of them, and so on, see Pieces.
func skillsOf(hers bool) (all []int) {
	for i := 1; i < len(Pieces); i++ {
		if Pieces[i].Hers == hers {
			all = append(all, i)
		}
	}
	return all
}

// pair is a fight after the act, with so many sparks.
func pair(t *testing.T, sparks int) (*Run, *AtOnce) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Sparks = Normal, sparks
	g.Profile.Seen = append(g.Profile.Seen, parryKey, sparkSeen)
	r := started(g, Areas[0])
	r.Hero.Duo, r.Intro = true, 0
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	r.layout()
	return r, r.AtOnce()
}

// duetting is the same with both at work.
func duetting(t *testing.T) (*Run, *AtOnce) {
	t.Helper()
	r, a := pair(t, onceSparks)
	r.Update(Input{Up: true}, frame)
	if r.Hero.Duet == nil {
		t.Fatal("the button does not begin it")
	}
	return r, a
}

// goes lets time pass while the foe does nothing.
func goes(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		r.Enemy.Bar.Move = nil
		r.Update(Input{}, frame)
	}
}

// slow is a skill that loads for so long.
func slow(r *Run, i int, d time.Duration, cost int) *Move {
	s := *r.Hero.Chains[i].Skill
	s.Stages = []Move{{Name: "Slow", Time: d, Energy: -cost, Effects: []Effect{{Do: doDamage, Amount: 5}}}}
	s.Lasting, s.Passive, s.Charges = nil, nil, 0
	s.Stages[0].Skill = &s
	r.Hero.Chains[i].Skill = &s
	return &s.Stages[0]
}

func labeled(r *Run, label string) *Button {
	for i := range r.Buttons {
		if r.Buttons[i].Label == label {
			return &r.Buttons[i]
		}
	}
	return nil
}

func TestAtOnceIsSecret(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.graduate()
	g.Profile.Seen = append(g.Profile.Seen, parryKey)
	r := started(g, Areas[0])
	r.Hero.Duo = true
	for range 2 * onceSparks {
		for _, hers := range []bool{true, false} {
			press(r, skillsOf(hers)[0], false)
		}
	}
	r.layout()
	if g.Profile.AtOnce() || r.AtOnce() != nil || g.Profile.Sparks != 0 || labeled(r, TextAtOnce) != nil {
		t.Error("it is there before the scene")
	}
	if b := labeled(r, TextAuto); b.Area != clockArea {
		t.Errorf("the clock is at %v", b.Area)
	}
	if r.Hero.Energy > MaxEnergy || started(g, Areas[0]).Hero.Energy != startEnergy {
		t.Error("a fight begins with more energy")
	}
	r.Update(Input{Up: true}, frame)
	if r.Hero.Duet != nil || r.refusal() != "" {
		t.Error("the d-pad does something")
	}
	hints := func() (found string) {
		for _, c := range g.guide() {
			for _, e := range c.Entries {
				if text := strings.ToLower(e.Name + " " + e.Text); strings.Contains(text, "at once") && strings.Contains(text, "both") || strings.Contains(text, " spark") && strings.Contains(text, "change between") {
					found += e.Name + ". "
				}
			}
		}
		for _, h := range g.Profile.holdings() {
			if strings.Contains(strings.ToLower(fmt.Sprint(h)), "at once") {
				found += fmt.Sprint(h)
			}
		}
		return found
	}
	if found := hints(); found != "" {
		t.Errorf("the guide says %q", found)
	}
	g.Profile.Seen = append(g.Profile.Seen, sparkSeen)
	if hints() == "" {
		t.Error("the guide keeps it secret for ever")
	}
}

func TestEveryFightBeginsWithOneMoreEnergy(t *testing.T) {
	r, _ := pair(t, 0)
	if e := started(r.game, Areas[0]).Hero.Energy; e != startEnergy+onceEnergy {
		t.Errorf("%d energy", e)
	}
	r.Area.Stages, r.Hero.Energy = 2, 3
	r.nextStage()
	if r.Hero.Energy != 3+onceEnergy {
		t.Errorf("%d energy in the second fight", r.Hero.Energy)
	}
}

func TestChangesGiveSparks(t *testing.T) {
	r, a := pair(t, 0)
	his, hers := skillsOf(false)[0], skillsOf(true)[0]
	for i, step := range []struct{ skill, sparks int }{{his, 0}, {0, 0}, {hers, 1}, {hers, 1}, {0, 1}, {his, 2}} {
		press(r, step.skill, step.skill == 0)
		if a.Sparks() != step.sparks {
			t.Errorf("step %d: %d sparks", i, a.Sparks())
		}
	}
	r.game.Profile.Sparks = onceSparks - 1
	press(r, hers, false)
	press(r, his, false)
	if a.Sparks() != onceSparks || !a.Full() {
		t.Errorf("%d sparks", a.Sparks())
	}
	r.leave()
	loaded, _, err := loadProfile(r.game.options.Store)
	if err != nil || loaded.Sparks != onceSparks {
		t.Errorf("%d sparks in the saved game, %v", loaded.Sparks, err)
	}
}

func TestTheButtonSaysWhy(t *testing.T) {
	r, _ := pair(t, 9)
	for _, c := range []struct {
		change func()
		why    string
	}{
		{func() {}, "9 of 12 sparks"},
		{func() { r.game.Profile.Sparks = onceSparks }, ""},
		{func() { r.Hero.Inside = Tau }, textTauAway},
		{func() { r.Hero.Inside = Riva }, textRivaAway},
		{func() { r.Hero.Inside, r.Hero.PartnerSleeps = Nobody, true }, textRivaAsleep},
		{func() { r.Hero.PartnerSleeps, r.Hero.Duo = false, false }, textRivaAway},
	} {
		c.change()
		r.layout()
		b := labeled(r, TextAtOnce)
		if b == nil || b.Why != c.why || b.Disabled != (c.why != "") || b.Area != AtOnceArea || labeled(r, TextAuto).Area != lowerClockArea {
			t.Errorf("%q: %+v", c.why, b)
		}
		if c.why == "" {
			continue
		}
		r.Update(Input{Tap: middle(AtOnceArea)}, frame)
		if got := r.refusal(); got != c.why || r.Hero.Duet != nil {
			t.Errorf("a press says %q in place of %q", got, c.why)
		}
	}
}

func TestBothLoadAtOnce(t *testing.T) {
	r, a := duetting(t)
	f, his, hers := &r.Hero, skillsOf(false)[0], skillsOf(true)[0]
	if a.Sparks() != 0 {
		t.Errorf("%d sparks are left", a.Sparks())
	}
	slow(r, his, 2*time.Second, 2)
	slow(r, hers, 3*time.Second, 2)
	goes(r, 200*time.Millisecond)
	for _, l := range f.Lanes() {
		if !l.Strikes || l.Bar.Charged == 0 {
			t.Errorf("%v has no basic attack", l.Hero)
		}
	}
	foe := &r.Enemy.Fighter
	f.press(his, foe)
	f.press(hers, foe)
	if !f.Charging(his) || !f.Charging(hers) || f.Strikes() {
		t.Fatalf("%+v", f.Lanes())
	}
	if lanes := f.Lanes(); lanes[0].Hero != Tau || lanes[1].Hero != Riva || lanes[0].Bar.Move.Skill != f.Chains[his].Skill || lanes[1].Bar.Move.Skill != f.Chains[hers].Skill {
		t.Errorf("the bars belong to the wrong one: %+v", lanes)
	}
	uses := func(i int) int { return f.Chains[i].uses }
	goes(r, f.takes(2*time.Second)+100*time.Millisecond)
	if uses(his) != 1 || uses(hers) != 0 || !f.Charging(hers) || f.Charging(his) {
		t.Errorf("landed %d and %d", uses(his), uses(hers))
	}
	goes(r, f.takes(time.Second)+100*time.Millisecond)
	if uses(hers) != 1 || a.Sparks() != 0 {
		t.Errorf("landed %d, %d sparks", uses(hers), a.Sparks())
	}
	before := f.Chains[0].uses
	goes(r, 5*time.Second)
	if n := f.Chains[0].uses - before; n < 4 {
		t.Errorf("%d basic hits of both", n)
	}
}

func TestRivasBasicAttackIsHalf(t *testing.T) {
	r, a := duetting(t)
	b, m := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}, Blow{Move: r.Hero.Chains[0].Next(), Damage: 20}
	if n := a.Weigh(b, m); n != 20 {
		t.Errorf("that of Tau does %d", n)
	}
	if m.Hers = true; a.Weigh(b, m) != 10 {
		t.Errorf("that of Riva does %d", a.Weigh(b, m))
	}
	if m.Pressed = true; a.Weigh(b, m) != 20 {
		t.Error("a skill does less")
	}
	if m.Pressed, r.Hero.Duet = false, nil; a.Weigh(b, m) != 20 {
		t.Error("it does less when nobody acts at once")
	}
}

func TestNobodySpendsTheEnergyOfTheOther(t *testing.T) {
	r, _ := duetting(t)
	f, his, hers := &r.Hero, skillsOf(false)[0], skillsOf(true)[0]
	slow(r, his, 9*time.Second, 4)
	slow(r, hers, 9*time.Second, 4)
	f.Energy = 7
	f.press(his, &r.Enemy.Fighter)
	if f.CanPress(hers) || !f.CanPress(his) {
		t.Error("both can spend the same energy")
	}
	if f.Energy = 8; !f.CanPress(hers) {
		t.Error("there is enough for both")
	}
}

func TestAnInterruptionBreaksBoth(t *testing.T) {
	r, _ := duetting(t)
	f, his, hers := &r.Hero, skillsOf(false)[0], skillsOf(true)[0]
	slow(r, his, 9*time.Second, 2)
	slow(r, hers, 9*time.Second, 2)
	f.press(his, &r.Enemy.Fighter)
	f.press(hers, &r.Enemy.Fighter)
	if !f.interrupted() || f.Charging(his) || f.Charging(hers) || f.Duet == nil {
		t.Errorf("%+v", f.Lanes())
	}
}

func TestTheClockBelongsToTheNext(t *testing.T) {
	r, _ := duetting(t)
	f, his, hers := &r.Hero, skillsOf(false)[0], skillsOf(true)[0]
	slow(r, his, 6*time.Second, 2)
	slow(r, hers, 3*time.Second, 2)
	f.press(hers, &r.Enemy.Fighter)
	f.press(his, &r.Enemy.Fighter)
	if f.ClockOf() != Riva {
		t.Fatalf("%v is next", f.ClockOf())
	}
	goes(r, f.takes(3*time.Second)*95/100)
	r.Update(Input{Confirm: true}, frame)
	if f.Chains[hers].uses != 1 || !f.Last.Early || !f.Charging(his) {
		t.Error("the clock does not finish the move of the one who is next")
	}
	r.Update(Input{Confirm: true}, frame) // a double tap
	for _, l := range f.Lanes() {
		if l.Bar.Missed {
			t.Errorf("the second tap has spent the try of %v", l.Hero)
		}
	}
}

func TestTheTimeEndsInTheMiddleOfAMove(t *testing.T) {
	r, _ := duetting(t)
	f, his, hers := &r.Hero, skillsOf(false)[0], skillsOf(true)[0]
	slow(r, his, 4*time.Second, 2)
	slow(r, hers, 6*time.Second, 2)
	goes(r, onceLasts-time.Second)
	if left := f.Duet.Left(); left < 0.02 || left > 0.05 {
		t.Errorf("%.2f of the time is left", left)
	}
	f.press(his, &r.Enemy.Fighter)
	f.press(hers, &r.Enemy.Fighter)
	goes(r, 2*time.Second)
	if f.Duet.Left() != 0 || !f.Charging(his) || !f.Charging(hers) {
		t.Fatal("what loads does not go on")
	}
	goes(r, f.takes(4*time.Second)-1500*time.Millisecond)
	if f.Chains[his].uses != 1 || f.Duet != nil || !f.Charging(hers) || f.Lanes() != nil || f.ClockOf() != Nobody {
		t.Fatalf("landed %d, %+v", f.Chains[his].uses, f.Duet)
	}
	goes(r, f.takes(2*time.Second)+500*time.Millisecond)
	if f.Chains[hers].uses != 1 || !f.Strikes() {
		t.Error("the last move does not land, or nobody goes on")
	}
}

func TestTheButtonSaysHowLongItLasts(t *testing.T) {
	r, a := duetting(t)
	for left, want := range map[time.Duration]string{
		onceLasts: "30 seconds left", time.Second + 1: "2 seconds left", time.Second: "1 second left", frame: "1 second left",
	} {
		if r.Hero.Duet.left = left; r.notAtOnce(a) != want {
			t.Errorf("%v: %q", left, r.notAtOnce(a))
		}
	}
}

func TestPressesCannotMakeItLonger(t *testing.T) {
	r, _ := duetting(t)
	f := &r.Hero
	goes(r, onceLasts-500*time.Millisecond)
	for range 20 * 60 {
		f.Energy = MaxEnergy
		for i := 1; i < len(f.Chains); i++ {
			f.Chains[i].Cooldown = 0
			if bar, _ := f.barOf(i); bar.InZone() || f.Duet == nil {
				f.press(i, &r.Enemy.Fighter)
			}
		}
		goes(r, frame)
	}
	if f.Duet != nil {
		t.Error("it never ends")
	}
}

func TestTheTimeStandsStillBetweenFights(t *testing.T) {
	r, _ := pair(t, onceSparks)
	r.Area.Stages = 2
	goes(r, 2*frame)
	r.Enemy.HP = 1
	r.Hero.Bar.Charged = r.Hero.Bar.Time - 1
	r.Update(Input{Up: true}, frame) // in the last moment of the fight
	if r.Enemy.Alive() || r.Hero.Duet == nil {
		t.Fatal("the foe has not fallen in this frame")
	}
	left := r.Hero.Duet.left
	goes(r, stagePause/2)
	r.Update(Input{Pause: true}, frame)
	goes(r, time.Second)
	if r.Hero.Duet.left != left {
		t.Error("the time goes on without a fight")
	}
	r.Update(Input{Pause: true}, frame)
	goes(r, stagePause)
	if r.Stage != 2 || r.Hero.Duet == nil || r.Hero.Duet.left >= left || len(r.Hero.Lanes()) != 2 {
		t.Error("it does not go on in the next fight")
	}
}

func TestADefeatEndsIt(t *testing.T) {
	r, _ := duetting(t)
	r.Hero.HP = 0
	r.Update(Input{}, frame)
	if r.Outcome != Lost || r.game.Profile.Sparks != 0 {
		t.Fatalf("outcome %v, %d sparks", r.Outcome, r.game.Profile.Sparks)
	}
	if next := started(r.game, Areas[0]); next.Hero.Duet != nil {
		t.Error("the rest is there in the next run")
	}
}

func TestOneOfThemLeavesMeanwhile(t *testing.T) {
	r, _ := duetting(t)
	f, his := &r.Hero, skillsOf(false)[0]
	slow(r, his, time.Second, 2)
	for _, gone := range []Hero{Tau, Riva} {
		f.Inside = gone
		goes(r, frame)
		for _, l := range f.Lanes() {
			if l.Strikes == (l.Hero == gone) {
				t.Errorf("%v is gone, and the basic attack of %v goes on: %t", gone, l.Hero, l.Strikes)
			}
		}
		if f.Bar.Move == nil {
			t.Error("the empty bar is in front")
		}
	}
	f.Inside = Tau
	f.press(his, &r.Enemy.Fighter)
	if !f.Charging(his) {
		t.Error("the skill of the one inside does not load")
	}
	f.Inside = Nobody
	goes(r, 5*time.Second)
	if f.Chains[his].uses != 1 || !f.Lanes()[0].Strikes {
		t.Error("it does not land, or nobody goes on")
	}
}

// The first parry of all is practised, and the clock has to answer then.
func TestTheDrillWhileBothAct(t *testing.T) {
	r, _ := duetting(t)
	f := &r.Hero
	r.game.Profile.Seen = []string{sparkSeen}
	slow(r, skillsOf(false)[0], 2*time.Second, 2)
	f.press(skillsOf(false)[0], &r.Enemy.Fighter)
	r.Enemy.Weight = 50
	for range 60 * 30 {
		if r.Enemy.Bar.Move == nil {
			loading(r, 10)
		}
		if r.Drills() {
			r.Update(Input{Key: KeyA}, frame)
			if !f.Last.Parries {
				t.Error("the press does not parry")
			}
			return
		}
		r.Update(Input{}, frame)
	}
	t.Error("there is no drill")
}

func TestFillingItUp(t *testing.T) {
	r, a := pair(t, 3)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	if b.FillAtOnce(); !a.Full() {
		t.Errorf("%d sparks", a.Sparks())
	}
	r.Update(Input{Up: true}, frame)
	r.Update(Input{Up: true}, frame)
	goes(r, 10*time.Second)
	if b.FillAtOnce(); r.Hero.Duet.Left() != 1 || a.Sparks() != 0 {
		t.Errorf("%.2f of the time, %d sparks", r.Hero.Duet.Left(), a.Sparks())
	}
}

func TestOldGamesHaveNoSparks(t *testing.T) {
	for data, want := range map[string]int{`{"rank":3}`: 0, `{"rank":3,"sparks":99}`: onceSparks, `{"rank":3,"sparks":-1}`: 0} {
		p, _, err := loadProfile(&memStore{data: []byte(data)})
		if err != nil || p.Sparks != want {
			t.Errorf("%s: %d sparks, %v", data, p.Sparks, err)
		}
	}
}

var worthIn = flag.String("places", "fire,earth,cakebridge,goodevening,frontseats", "the areas of TestAtOnceIsWorthIt")

// TestAtOnceIsWorthIt says what the time brings, how often it is ready and how long bosses last:
// go test ./core -run AtOnceIsWorthIt -search -v
func TestAtOnceIsWorthIt(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	was := *atOnce
	defer func() { *atOnce = was }()
	const runs = 30
	for _, a := range Places() {
		if !strings.Contains(","+*worthIn+",", ","+a.ID+",") {
			continue
		}
		kinds := [len(Loadout{})]string{Auto, Heal, Elite, Support, Attack}
		builds := someBuilds(choices(a), kinds, runs)
		for _, mode := range []string{"off", "on", "full"} {
			*atOnce = map[bool]string{true: "off", false: "on"}[mode == "off"]
			for _, b := range []bot{casual, bots[2]} {
				b.level, b.knows = Normal, true
				var both, single, boss, shortest time.Duration
				var hurtBoth, hurtSingle, begun, won, sparks, bosses int
				shortest = time.Hour
				for seed := range uint64(runs) {
					last, foe, was := 0, -1, false
					var one time.Duration
					r := b.run(a, builds[int(seed)%len(builds)], seed, func(r *Run) {
						if mode == "full" && r.Stage == a.Stages && foe != r.Stage && r.game.Profile.AtOnce() {
							r.game.Profile.Sparks = onceSparks // for the boss
						}
						if foe != r.Stage {
							foe, last = r.Stage, r.Enemy.HP
						}
						lost := max(last-r.Enemy.HP, 0)
						last = r.Enemy.HP
						if r.Hero.Duet != nil {
							both += frame
							hurtBoth += lost
						} else {
							single += frame
							hurtSingle += lost
						}
						if now := r.Hero.Duet != nil; now != was {
							was = now
							if now {
								begun++
							}
						}
						if r.Enemy.Boss {
							one += frame
						}
					})
					if sparks += r.game.Profile.Sparks; r.Outcome == Won {
						won++
						bosses++
						boss += one
						shortest = min(shortest, one)
					}
				}
				rate := func(hp int, d time.Duration) float64 { return float64(hp) / max(d.Seconds(), 1) }
				t.Logf("%-12s %-4s %-7s won %2d of %d, %.1f times a run and %.1f sparks left, damage a second %.1f alone and %.1f both, boss %.1f s, shortest %.1f s",
					a.ID, mode, b.name, won, runs, float64(begun)/runs, float64(sparks)/runs, rate(hurtSingle, single), rate(hurtBoth, both), boss.Seconds()/float64(max(bosses, 1)), shortest.Seconds())
			}
		}
	}
}
