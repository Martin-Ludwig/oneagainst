package core

import (
	"testing"
	"time"
)

// cold is a fight with the calm spot against a foe that does not move by itself.
func cold(t *testing.T) (*Run, *CalmSpot) {
	t.Helper()
	r, c := ring[*CalmSpot](t, newCalmSpot)
	r.Enemy.Peaceful = true
	letPass(r, r.Intro+frame)
	return r, c
}

// freeze is a fight with Brain Freeze.
func freeze(t *testing.T) (*Run, *BrainFreeze) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, areaByID("icebox"))
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy, r.Intro = MaxEnergy, 0
	for _, x := range r.Enemy.Tricks {
		if z, ok := x.(*BrainFreeze); ok {
			return r, z
		}
	}
	t.Fatal("the boss does not have the trick")
	return nil, nil
}

// tryClock puts a skill into the bar and tries the clock at so many percent of it.
func tryClock(r *Run, i int, percent int) {
	r.Hero.Bar.start(r.Hero.Chains[i].Next(), 10*time.Second)
	r.Hero.charging = i
	r.Hero.Bar.Charged = time.Duration(percent) * 100 * time.Millisecond
	r.Update(Input{}, 0)
	r.Hero.strike(&r.Enemy.Fighter)
	r.Update(Input{}, frame)
}

func TestTheGoldenPartIsWider(t *testing.T) {
	r, _ := cold(t)
	if got := r.Hero.Bar.Threshold(); got != 78 { // half as wide again as the 15 percent with the old dagger
		t.Errorf("the golden part begins at %d, want 78", got)
	}
	r.Hero.Gate = 80
	letPass(r, 3*frame)
	if got := r.Hero.Bar.Threshold(); got != 50 {
		t.Errorf("it begins at %d, never below half", got)
	}
}

func TestACalmHitDoesThreeMore(t *testing.T) {
	r, c := cold(t)
	i := r.Hero.chain("basic_heavy")
	m := Blow{Move: r.Hero.Chains[i].Next(), Pressed: true, Early: true, Damage: 10}
	if got := c.Weigh(nil, m); got != 10+calmMore {
		t.Errorf("%d, want 13", got)
	}
	press(r, 0, false)
	if press(r, 0, true); len(r.Enemy.said) != 0 || c.Cold {
		t.Error("the basic attack triggers something")
	}
	press(r, i, true)
	press(r, i, true)
	if len(r.Enemy.said) != 1 || r.Enemy.said[0] != textTookMyTime {
		t.Errorf("said %q", r.Enemy.said)
	}
}

func TestHasteChillsTheNextSkillOnce(t *testing.T) {
	r, c := cold(t)
	i := r.Hero.chain("basic_heavy")
	move := r.Hero.Chains[i].Next()
	usual := r.Hero.speed(move)
	hp, energy := r.Enemy.HP, r.Hero.Energy
	tryClock(r, 0, 60)
	if c.Cold {
		t.Fatal("the second half is not far too early")
	}
	tryClock(r, 0, 20)
	if !c.Cold || r.Enemy.HP != hp || r.Hero.Energy < energy || !r.Hero.Bar.Missed {
		t.Fatalf("cold %v, it costs only the try", c.Cold)
	}
	r.Hero.Bar.start(move, 10*time.Second)
	r.Hero.charging = i
	if got := r.Hero.speed(move); got != usual*(100-hastySlows)/100 {
		t.Errorf("the next skill loads at %d of %d", got, usual)
	}
	r.Update(Input{}, frame)
	if r.Hero.speed(move) >= usual {
		t.Error("it is not slower while it loads")
	}
	press(r, i, false)
	r.Hero.Bar.Move = nil
	r.Update(Input{}, frame)
	if c.Cold || r.Hero.speed(move) != usual {
		t.Error("the cold lasts for more than one skill")
	}
}

func TestPatienceIsCounted(t *testing.T) {
	for _, hasty := range []bool{false, true} {
		r, c := cold(t)
		press(r, 0, true)
		if hasty {
			tryClock(r, 0, 20)
		}
		c.Won(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
		if got := r.Hero.Deeds.Counts[patienceKey]; got != map[bool]int{false: 1}[hasty] {
			t.Errorf("hasty %v: %d", hasty, got)
		}
	}
}

func TestBrainFreezeHitsEverySevenSeconds(t *testing.T) {
	r, _ := freeze(t)
	var starts, hits []time.Duration
	loading := false
	for at := time.Duration(0); at < 16*time.Second; at += frame {
		hp := r.Hero.HP
		r.Hero.Bar.Move = nil
		r.Update(Input{}, frame)
		if now := r.Enemy.Bar.Move != nil; now != loading {
			if loading = now; now {
				starts = append(starts, at)
			}
		}
		if r.Hero.HP < hp {
			hits = append(hits, at)
		}
	}
	near := func(a, b time.Duration) bool { return (a - b).Abs() < 200*time.Millisecond }
	if len(starts) != 2 || len(hits) != 2 {
		t.Fatalf("shown at %v, hits at %v", starts, hits)
	}
	if !near(hits[0], freezeEvery) || !near(hits[1], 2*freezeEvery) || !near(hits[0]-starts[0], freezeShows) {
		t.Errorf("shown at %v, hits at %v", starts, hits)
	}
}

func TestFourDropsOpenHim(t *testing.T) {
	r, z := freeze(t)
	i := r.Hero.chain("basic_heavy")
	press(r, 0, false)
	if press(r, 0, true); z.Drops != 0 {
		t.Error("the basic attack thaws him")
	}
	press(r, i, false)
	if press(r, i, true); z.Drops != 3 || z.Open != 0 {
		t.Fatalf("%d drops", z.Drops)
	}
	if press(r, i, false); z.Open == 0 || z.Drops != 0 {
		t.Fatalf("not open after four: %d", z.Drops)
	}
	if letPass(r, ThawsOpen-200*time.Millisecond); r.Enemy.Bar.Move != nil || z.Open == 0 {
		t.Error("he does not stand")
	}
	if letPass(r, 400*time.Millisecond); z.Open != 0 {
		t.Error("he stays open")
	}
}

func TestBrainFreezePraisesAtHalf(t *testing.T) {
	r, z := freeze(t)
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, 3*frame)
	if len(r.Enemy.said) != 2 || r.Enemy.said[0] != textDoingSoWell || r.Enemy.said[1] != textCouldNotPutItBetter {
		t.Errorf("said %q", r.Enemy.said)
	}
	z.Won(nil)
}
