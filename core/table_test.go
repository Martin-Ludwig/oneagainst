package core

import (
	"slices"
	"testing"
	"time"
)

// costlyButtons are two buttons of the heroes whose skills cost energy and hit.
func costlyButtons(t *testing.T, r *Run) (int, int) {
	t.Helper()
	var all []int
	for i := 1; i < len(r.Hero.Chains); i++ {
		if r.Hero.Chains[i].Next().Energy < 0 {
			all = append(all, i)
		}
	}
	if len(all) < 2 {
		t.Fatal("not enough skills that cost energy")
	}
	return all[0], all[1]
}

func spend(r *Run, i int) {
	r.Hero.Energy, r.Hero.Chains[i].Cooldown = MaxEnergy, 0
	press(r, i, false)
}

func TestAgreementForgetsWhatIsUsedTooOften(t *testing.T) {
	r, a := ring[*Agreement](t, newAgreement)
	x, y := costlyButtons(t, r)
	press(r, 0, false)
	if press(r, 0, true); a.Lit != 0 || a.Level != 0 {
		t.Fatal("the basic attack counts")
	}
	for range 3 {
		spend(r, x)
	}
	if a.Lit != x || a.Level != 3 || !r.Hero.Chains[x].Sure {
		t.Fatalf("after three: %+v", a)
	}
	if spend(r, y); a.Level != 2 || a.Lit != x {
		t.Fatalf("three of one and one other: %+v", a)
	}
	spend(r, x)
	spend(r, x)
	if a.Forgotten != x || !r.Hero.Chains[x].Rests || r.Hero.Chains[x].Sure || a.Lit != 0 {
		t.Fatalf("it is not forgotten: %+v", a)
	}
	spend(r, y)
	if spend(r, y); a.Forgotten != 0 || r.Hero.Chains[x].Rests || a.Level != 0 {
		t.Errorf("two others do not bring it back: %+v", a)
	}
	if r.Hero.Deeds.Counts[otherKey] != 3 {
		t.Errorf("%d others counted", r.Hero.Deeds.Counts[otherKey])
	}
}

func TestOneForgottenSkillComesBackAlone(t *testing.T) {
	r, a := ring[*Agreement](t, newAgreement)
	x, _ := costlyButtons(t, r)
	for range AgreeFull {
		spend(r, x)
	}
	if letPass(r, AgreeForgets-time.Second); a.Forgotten != x || !r.Hero.Chains[x].Rests {
		t.Fatalf("it is back too early: %+v", a)
	}
	if letPass(r, time.Second+frame); a.Forgotten != 0 || r.Hero.Chains[x].Rests || a.Level != 0 || a.Lit != x {
		t.Errorf("it does not come back: %+v", a)
	}
}

func TestAgreementStaysForTheNextFoe(t *testing.T) {
	r, a := ring[*Agreement](t, newAgreement)
	x, y := costlyButtons(t, r)
	spend(r, x)
	if spend(r, y); a.Lit != y {
		t.Errorf("on a tie %d glows, want the newest", a.Lit)
	}
	level := a.Level
	r.Enemy.HP = 1
	press(r, 0, false)
	r.next()
	letPass(r, frame)
	if a.Level != level || a.Lit != y || !r.Hero.Chains[y].Sure {
		t.Errorf("the next foe changes it: %+v", a)
	}
}

