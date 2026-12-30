package core

import (
	"slices"
	"testing"
	"time"
)

func TestTheOtherOneOpensTheLid(t *testing.T) {
	r, j := ring[*FullestJar](t, newFullestJar)
	his, hers := 0, 0
	for i, c := range r.Hero.Chains {
		switch heroOf(c.Skill) {
		case Tau:
			his = i
		case Riva:
			hers = i
		}
	}
	press(r, 0, false)
	press(r, 0, true)
	press(r, his, false)
	if press(r, his, false); j.Open != 0 || j.Edges().Taken != -jarLess {
		t.Error("it opens for the same one")
	}
	if press(r, hers, false); j.Open == 0 || j.Edges().Taken != jarMore {
		t.Error("it stays shut for the other one")
	}
	if letPass(r, JarOpens-2*frame); j.Open == 0 {
		t.Error("it shuts too early")
	}
	if letPass(r, 4*frame); j.Open != 0 {
		t.Error("it stays open")
	}
}

func said(r *Run, line string) bool { return slices.Contains(r.Enemy.said, line) }

func TestTheLittleDoorShuts(t *testing.T) {
	r, n := ring[*Nearly](t, newNearly)
	i := costlySkill(r, 1)
	basic := func() int {
		hp := r.Enemy.HP
		r.Hero.Chains[0].Stage = 0
		press(r, 0, false)
		return hp - r.Enemy.HP
	}
	usual := basic()
	if press(r, 0, true); n.Shut != 0 {
		t.Fatal("the basic attack shuts it")
	}
	if press(r, i, false); n.Shut != Pause(DoorShuts) {
		t.Fatal("a costly hit does not")
	}
	if d := basic(); d > usual/2+1 || d < usual/2-1 {
		t.Errorf("the basic attack does %d instead of half of %d", d, usual)
	}
	if n.Shut == 0 {
		t.Error("the basic attack knocks")
	}
	onceMore(r, i)
	if r.Update(Input{}, frame); n.Shut != 0 || !said(r, textOneMoment) {
		t.Error("a pressed skill does not fetch him")
	}
	press(r, i, false)
	if letPass(r, DoorShuts+frame); n.Shut != 0 {
		t.Error("it stays shut")
	}
}

func TestHeThrowsJars(t *testing.T) {
	r, n := ring[*Nearly](t, newNearly)
	i := costlySkill(r, 1)
	if letPass(r, JarsEvery+frame); n.Flying != 0 {
		t.Fatal("he throws too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if letPass(r, JarsEvery-3*frame); n.Flying != 0 {
		t.Error("the first one comes too soon")
	}
	if letPass(r, 5*frame); n.Flying == 0 || !said(r, textThrowThemOver) {
		t.Fatal("no jar after its time")
	}
	r.Hero.Energy = 3
	if press(r, 0, true); n.Caught != 0 {
		t.Error("the basic attack catches it")
	}
	energy := r.Hero.Energy
	if press(r, i, false); n.Caught != 1 || n.Flying != 0 || r.Hero.Energy != energy {
		t.Errorf("%d caught, energy %d, want %d", n.Caught, r.Hero.Energy, energy)
	}
	hp := r.Hero.HP
	if n.Flying = Pause(2 * frame); r.Hero.HP != hp {
		t.Error("it hurts")
	}
	if letPass(r, 4*frame); n.Flying != 0 || n.Caught != 1 {
		t.Error("a jar that falls does something")
	}
}

func TestHeTakesADeepBreath(t *testing.T) {
	r, n := ring[*Nearly](t, newNearly)
	i := costlySkill(r, 1)
	r.Enemy.change(Hit{HP: -9999})
	if !r.Enemy.Alive() {
		t.Fatal("one hit is enough")
	}
	n.Next = 3 * time.Second // a jar comes meanwhile
	if letPass(r, 2*frame); n.Breath == 0 || !said(r, textListenEverybody) {
		t.Fatal("he does not breathe in")
	}
	r.Enemy.change(Hit{HP: -9999})
	press(r, i, false)
	if press(r, i, false); n.Cough != 0 || n.Breath == 0 || !r.Enemy.Alive() {
		t.Fatal("the first breath can be stopped")
	}
	if letPass(r, 3*time.Second); n.Flying == 0 || n.Breath == 0 {
		t.Error("no jar while he breathes in")
	}
	if letPass(r, 3*time.Second); n.Open == 0 || n.Edges().Taken != breathMore || !said(r, textTipOfMyTongue) {
		t.Fatal("he does not come through")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 4
	if letPass(r, BreathOpen+2*frame); n.Open != 0 || n.Breath == 0 {
		t.Fatal("it does not begin again")
	}
	press(r, 0, true)
	if press(r, i, false); n.Cough != 0 {
		t.Error("one hit is enough")
	}
	if press(r, i, false); n.Cough == 0 || n.Breath != 0 {
		t.Fatal("two hits do not make him cough")
	}
	r.Enemy.Bar.Move = nil
	if letPass(r, CoughStops-2*frame); r.Enemy.Bar.Move != nil || n.Cough == 0 {
		t.Error("he does something")
	}
	if letPass(r, 4*frame); n.Cough != 0 || n.Breath == 0 {
		t.Error("he does not breathe in again")
	}
	r.Enemy.change(Hit{HP: -9999})
	if r.Enemy.Alive() {
		t.Error("nothing beats him")
	}
}
