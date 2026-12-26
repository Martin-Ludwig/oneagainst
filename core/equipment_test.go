package core

import (
	"slices"
	"testing"
)

func TestEverySkillFitsOnePiece(t *testing.T) {
	for _, s := range Skills {
		n := 0
		for i := range Pieces {
			if Pieces[i].fits(s) {
				n++
			}
		}
		if n != 1 {
			t.Errorf("%s fits %d pieces", s.ID, n)
		}
	}
	for i, id := range defaultLoadout {
		if PieceFor(SkillByID(id)) != i {
			t.Errorf("%s is not made for the %s", id, Pieces[i].Name)
		}
	}
}

func TestOldSaveGetsTheSkillsItKnows(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":3,"xp":20,"gold":45,"supplies":2,"points":4,"autoAttack":true,"sound":false}`)}
	p := NewGame(Options{Store: store}).Profile
	if p.Rank != 3 || p.Gold != 45 || !p.AutoAttack {
		t.Errorf("profile = %+v, the old values are gone", p)
	}
	if p.Loadout != defaultLoadout || p.Practice != defaultLoadout || len(p.Skills) != 5 {
		t.Errorf("loadout %v, %d skills; want the default and 5", p.Loadout, len(p.Skills))
	}
	for _, id := range p.Skills {
		if !p.Imprinted(SkillByID(id)) {
			t.Errorf("%s is not imprinted", id)
		}
	}
}

// What does not fit gives way, everything else stays.
func TestLoadoutsAreSorted(t *testing.T) {
	const skills = `"skills":["wild_claw","wild_croc","wild_roar","wild_shell","fire_gloves"]`
	for _, tt := range []struct {
		name, loadout string
		want          Loadout
	}{
		{"as before", `["wild_claw","basic_breather","wild_croc","wild_roar"]`, Loadout{"wild_claw", "basic_breather", "wild_croc", "wild_roar"}},
		{"traded", `["wild_claw","basic_breather","wild_roar","wild_croc"]`, Loadout{"wild_claw", "basic_breather", "wild_croc", "wild_roar"}},
		{"two for the armor", `["basic_blade","basic_blood","wild_shell","wild_roar"]`, Loadout{"basic_blade", "basic_breather", "basic_heavy", "wild_shell"}},
		{"two great ones", `["basic_blade","basic_blood","wild_croc","basic_heavy"]`, Loadout{"basic_blade", "basic_breather", "wild_croc", "basic_kick"}},
		{"a second attack and heal", `["wild_claw","basic_breather","basic_blood","fire_gloves"]`, Loadout{"wild_claw", "basic_breather", "basic_heavy", "basic_kick"}},
		{"not owned", `["neon_pistol","basic_blood","basic_poison","basic_kick"]`, defaultLoadout},
		{"unknown", `["basic_blade","basic_blood","basic_spoon","basic_kick"]`, defaultLoadout},
	} {
		store := &memStore{data: []byte(`{"rank":1,"challenges":["wild/boss"],` + skills + `,"loadout":` + tt.loadout + `}`)}
		if p := NewGame(Options{Store: store}).Profile; p.Loadout != tt.want {
			t.Errorf("%s: loadout = %v, want %v", tt.name, p.Loadout, tt.want)
		}
	}
}

// A socket was part of a skill once. Those in use move to the equipment, the
// others are paid back, and no gem is lost.
func TestOldSocketsMoveToTheEquipment(t *testing.T) {
	openGems(t)
	store := &memStore{data: []byte(`{"rank":3,"scrap":1,"challenges":["basic/boss","fire/boss","wild/boss","ritual/boss","clockwork/boss","neon/boss","dawn/boss"],"skills":["wild_shell","wild_roar","basic_breather"],
		"loadout":["basic_blade","basic_breather","wild_shell","wild_roar"],"gems":{"basic":1,"fire":1},
		"sockets":{"basic_blade":"basic","basic_breather":"","wild_roar":"fire","basic_jab":""}}`)}
	g := NewGame(Options{Store: store})
	for range 2 { // and only once
		p := &g.Profile
		if p.GemIn(0) != &Gems[0] || !p.Open(1) || p.GemIn(1) != nil || p.Open(2) || p.Open(3) {
			t.Errorf("sockets %v", p.Sockets)
		}
		if p.Scrap != 1+2*SocketPrice || p.Spare(GemOf("fire")) != 1 || p.Spare(GemOf("basic")) != 0 {
			t.Errorf("%d scrap, gems %v", p.Scrap, p.Gems)
		}
		g.save()
		g = NewGame(Options{Store: store})
	}
}

