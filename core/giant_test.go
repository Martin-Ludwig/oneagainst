package core

import (
	"slices"
	"testing"
	"time"
)

// little is a fight with the giant himself, who does not fall by accident.
func little(t *testing.T) (*Run, *Little) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	i := slices.IndexFunc(Places(), func(a Area) bool { return a.ID == "tallorder" })
	a := Places()[i]
	a.Stages = 1
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy, r.Intro = MaxEnergy, 0
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*Little); ok {
			return r, x
		}
	}
	t.Fatal("the giant does not have his rule")
	return nil, nil
}

// waving lets the fight go on until he waves.
func waving(t *testing.T, r *Run, l *Little) {
	t.Helper()
	for d := time.Duration(0); !l.Waving; d += frame {
		if d > 2*wavesEvery {
			t.Fatal("he never waves")
		}
		letPass(r, frame)
	}
}

// squeeze lands the costly skill of the heroes.
func squeeze(r *Run) {
	i := r.Hero.chain("basic_heavy")
	c := &r.Hero.Chains[i]
	c.Stage, c.left, r.Hero.Energy, r.Hero.Waiting = 0, 0, MaxEnergy, nil
	press(r, i, false)
}

func TestLittleWavesByTheClock(t *testing.T) {
	r, _ := little(t)
	wave := r.Enemy.Chains[waveMove].Next()
	var began []time.Duration
	was := false
	for at := frame; at < 3*wavesEvery+time.Second; at += frame {
		letPass(r, frame)
		if now := r.Enemy.Bar.Move == wave; now != was {
			if now {
				began = append(began, at)
				if r.Enemy.Bar.Time != r.Enemy.takes(wavesFor) {
					t.Errorf("it loads %v", r.Enemy.Bar.Time)
				}
			}
			was = now
		}
	}
	if len(began) != 3 {
		t.Fatalf("waves began at %v", began)
	}
	for i, at := range began {
		if off := at - time.Duration(i+1)*wavesEvery; off.Abs() > 2*frame {
			t.Errorf("wave %d began at %v", i, at)
		}
	}
	if r.Hero.Deeds.Counts[wavesKey] != 0 {
		t.Error("something stopped a wave")
	}
}

func TestACostlySkillStopsTheWave(t *testing.T) {
	r, l := little(t)
	waving(t, r, l)
	squeeze(r)
	if r.Enemy.Bar.Move != nil || l.Waving || r.Hero.Deeds.Counts[wavesKey] != 1 {
		t.Errorf("waving %v, counted %d", l.Waving, r.Hero.Deeds.Counts[wavesKey])
	}
	if letPass(r, wavesFor); l.Fallen {
		t.Error("the church falls all the same")
	}
}

func TestTheBasicAttackStopsNothing(t *testing.T) {
	r, l := little(t)
	waving(t, r, l)
	press(r, 0, false)
	press(r, 0, true)
	if !l.Waving || r.Hero.Deeds.Counts[wavesKey] != 0 || l.Tickles != 0 {
		t.Error("the basic attack counts")
	}
	l.Ticklish = true
	for range TickleHits {
		press(r, 0, true)
	}
	if l.Still != 0 || l.Tickles != 0 {
		t.Error("the basic attack tickles")
	}
}

// Both land in one frame: the heroes act first.
func TestASkillInTheSameFrameStopsTheWave(t *testing.T) {
	r, l := little(t)
	waving(t, r, l)
	i := r.Hero.chain("basic_heavy")
	r.Hero.Bar.Move = nil
	r.Hero.press(i, &r.Enemy.Fighter)
	if r.Hero.Bar.Move == nil {
		t.Fatal("nothing loads")
	}
	r.Hero.Bar.Charged = r.Hero.Bar.Time - 1
	r.Enemy.Bar.Charged = r.Enemy.Bar.Time - 1
	r.Update(Input{}, frame)
	r.Update(Input{}, frame)
	if l.Fallen || r.Hero.Deeds.Counts[wavesKey] != 1 {
		t.Errorf("fallen %v, counted %d", l.Fallen, r.Hero.Deeds.Counts[wavesKey])
	}
}