func TestTheMaitreForetells(t *testing.T) {
	r, m := ring[*Maitre](t, newMaitre)
	x, y := costlyButtons(t, r)
	press(r, 0, true)
	if spend(r, x); r.Hero.Last.Missed || m.Edges().Taken != 0 {
		t.Fatal("he dodges or hurts while he writes")
	}
	if letPass(r, maitreWrites+frame); m.Shows == 0 || m.Edges().Taken != maitreWrong {
		t.Fatalf("the sign shows nothing: %+v", m)
	}
	m.Shows = x
	r.Hero.Energy, r.Hero.Chains[x].Cooldown = MaxEnergy, 0
	press(r, x, false)
	if !r.Hero.Last.Missed || r.Hero.Energy != MaxEnergy {
		t.Errorf("the foretold one: %+v leaves %d energy", r.Hero.Last, r.Hero.Energy)
	}
	if spend(r, y); r.Hero.Last.Missed {
		t.Error("another one misses")
	}
	heal := r.Hero.Chains[y]
	r.Hero.Chains[y].Skill = &Skill{ID: "salve", Name: "Salve", Stages: []Move{{Name: "Salve", Effects: []Effect{{Do: doHeal, Amount: 20}}}}}
	r.Hero.Chains[y].Skill.link()
	m.Shows, r.Hero.HP = y, 100
	if spend(r, y); r.Hero.HP <= 100 {
		t.Error("a foretold heal does not work")
	}
	r.Hero.Chains[y] = heal
	if letPass(r, MaitreShows); m.Shows != 0 {
		t.Error("he does not write again")
	}
}

func TestASkillThatLoadsWhenTheSignChangesHits(t *testing.T) {
	r, m := ring[*Maitre](t, newMaitre)
	m.Side.Clock = maitreWrites - frame
	x, _ := costlyButtons(t, r)
	for i := 1; i < len(r.Hero.Chains); i++ {
		r.Hero.Chains[i].Empty = i != x
	}
	move := r.Hero.Chains[x].Next()
	r.Hero.charging = x
	r.Hero.Bar.start(move, time.Hour)
	for r.Intro > 0 || m.Shows == 0 {
		r.Update(Input{}, frame)
	}
	if spend(r, x); r.Hero.Last.Missed {
		t.Error("it misses although it was loading")
	}
	if spend(r, x); !r.Hero.Last.Missed {
		t.Error("the next one hits as well")
	}
}

func toasting(t *testing.T) (*Run, *Toast) {
	r, s := ring[*Toast](t, newToast)
	pace := r.Enemy.Chains[0].pace
	r.Enemy.Chains = nil
	for _, skill := range toastSkills {
		r.Enemy.Chains = append(r.Enemy.Chains, Chain{Skill: skill, pace: pace})
	}
	return r, s
}

func TestTheToastIsCutShort(t *testing.T) {
	r, s := toasting(t)
	r.Enemy.Energy = 3
	for r.Intro > 0 || !s.Speaking {
		r.Hero.Bar.Move = nil
		r.Update(Input{}, frame)
	}
	r.Enemy.Power, r.Enemy.Weight = 800, 50 // large numbers, so that a third can be told
	press(r, 0, true)
	if s.Sheets != 0 {
		t.Fatal("the basic attack takes a third")
	}
	x, y := costlyButtons(t, r)
	spend(r, x)
	if s.Sheets != 1 {
		t.Fatal("a skill takes nothing")
	}
	spend(r, y)
	var full int
	// What the two skills leave behind is taken out by comparing with a whole speech now.
	r.Enemy.Parried = false // the perfect basic attack has parried it
	third := r.Enemy.foresee(&r.Hero)
	s.Sheets = 0
	full = r.Enemy.foresee(&r.Hero)
	s.Sheets = 2
	if full < 30 || third > full/3+1 || third < full/3-1 {
		t.Errorf("%d of %d is coming", third, full)
	}
	r.Enemy.Parried = true
	if parried := r.Enemy.foresee(&r.Hero); parried >= third {
		t.Errorf("a parry does not count on top: %d of %d", parried, third)
	}
	r.Enemy.Parried = false
	if r.Enemy.interrupted() {
		t.Error("he can be knocked over")
	}
	spend(r, x)
	if s.Sheets != 0 || r.Enemy.Bar.Move != nil || r.Hero.Deeds.Counts[speechKey] != 1 {
		t.Errorf("the third one does not end it: %+v", s)
	}
	if letPass(r, frame); !s.Speaking || r.Enemy.Bar.Move == nil {
		t.Error("he does not begin again")
	}
	hp := r.Hero.HP
	if letPass(r, 20*time.Second); r.Hero.HP == hp || !s.Speaking {
		t.Error("one speech does not follow the other")
	}
}