func TestImprinting(t *testing.T) {
	store := &memStore{}
	g := wise(store)
	p := &g.Profile
	p.Skills = append(p.Skills, "fire_gloves", "fire_sunfall")
	claws, sun := SkillByID("fire_gloves"), SkillByID("fire_sunfall")
	p.Scrap = 2*imprintScrap - 1

	g.showSkills(false, claws, g.showTown)
	tap(t, g, claws.Name) // knowing it is not enough
	if p.Loadout[0] != "basic_blade" {
		t.Fatalf("loadout %v before imprinting", p.Loadout)
	}
	tap(t, g, textEquip)
	if p.Loadout[0] != claws.ID || p.Scrap != imprintScrap-1 {
		t.Errorf("loadout %v, %d scrap", p.Loadout, p.Scrap)
	}
	for _, name := range []string{"Blade", claws.Name, "Blade"} { // the sword remembers both
		tap(t, g, name)
		tap(t, g, textEquip)
	}
	if p.Loadout[0] != "basic_blade" || p.Scrap != imprintScrap-1 || !p.Imprinted(claws) {
		t.Errorf("loadout %v, %d scrap; changing back is free", p.Loadout, p.Scrap)
	}

	p.Scrap = imprintScrap
	g.showSkills(false, sun, g.showTown)
	tap(t, g, textEquip)
	if p.Imprinted(sun) {
		t.Error("a great skill needs a raw stone")
	}
	p.Raw["fire"] = imprintRaw
	g.showSkills(false, sun, g.showTown)
	tap(t, g, textEquip)
	if p.Loadout[2] != sun.ID || p.Scrap != 0 || p.Raw["fire"] != 0 {
		t.Errorf("loadout %v, %d scrap, raw %v", p.Loadout, p.Scrap, p.Raw)
	}
	if again := NewGame(Options{Store: store}).Profile; again.Loadout != p.Loadout || !again.Imprinted(claws) {
		t.Error("the imprints were not saved")
	}
}

func TestChoosingSkills(t *testing.T) {
	store := &memStore{data: []byte("{}")}
	g := NewGame(Options{Store: store})
	tap(t, g, textShip)
	tap(t, g, textEquipment)
	tap(t, g, textSkill)
	tap(t, g, "Quick Jab")
	tap(t, g, textEquip)
	g.Update(Input{Back: true}, 0)
	g.Update(Input{Key: KeyR}, 0)
	tap(t, g, textSkill)
	m := g.Screen.(*SkillList)
	tap(t, g, "Guard") // not found yet
	if g.Profile.Loadout[3] != "basic_kick" || m.Focus.ID != "basic_guard" || m.Action() >= 0 {
		t.Errorf("loadout %v, focus %s; a locked skill is only described", g.Profile.Loadout, m.Focus.ID)
	}
	want := Loadout{"basic_jab", "basic_breather", "basic_heavy", "basic_kick"}
	if g.Profile.Loadout != want || NewGame(Options{Store: store}).Profile.Loadout != want {
		t.Errorf("loadout = %v, want %v, saved as well", g.Profile.Loadout, want)
	}
	tap(t, g, textBack) // to the equipment
	tap(t, g, textBack) // to the ship
	tap(t, g, textBack)
	if r := startMeadow(t, g); r.Hero.Chains[0].Skill.ID != "basic_jab" {
		t.Error("the hero does not fight with the loadout")
	}
}