func TestTheChurchFallsAndStandsAgain(t *testing.T) {
	for _, parried := range []bool{false, true} {
		r, l := little(t)
		waving(t, r, l)
		if parried {
			r.Enemy.Parried = true
		}
		for l.Waving {
			letPass(r, frame)
		}
		letPass(r, frame)
		if !l.Fallen || l.Since > 2*frame || slices.Contains(r.Enemy.said, textChurch) {
			t.Errorf("parried %v: fallen %v since %v", parried, l.Fallen, l.Since)
		}
		if letPass(r, ChurchDown-500*time.Millisecond); !l.Fallen {
			t.Error("it stands too early")
		}
		if letPass(r, time.Second); l.Fallen || l.Since != 0 {
			t.Error("it stays down")
		}
	}
}

func TestBelowHalfHeIsTicklish(t *testing.T) {
	r, l := little(t)
	for range TickleHits {
		squeeze(r)
	}
	if l.Still != 0 || l.Tickles != 0 {
		t.Fatal("he is ticklish too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, 2*frame)
	if !l.Ticklish || !slices.Contains(r.Enemy.said, textThumb) {
		t.Fatal("he does not say so")
	}
	squeeze(r)
	squeeze(r)
	if l.Still != 0 {
		t.Fatal("two tickle already")
	}
	squeeze(r)
	letPass(r, 2*frame)
	at := r.Enemy.Bar.Charged
	if letPass(r, TickleHolds-200*time.Millisecond); l.Still == 0 || r.Enemy.Bar.Charged != at {
		t.Errorf("his bar goes from %v to %v", at, r.Enemy.Bar.Charged)
	}
	if letPass(r, time.Second); l.Still != 0 || r.Enemy.Bar.Charged == at && r.Enemy.Bar.Move != nil {
		t.Error("he stays still")
	}
}

func TestTheThirdSkillStopsAndTickles(t *testing.T) {
	r, l := little(t)
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, 2*frame)
	squeeze(r)
	squeeze(r)
	waving(t, r, l)
	squeeze(r)
	if l.Waving || r.Enemy.Bar.Move != nil || r.Hero.Deeds.Counts[wavesKey] != 1 || l.Still != Pause(TickleHolds) {
		t.Errorf("waving %v, counted %d, still %v", l.Waving, r.Hero.Deeds.Counts[wavesKey], time.Duration(l.Still))
	}
}

func TestAnInterruptionStopsTheWave(t *testing.T) {
	for _, energy := range []int{0, -2} {
		r, l := little(t)
		r.Hero.Chains[1].Skill = &Skill{ID: "stop", Name: "Stop", Stages: []Move{
			{Name: "Stop", Time: time.Second, Energy: energy, Effects: []Effect{{Do: doInterrupt}}},
		}}
		r.Hero.Chains[1].Skill.link()
		waving(t, r, l)
		press(r, 1, false)
		if r.Enemy.Bar.Move != nil || l.Waving || r.Hero.Deeds.Counts[wavesKey] != 1 {
			t.Errorf("energy %d: waving %v, counted %d", energy, l.Waving, r.Hero.Deeds.Counts[wavesKey])
		}
		if letPass(r, wavesFor); l.Fallen {
			t.Error("the church falls all the same")
		}
	}
}

func TestLittleFallsCleanly(t *testing.T) {
	r, l := little(t)
	waving(t, r, l)
	r.Enemy.HP = 1
	squeeze(r)
	letPass(r, frame)
	if r.Outcome != Won || l.Waving || l.Fallen {
		t.Errorf("outcome %v, waving %v, fallen %v", r.Outcome, l.Waving, l.Fallen)
	}
}
