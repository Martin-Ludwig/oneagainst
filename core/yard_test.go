package core

import (
	"fmt"
	"slices"
	"testing"
	"time"
)

// yarded is a fight against one of them, with the foe's own moves.
func yarded[T Trick](t *testing.T, make func() Trick, moves []*Skill) (*Run, T) {
	t.Helper()
	r, x := ring[T](t, make)
	r.Enemy.Chains = []Chain{{Skill: moves[0]}, {Skill: moves[1]}}
	for r.Intro > 0 {
		r.Update(Input{}, frame)
	}
	return r, x
}

// give puts a move of the test on a button of the heroes.
func button(r *Run, m Move) int {
	striker(r, m)
	return shoes
}

var (
	yardHit  = Move{Time: time.Second, Energy: -2, Effects: []Effect{{Do: doDamage, Amount: 30}}}
	yardMend = Move{Time: time.Second, Energy: -2, Effects: []Effect{{Do: doHeal, Amount: 3}}}
)

// basics lands the basic attack, perfect every other time.
func basics(r *Run) {
	for i := range 12 {
		press(r, 0, i%2 == 0)
	}
}

// foeMoves lands a move of the foe and lets the trick see it.
func foeMoves(r *Run, i int) {
	r.Enemy.land(i, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
	letPass(r, frame)
}

func TestYardHasItsRules(t *testing.T) {
	want := map[string]Trick{"slag": &Patch{}, "pattern": &Plan{}, "cooling": &Lamp{}, "furnace": &Ladle{}}
	for _, a := range Places() {
		w, ok := want[a.Set.ID]
		if !ok {
			continue
		}
		delete(want, a.Set.ID)
		if a.Boss.trick == nil || typeName(a.Boss.trick()) != typeName(w) {
			t.Errorf("%s has the wrong rule", a.Set.ID)
		}
		if a.Set.ID == "pattern" && (a.Trick == nil || typeName(a.Trick()) != typeName(&Tracing{})) {
			t.Error("nothing counts follow-ups in the loft")
		}
	}
	if len(want) > 0 {
		t.Errorf("missing %v", want)
	}
}

func typeName(x Trick) string { return fmt.Sprintf("%T", x) }

func TestPatchTheBasicAttackNeverRings(t *testing.T) {
	r, p := yarded[*Patch](t, newPatch, clinkerSkills)
	if basics(r); p.Rang || p.Ringing != 0 || r.Hero.Deeds.Counts[ringKey] != 0 {
		t.Errorf("%+v", p)
	}
}

func TestPatchRingsOncePerTurn(t *testing.T) {
	r, p := yarded[*Patch](t, newPatch, clinkerSkills)
	hit := button(r, yardHit)
	press(r, hit, false)
	if p.Ringing != Pause(patchRings) || r.Hero.Deeds.Counts[ringKey] != 1 {
		t.Fatalf("%+v", p)
	}
	at := r.Enemy.Bar.Charged
	if letPass(r, patchRings/2); r.Enemy.Bar.Charged > at {
		t.Error("his bar goes on")
	}
	r.Enemy.Halt = time.Hour // he does not move, the patch stays
	letPass(r, patchRings)
	if press(r, hit, false); p.Ringing != 0 || r.Hero.Deeds.Counts[ringKey] != 1 {
		t.Error("he rings twice on the same patch")
	}
	foeMoves(r, 0)
	hp := r.Enemy.HP
	if press(r, hit, false); p.Front || p.Ringing != 0 {
		t.Errorf("%+v", p)
	}
	weak := hp - r.Enemy.HP
	foeMoves(r, 0)
	hp = r.Enemy.HP
	press(r, hit, false)
	if full := hp - r.Enemy.HP; weak != full*(100-patchWeak)/100 || r.Hero.Deeds.Counts[ringKey] != 2 {
		t.Errorf("%d weak and %d full, %d rings", weak, full, r.Hero.Deeds.Counts[ringKey])
	}
}

func TestPatchAHealDoesNotRing(t *testing.T) {
	r, p := yarded[*Patch](t, newPatch, clinkerSkills)
	if press(r, button(r, yardMend), false); p.Ringing != 0 || p.Rang {
		t.Errorf("%+v", p)
	}
}

// drawn starts a move of the Blueprint and lets one frame pass.
func drawn(r *Run, i int) {
	r.Enemy.charging = i
	r.Enemy.Bar.start(r.Enemy.Chains[i].Next(), 2*time.Second)
	letPass(r, frame)
}

func TestPlanShowsWhatHits(t *testing.T) {
	for _, shield := range []int{0, 5} {
		r, p := yarded[*Plan](t, newPlan, blueprintSkills)
		r.Enemy.Weight = 40 // Normal
		r.Hero.give(Shield, shield, &r.Hero)
		drawn(r, 1)
		if !p.Drawn || p.Hidden || p.Damage == 0 || p.Left <= 0 || p.Left > 2*time.Second {
			t.Fatalf("%+v", p)
		}
		hp, held := r.Hero.HP, r.Hero.Has(Shield)
		r.Enemy.land(1, &r.Hero, false)
		if lost := hp - r.Hero.HP + held - r.Hero.Has(Shield); lost != p.Damage {
			t.Errorf("shield %d: %d drawn, %d done", shield, p.Damage, lost)
		}
	}
}

func TestPlanForgetsAfterAnInterruption(t *testing.T) {
	r, p := yarded[*Plan](t, newPlan, blueprintSkills)
	drawn(r, 1)
	press(r, button(r, Move{Energy: -2, Effects: []Effect{{Do: doInterrupt}}}), false)
	if p.Drawn || p.Damage != 0 {
		t.Errorf("%+v", p)
	}
}

func TestPlanShowsOnlyTheTimeBelowHalf(t *testing.T) {
	r, p := yarded[*Plan](t, newPlan, blueprintSkills)
	basics(r)
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	if drawn(r, 0); !p.Hidden || !p.Drawn || p.Left <= 0 {
		t.Errorf("%+v", p)
	}
}

func TestLampLightsOnlyOne(t *testing.T) {
	r, l := yarded[*Lamp](t, newLamp, watchSkills)
	light := func() (ours, theirs int) {
		return r.Hero.edge(foeSpeed, heroSpeed), r.Enemy.edge(foeSpeed, heroSpeed)
	}
	if a, b := light(); l.Side.Other || a != lampHaste || b != 0 {
		t.Errorf("%d and %d at first", a, b)
	}
	if letPass(r, l.Side.Left()-lampWarns+frame); !l.Swings || l.Side.Other {
		t.Errorf("no warning: %+v", l)
	}
	letPass(r, lampWarns)
	if a, b := light(); !l.Side.Other || l.Swings || a != 0 || b != lampHaste {
		t.Errorf("%d and %d after %v: %+v", a, b, lampStays, l)
	}
}

func TestLampCountsCostlyHitsInOurLight(t *testing.T) {
	r, l := yarded[*Lamp](t, newLamp, watchSkills)
	basics(r)
	press(r, button(r, yardMend), false)
	if n := r.Hero.Deeds.Counts[inLightKey]; n != 0 {
		t.Fatalf("%d counted", n)
	}
	hit := button(r, yardHit)
	press(r, hit, false)
	l.Side.Other = true
	press(r, hit, false)
	if n := r.Hero.Deeds.Counts[inLightKey]; n != 1 {
		t.Errorf("%d counted, want 1", n)
	}
}

// singing is the last part of the fight against her.
func singing(t *testing.T) (*Run, *Ladle) {
	t.Helper()
	r, l := yarded[*Ladle](t, newLadle, motherSkills)
	r.Enemy.HP, r.Enemy.MaxHP = 330, 330
	r.Enemy.floor = 330 * ladleKeeps / 100
	press(r, button(r, Move{Time: time.Second, Energy: -2, Effects: []Effect{{Do: doDamage, Amount: 9999}}}), false)
	if letPass(r, frame); !l.Singing || !l.Channels || r.Enemy.HP != 108 || r.Outcome != Fighting || l.Lines != 0 {
		t.Fatalf("%d HP, %+v", r.Enemy.HP, l)
	}
	return r, l
}

func TestLadleThreeLinesWin(t *testing.T) {
	for _, m := range []Move{yardHit, yardMend} {
		r, l := singing(t)
		i := button(r, m)
		press(r, i, false)
		press(r, i, false)
		if r.Enemy.HP != 108 || r.Enemy.yields {
			t.Fatalf("%d HP after two lines", r.Enemy.HP)
		}
		press(r, i, false)
		letPass(r, 2*frame)
		if l.Lines != SongLines || r.Outcome != Won || r.Hero.Deeds.Counts[inTimeKey] != 1 {
			t.Errorf("%+v, outcome %v", l, r.Outcome)
		}
	}
}

func TestLadleIgnoresTheBasicAttack(t *testing.T) {
	r, l := singing(t)
	if basics(r); l.Lines != 0 || r.Enemy.HP != 108 {
		t.Errorf("%+v, %d HP", l, r.Enemy.HP)
	}
}

// spill lets the ladle get full and returns what it has cost.
func spill(t *testing.T, r *Run, l *Ladle, parry bool) (lost int) {
	t.Helper()
	n, hp := l.Spills, r.Hero.HP
	start := l.Fill
	var passed time.Duration
	for ; l.Spills == n && passed < 2*ladleFills; passed += frame {
		if parry && !r.Enemy.Parried && r.Hero.MayParry(&r.Enemy.Fighter) {
			press(r, 0, true)
		}
		letPass(r, frame)
	}
	if off := passed + start - ladleFills; off < -3*frame || off > 3*frame {
		t.Errorf("full after %v", passed+start)
	}
	return hp - r.Hero.HP
}

func TestLadleSpillsAndKeepsTheLines(t *testing.T) {
	r, l := singing(t)
	press(r, button(r, yardMend), false)
	r.Enemy.easy = false
	if lost := spill(t, r, l, false); lost != ladleSpills || l.Lines != 1 || l.Fill > 2*frame {
		t.Errorf("cost %d, %+v", lost, l)
	}
	r.Enemy.easy = true
	if lost := spill(t, r, l, false); lost != ladleEasy || l.Lines != 1 {
		t.Errorf("cost %d on Easy", lost)
	}
	i := button(r, yardMend)
	press(r, i, false)
	press(r, i, false)
	if letPass(r, 2*frame); r.Outcome != Won || r.Hero.Deeds.Counts[inTimeKey] != 0 {
		t.Error("a song after a spill counts as in time")
	}
}

func TestLadleParriedIsHalfAsBad(t *testing.T) {
	r, l := singing(t)
	r.Enemy.easy, r.Enemy.Weight = false, 40
	if lost := spill(t, r, l, true); lost != ladleSpills/2 {
		t.Errorf("cost %d, want %d", lost, ladleSpills/2)
	}
	if lost := spill(t, r, l, false); lost != ladleSpills {
		t.Errorf("the next one costs %d", lost)
	}
}

func TestLadleNothingChangesHerHPAtTheEnd(t *testing.T) {
	r, _ := singing(t)
	(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}).Harm(9999)
	r.Enemy.lose(50, Poison)
	press(r, button(r, yardHit), false)
	if r.Enemy.HP != 108 || r.Enemy.interrupted() {
		t.Errorf("%d HP, or something interrupts her", r.Enemy.HP)
	}
}

