package core

import (
	"testing"
)

func TestOldSaveGetsTheSkillsItKnows(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":3,"xp":20,"gold":45,"supplies":2,"points":4,"autoAttack":true,"sound":false}`)}
	p := NewGame(Options{Store: store}).Profile
	if p.Rank != 3 || p.Gold != 45 || !p.AutoAttack {
		t.Errorf("profile = %+v, the old values are gone", p)
	}
	if p.Loadout != defaultLoadout || p.Practice != defaultLoadout || len(p.Skills) != 7 {
		t.Errorf("loadout %v, %d skills; want the default and 7", p.Loadout, len(p.Skills))
	}
}

func TestBrokenLoadoutIsReplaced(t *testing.T) {
	for _, tt := range []struct{ name, loadout string }{
		{"not owned", `["fire_gloves","basic_blood","basic_poison","basic_kick"]`},
		{"wrong slot", `["basic_blood","basic_blade","basic_poison","basic_kick"]`},
		{"twice", `["basic_blade","basic_blood","basic_kick","basic_kick"]`},
		{"unknown", `["basic_blade","basic_blood","basic_spoon","basic_kick"]`},
	} {
		store := &memStore{data: []byte(`{"rank":1,"loadout":` + tt.loadout + `}`)}
		if p := NewGame(Options{Store: store}).Profile; p.Loadout != defaultLoadout {
			t.Errorf("%s: loadout = %v", tt.name, p.Loadout)
		}
	}
}

func TestPickingSkills(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	tap(t, g, textSkills)
	tap(t, g, textChange)
	p := g.Screen.(*Picker)
	tap(t, g, "Quick Jab")
	if g.Profile.Loadout[0] != "basic_jab" {
		t.Errorf("loadout = %v, want the jab in the first slot", g.Profile.Loadout)
	}
	g.Update(Input{Skill: 4}, 0)
	tap(t, g, "Guard") // not found yet
	if g.Profile.Loadout[3] != "basic_kick" || p.Focus.ID != "basic_guard" {
		t.Errorf("loadout %v, focus %s; a locked skill is only described", g.Profile.Loadout, p.Focus.ID)
	}
	tap(t, g, "Poison") // is in the third slot
	want := Loadout{"basic_jab", "basic_blood", "basic_kick", "basic_poison"}
	if g.Profile.Loadout != want {
		t.Errorf("loadout = %v, want %v", g.Profile.Loadout, want)
	}
	if NewGame(Options{Store: store}).Profile.Loadout != want {
		t.Error("the loadout was not saved")
	}
	tap(t, g, textBack) // to the rings
	tap(t, g, textBack)
	if r := startMeadow(t, g); r.Hero.Chains[0].Skill.ID != "basic_jab" {
		t.Error("the hero does not fight with the loadout")
	}
}

func TestPickerShowsOnlyWhatFits(t *testing.T) {
	g := NewGame(Options{})
	for _, practice := range []bool{false, true} {
		p := g.showPicker(practice, g.showTown)
		sets := len(Areas)
		if practice {
			sets = len(Sets)
		}
		if p.Pages() != sets {
			t.Errorf("%d pages of attacks, want one for each of %d sets", p.Pages(), sets)
		}
		seen := map[string]bool{}
		for slot := range slotKinds {
			p.choose(slot)
			for range p.Pages() {
				tap(t, g, textNext)
				if len(p.Cells) == 0 || len(p.Cells) > perPage {
					t.Errorf("%s: %d skills on the page", p.Set().ID, len(p.Cells))
				}
				for _, s := range p.Cells {
					seen[s.ID] = true
					if !fits(s, slot) {
						t.Errorf("%s does not fit slot %d", s.ID, slot)
					}
				}
			}
		}
		if practice && len(seen) != len(Skills) {
			t.Errorf("only %d of %d skills can be tried", len(seen), len(Skills))
		}
	}
}