// Every skill that can be found or tried and whose effects are in the game is on exactly one page, what the
// player has found first.
func TestSkillPages(t *testing.T) {
	g := wise(nil)
	l := someday()
	for _, practice := range []bool{false, true} {
		seen := map[string]int{}
		for i := range Pieces {
			g.showSkills(practice, SkillByID(defaultLoadout[i]), g.showTown)
			m := g.Screen.(*SkillList)
			unfound := false
			for range m.Pages() {
				for _, s := range m.Cells {
					seen[s.ID]++
					if unfound && m.State(s) != Unfound {
						t.Errorf("%s comes after what is not found", s.ID)
					}
					unfound = m.State(s) == Unfound
				}
				if m.Pages() > 1 {
					tap(t, g, textNext)
				}
			}
		}
		for _, s := range Skills {
			want := 1
			if !g.Profile.Duo() && s.ChestSkill() || !s.ready(l) || !practice && !slices.ContainsFunc(Areas, func(a Area) bool { return a.ID == s.Set }) {
				want = 0
			}
			if seen[s.ID] != want {
				t.Errorf("practice %t: %s is there %d times, want %d", practice, s.ID, seen[s.ID], want)
			}
		}
	}
}

func TestTrainingHasALoadoutOfItsOwn(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textTraining)
	tap(t, g, textEquipment)
	tap(t, g, textSkill)
	for !slices.Contains(g.Screen.(*SkillList).Cells, SkillByID("neon_pistol")) {
		tap(t, g, textNext)
	}
	tap(t, g, "Neon Pistol")
	tap(t, g, textEquip)
	tap(t, g, textBack) // to the equipment
	tap(t, g, textBack)
	tr, ok := g.Screen.(*Training)
	if !ok || tr.Hero.Chains[0].Skill.ID != "neon_pistol" {
		t.Fatal("the training does not use its loadout")
	}
	if g.Profile.Loadout != defaultLoadout || g.Profile.Owns("neon_pistol") {
		t.Error("trying a skill must not change what the player has")
	}
}

func TestTraitsWork(t *testing.T) {
	g := NewGame(Options{})
	f, foe := g.Profile.hero(defaultLoadout), newHero(defaultLoadout)
	for stat, want := range map[string]int{statGate: 5, statHealing: 5, statDamage: 5, statDamageTaken: -5} {
		if got := f.modifier(stat, &foe); got != want {
			t.Errorf("%s %+d, want %+d", stat, got, want)
		}
	}
}

// The chosen piece stays the same on the way to its skills or its gem and back.
func TestEquipmentWithAGamepad(t *testing.T) {
	openGems(t)
	g := wise(nil)
	g.showEquipment(false, 0, g.showTown)
	g.Update(Input{Right: true}, 0)
	g.Update(Input{Right: true}, 0)
	g.Update(Input{Confirm: true}, 0) // on to the button
	g.Update(Input{Confirm: true}, 0)
	if m, ok := g.Screen.(*SkillList); !ok || m.Slot != 2 {
		t.Fatalf("screen %T, want the skills for the amulet", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	tap(t, g, textAddGem)
	if w, ok := g.Screen.(*GemList); !ok || w.Slot != 2 {
		t.Fatalf("screen %T, want the gem of the amulet", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	if e, ok := g.Screen.(*Equipment); !ok || e.Slot != 2 {
		t.Fatalf("screen %T, want the amulet", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	if _, ok := g.Screen.(*Menu); !ok {
		t.Error("back does not lead to town")
	}
}

func TestImprintingWithAGamepad(t *testing.T) {
	g := wise(nil)
	g.Profile.Skills = append(g.Profile.Skills, "fire_gloves")
	g.Profile.Scrap = imprintScrap
	g.showSkills(false, SkillByID("basic_blade"), g.showTown)
	m := g.Screen.(*SkillList)
	for m.Focus.ID != "fire_gloves" {
		g.Update(Input{Right: true}, 0)
	}
	if g.Profile.Loadout != defaultLoadout {
		t.Errorf("loadout %v; walking only describes", g.Profile.Loadout)
	}
	g.Update(Input{Confirm: true}, 0) // leads to the button with the price
	if g.Profile.Imprinted(m.Focus) {
		t.Error("the first press already paid")
	}
	g.Update(Input{Confirm: true}, 0)
	if g.Profile.Loadout[0] != "fire_gloves" || m.Cells[m.Selected].ID != "fire_gloves" {
		t.Errorf("loadout %v, button %d", g.Profile.Loadout, m.Selected)
	}
	g.Update(Input{Back: true}, 0)
	if _, ok := g.Screen.(*Menu); !ok {
		t.Error("back does not lead to town")
	}
}