func TestLadleChannelsMakeFollowUpsStronger(t *testing.T) {
	r, l := yarded[*Ladle](t, newLadle, motherSkills)
	follow := func() int { return r.Hero.edge(noEdge, func(e Edges) int { return e.Follow }) }
	if r.Enemy.HP = r.Enemy.MaxHP*2/3 + 1; follow() != 0 || l.Channels {
		t.Error("they glow too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP*2/3 - 1
	if letPass(r, frame); follow() != channelFollow || l.Singing {
		t.Errorf("%d percent, %+v", follow(), l)
	}
}

func TestTracingCountsFollowUps(t *testing.T) {
	r, _ := ring[*Tracing](t, newTracing)
	if basics(r); r.Hero.Deeds.Counts[followedKey] != 0 {
		t.Fatal("the basic attack counts")
	}
	leaves := yardHit
	leaves.Follow = &Follow{Effects: []Effect{{Do: doDamage, Amount: 8}}}
	striker(r, leaves)
	press(r, shoes, false)
	other := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool { return c.Skill.Slot != Auto && c.Skill.ID != "test" })
	r.Hero.Chains[other].Skill = &Skill{ID: "after", Slot: Free, Stages: []Move{yardHit}}
	r.Hero.Chains[other].Skill.link()
	press(r, other, false)
	if n := r.Hero.Deeds.Counts[followedKey]; n != 1 {
		t.Errorf("%d follow-ups, want 1", n)
	}
}