func agreeing(t *testing.T) (*Run, *Agreeable) {
	r, a := ring[*Agreeable](t, newAgreeable)
	r.Enemy.MaxHP, r.Enemy.HP = 390, 390
	a.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	return r, a
}

func TestAgreeableIsHealedAndCalled(t *testing.T) {
	r, a := agreeing(t)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	r.Enemy.HP = 350
	a.Feel(b, Blow{Damage: 40})
	if r.Enemy.HP != 354 {
		t.Errorf("%d HP, want a tenth back", r.Enemy.HP)
	}
	x, _ := costlyButtons(t, r)
	for i, want := range []int{260, 228, 195, 163} {
		b.Harm(9999)
		if r.Enemy.HP != want {
			t.Fatalf("call %d: %d HP, want %d", i+1, r.Enemy.HP, want)
		}
		if letPass(r, frame); a.Calls != i+1 || a.Edges().Taken != callHurts || a.Arguing {
			t.Fatalf("call %d: %+v", i+1, a)
		}
	}
	if w := a.Weigh(b, Blow{Index: x, Pressed: true, Damage: 40}); w != 50 {
		t.Errorf("a skill that does not glow does %d", w)
	}
	if letPass(r, callOpens); a.Edges().Taken != 0 {
		t.Error("she stays open")
	}
	b.Harm(9999)
	if letPass(r, frame); !a.Arguing || r.Enemy.HP != 130 {
		t.Errorf("no end at a third: %d HP", r.Enemy.HP)
	}
}

func TestDisagreeingSkipsNothing(t *testing.T) {
	r, a := agreeing(t)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	for range 5 {
		b.Harm(9999)
		letPass(r, frame)
	}
	hero, foe := r.Hero.HP, r.Enemy.HP
	var said []string
	wait := func(d time.Duration) {
		for ; d > 0 && r.Outcome == Fighting; d -= frame {
			r.Update(Input{}, frame)
			if len(said) == 0 || said[len(said)-1] != r.Twist.Text {
				said = append(said, r.Twist.Text)
			}
		}
	}
	for range 20 {
		if !a.Talking {
			break
		}
		wait(time.Second)
	}
	for range 10 {
		for _, button := range r.Buttons {
			if button.Label == textDisagree {
				button.Do()
			}
		}
		wait(frame)
	}
	if a.Answers != 1 {
		t.Fatalf("%d answers after ten quick presses", a.Answers)
	}
	wait(time.Hour) // the rest comes by itself
	if r.Outcome != Won || a.Answers != 7 || r.Hero.HP < hero || r.Enemy.HP != foe {
		t.Fatalf("%v after %d answers", r.Outcome, a.Answers)
	}
	for _, lines := range disagreements {
		for _, line := range lines {
			if !slices.Contains(said, line) {
				t.Errorf("skipped: %s", line)
			}
		}
	}
}

// A skill that Tired Arms has woken can still be forgotten on board of the white ship.
func TestWhatTiredArmsWakesCanBeForgotten(t *testing.T) {
	r, a := ring[*Agreement](t, newAgreement)
	x, _ := costlyButtons(t, r)
	m := &Rush{Rule: &RushRules[1], rest: x}
	r.Hero.Chains[x].Rests = true
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if m.watch(r); r.Hero.Chains[x].Rests {
		t.Fatal("it does not wake")
	}
	a.Forgotten, a.Left = x, AgreeForgets
	letPass(r, frame)
	if m.watch(r); !r.Hero.Chains[x].Rests {
		t.Error("the boss rush gives back what was forgotten")
	}
}
