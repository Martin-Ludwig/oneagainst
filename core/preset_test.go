package core

import (
	"slices"
	"testing"
)

// atRack is a game in which loadouts can be saved, with some skills to do so.
func atRack(t *testing.T) (*Game, *memStore) {
	t.Helper()
	store := &memStore{}
	g := NewGame(Options{Store: store})
	p := &g.Profile
	for _, a := range Areas[:11] {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	for _, id := range []string{"wild_claw", "wild_viper", "ritual_pact", "fire_sear"} {
		s := SkillByID(id)
		p.Skills = append(p.Skills, id)
		piece := Pieces[PieceFor(s)].ID
		p.Imprints[piece] = append(p.Imprints[piece], id)
	}
	return g, store
}

func TestLoadoutsComeWithTheKeel(t *testing.T) {
	g := NewGame(Options{})
	g.showEquipment(false, 0, func() {})
	if slices.ContainsFunc(g.Screen.(*Equipment).Buttons, func(b Button) bool { return b.Label == TextLoadouts }) {
		t.Error("the button is there from the start")
	}
	g, _ = atRack(t)
	g.showEquipment(false, 0, func() {})
	if g.note != textHooks {
		t.Errorf("the first look says %q", g.note)
	}
	tap(t, g, TextLoadouts)
	if _, ok := g.Screen.(*Rack); !ok {
		t.Errorf("%T", g.Screen)
	}
}

func TestALoadoutIsSavedLoadedAndDeleted(t *testing.T) {
	g, store := atRack(t)
	p := &g.Profile
	g.showRack(false, 0, func() {})
	first := p.Loadout
	tap(t, g, textKeep)
	name := p.Preset(0).Title()
	if name == "" || p.Preset(0).Skills != first || !g.Screen.(*Rack).On(0) {
		t.Fatalf("saved %+v", p.Presets)
	}
	p.Loadout[PieceFor(SkillByID("wild_claw"))] = "wild_claw"
	g.showRack(false, 1, func() {})
	tap(t, g, textKeep)
	if p.Preset(1).Name == p.Preset(0).Name {
		t.Error("two loadouts have the same name")
	}

	g = NewGame(Options{Store: store}) // everything is there after a restart
	p = &g.Profile
	g.showRack(false, 0, func() {})
	r := g.Screen.(*Rack)
	if r.On(0) || !r.On(1) {
		t.Error("the wrong one is equipped")
	}
	tap(t, g, textLoadIt)
	if p.Loadout != first {
		t.Errorf("loaded %v, want %v", p.Loadout, first)
	}
	tap(t, g, textDelete)
	if p.Preset(0).Name == "" {
		t.Fatal("deleted without a question")
	}
	tap(t, g, textReallyDelete)
	if p.Preset(0).Name != "" || p.Preset(1).Name == "" {
		t.Errorf("%+v", p.Presets)
	}
}

func TestATrainingCannotSaveLoadouts(t *testing.T) {
	g, _ := atRack(t)
	g.showRack(true, 0, func() {})
	tap(t, g, textKeep)
	if len(g.Profile.Presets) > 0 || g.note != textKeepAtHome {
		t.Errorf("%+v, %q", g.Profile.Presets, g.note)
	}
}

// Names are words that the player knows, and nobody can choose one twice.
func TestNamesOfLoadouts(t *testing.T) {
	g, _ := atRack(t)
	p := &g.Profile
	g.showRack(false, 0, func() {})
	tap(t, g, textKeep)
	tap(t, g, textRename)
	n := g.Screen.(*Names)
	for tab := range NameTabs {
		n.open(tab)
		if n.Cells() == 0 {
			t.Errorf("%s is empty", NameTabs[tab])
		}
		for _, key := range n.names {
			s := SkillByID(key)
			if nameOf(key) == "" || s != nil && !p.Owns(key) || !p.free(key) {
				t.Errorf("%s offers %q", NameTabs[tab], key)
			}
		}
	}
	key := n.Key(0)
	tap(t, g, nameOf(key))
	if p.Preset(0).Name != key {
		t.Errorf("named %q, want %q", p.Preset(0).Name, key)
	}
	if _, ok := g.Screen.(*Rack); !ok {
		t.Errorf("%T after a new name", g.Screen)
	}
}

// Two skills with the same effect name the loadout.
func TestAutomaticName(t *testing.T) {
	g, _ := atRack(t)
	p := &g.Profile
	l := defaultLoadout
	if name := p.autoName(l); SkillByID(name) == nil {
		t.Errorf("%q is no skill", name)
	}
	n := 0
	for _, s := range Skills {
		if slices.Contains(p.uses(s), Poison) && l[PieceFor(s)] == defaultLoadout[PieceFor(s)] {
			l[PieceFor(s)] = s.ID
			n++
		}
	}
	if name := p.autoName(l); n < 2 || name != Poison.String() {
		t.Errorf("%d skills with poison are called %q", n, name)
	}
}

func TestLoadoutsSurviveAnUpdate(t *testing.T) {
	g, _ := atRack(t)
	p := &g.Profile
	p.Presets = []Preset{{"gone_name", defaultLoadout}, {"wild_claw", Loadout{"gone_skill", "gone", "", "wild_claw"}}}
	p.mend()
	if p.Preset(0).Name != "" || p.Preset(1).Name != "wild_claw" {
		t.Fatalf("%+v", p.Presets)
	}
	for _, id := range p.Fit(p.Preset(1), false) {
		if SkillByID(id) == nil {
			t.Errorf("skill %q", id)
		}
	}
}