func TestTrainingHasALoadoutOfItsOwn(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textTraining)
	tap(t, g, textSkills)
	tap(t, g, textChange)
	for g.Screen.(*Picker).Set().ID != "neon" {
		tap(t, g, textNext)
	}
	tap(t, g, "Neon Pistol")
	tap(t, g, textBack) // to the rings
	tap(t, g, textBack)
	tr, ok := g.Screen.(*Training)
	if !ok || tr.Hero.Chains[0].Skill.ID != "neon_pistol" {
		t.Fatal("the training does not use its loadout")
	}
	if g.Profile.Loadout != defaultLoadout || g.Profile.Owns("neon_pistol") {
		t.Error("trying a skill must not change what the player has")
	}
}

func TestDummyLoadsABigMove(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textTraining)
	tr := g.Screen.(*Training)
	for range 2 {
		wait(g, dummyPause)
		if !tr.Dummy.LoadsBig() {
			wait(g, dummySwing.Stages[0].Time)
		}
		if !tr.Dummy.LoadsBig() {
			t.Fatal("the dummy does not strike")
		}
		tap(t, g, "Kick")
		if tr.Dummy.Bar.Move != nil {
			t.Error("the swing cannot be interrupted")
		}
		wait(g, tr.Hero.Chains[kick].Cooldown)
	}
	tr.Hero.HP = 1
	wait(g, 2*dummyPause)
	if !tr.Hero.Alive() {
		t.Error("nobody should fall in the training")
	}
}

// beat wins the run at once.
func beat(t *testing.T, g *Game, area int) *Run {
	t.Helper()
	g.startRun(Areas[area])
	r := g.Screen.(*Run)
	r.Stage = r.Area.Stages - 1
	r.nextStage()
	r.Enemy.HP = 0
	wait(g, continueAfter+2*frame)
	if r.Outcome != Won {
		t.Fatal("the run is not won")
	}
	return r
}

func TestAreaListHasPages(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textExplore)
	m := g.Screen.(*Menu)
	if len(m.Areas()) != 3 {
		t.Errorf("%d areas on the first page, want 3", len(m.Areas()))
	}
	tap(t, g, textPrevious) // there is none
	if g.Screen != Screen(m) {
		t.Error("turned before the first page")
	}
	tap(t, g, textNext)
	if a := g.Screen.(*Menu).Areas(); len(a) != 2 || a[1].Place != "Midnight Tower" {
		t.Errorf("second page = %v", a)
	}
}

// Everything that can be tapped is large enough and nothing lies on top of
// something else.
func TestButtonsAreLargeEnough(t *testing.T) {
	g := NewGame(Options{CanQuit: true})
	check := func(name string, l ButtonList) {
		for i, b := range l.Buttons {
			if b.Area.W < 72 || b.Area.H < 72 {
				t.Errorf("%s: %q is only %d x %d", name, b.Label, b.Area.W, b.Area.H)
			}
			if b.Area.X < 0 || b.Area.Y < 0 || b.Area.X+b.Area.W > 640 || b.Area.Y+b.Area.H > 480 {
				t.Errorf("%s: %q leaves the screen", name, b.Label)
			}
			for _, o := range l.Buttons[:i] {
				if a := b.Area; a.X < o.Area.X+o.Area.W && o.Area.X < a.X+a.W && a.Y < o.Area.Y+o.Area.H && o.Area.Y < a.Y+a.H {
					t.Errorf("%s: %q and %q overlap", name, b.Label, o.Label)
				}
			}
		}
	}
	check("town", g.Screen.(*Menu).ButtonList)
	g.showAreas(0)
	check("areas", g.Screen.(*Menu).ButtonList)
	g.showBriefing(Areas[0], 0)
	check("briefing", g.Screen.(*Menu).ButtonList)
	g.showOptions()
	check("options", g.Screen.(*Menu).ButtonList)
	p := g.showPicker(true, g.showTown)
	p.choose(2)
	check("skills", p.ButtonList)
	g.showRings(false, 0, g.showTown)
	check("rings", g.Screen.(*Rings).ButtonList)
	g.showTraining()
	check("training", g.Screen.(*Training).ButtonList)
	g.showWorkshop(g.showTown)
	check("workshop", g.Screen.(*Workshop).ButtonList)
	g.Profile.Pack, g.Profile.Loot = []string{"fire_ash", "fire_haze", "fire_sear"}, "fire"
	g.goHome()
	check("closed pack", g.Screen.(*Pack).ButtonList)
	tap(t, g, textOpen)
	check("open pack", g.Screen.(*Pack).ButtonList)
	r := beat(t, g, 0)
	check("result", r.ButtonList)
	g.startRun(Areas[0])
	check("run", g.Screen.(*Run).ButtonList)
}

// The chosen ring stays the same on the way to its skills or its gem and back.
func TestRingsWithAGamepad(t *testing.T) {
	g := NewGame(Options{})
	g.showRings(false, 0, g.showTown)
	g.Update(Input{Next: true}, 0)
	g.Update(Input{Next: true}, 0)
	g.Update(Input{Confirm: true}, 0)
	if p, ok := g.Screen.(*Picker); !ok || p.Slot != 2 {
		t.Fatalf("screen %T, want the skills for the third slot", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	tap(t, g, textGems)
	if w, ok := g.Screen.(*Workshop); !ok || w.Slot != 2 {
		t.Fatalf("screen %T, want the gem of the third skill", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	if r, ok := g.Screen.(*Rings); !ok || r.Slot != 2 {
		t.Fatalf("screen %T, want the third ring", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	if _, ok := g.Screen.(*Menu); !ok {
		t.Error("back does not lead to town")
	}
}

func TestPickingWithAGamepad(t *testing.T) {
	g := NewGame(Options{})
	g.showPicker(false, g.showTown)
	p := g.Screen.(*Picker)
	for p.Selected < FirstCell+1 {
		g.Update(Input{Next: true}, 0)
	}
	if p.Focus.ID != "basic_jab" || g.Profile.Loadout != defaultLoadout {
		t.Errorf("focus %s, loadout %v; walking only describes", p.Focus.ID, g.Profile.Loadout)
	}
	g.Update(Input{Confirm: true}, 0)
	if g.Profile.Loadout[0] != "basic_jab" {
		t.Error("confirm does not equip")
	}
	g.Update(Input{Back: true}, 0)
	if _, ok := g.Screen.(*Menu); !ok {
		t.Error("back does not lead to town")
	}
}

func TestFreeSlotsTakeEverything(t *testing.T) {
	if l := (Loadout{"basic_blade", "basic_blood", "basic_breather", "basic_jab"}); !l.valid() {
		t.Error("a second heal and a second attack do not fit the free slots")
	}
	if l := (Loadout{"basic_kick", "basic_blood", "basic_poison", "basic_jab"}); l.valid() {
		t.Error("the attack slot took a kick")
	}
}

func TestTradingKeepsTheFirstSlotsRight(t *testing.T) {
	l := defaultLoadout
	l.put(2, "basic_blood") // poison cannot take the place of the heal
	if l != defaultLoadout || l.Blocked(2, "basic_blood") != 1 {
		t.Errorf("loadout = %v", l)
	}
	l = Loadout{"basic_blade", "basic_blood", "basic_breather", "basic_kick"}
	l.put(2, "basic_blood") // a heal can
	if want := (Loadout{"basic_blade", "basic_breather", "basic_blood", "basic_kick"}); l != want {
		t.Errorf("loadout = %v, want %v", l, want)
	}
}

func TestHealInAFreeSlotWorksHalf(t *testing.T) {
	heals := func(l Loadout, slot int) int {
		hero, foe := newHero(l), newHero(defaultLoadout)
		hero.HP = 10
		hero.land(slot, &foe, false)
		return hero.HP - 10
	}
	whole := heals(Loadout{"basic_blade", "basic_breather", "basic_blood", "basic_kick"}, 1)
	half := heals(Loadout{"basic_blade", "basic_blood", "basic_breather", "basic_kick"}, 2)
	if whole != 18 || half != 9 {
		t.Errorf("healed %d and %d, want 18 and 9", whole, half)
	}
}
