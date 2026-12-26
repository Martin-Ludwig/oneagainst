package core

import (
	"slices"
	"testing"
)

// A new player meets few effects, every boss teaches one at most, and all that are
// taught are explained.
func TestEffectsComeOneByOne(t *testing.T) {
	g := NewGame(Options{})
	count := func() (n int) {
		for _, known := range g.Profile.lore() {
			n += one(known)
		}
		return n - 1 // for no status
	}
	n := count()
	if n != len(firstEffects) {
		t.Errorf("a new player knows %d effects", n)
	}
	for _, a := range Places() {
		g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
		n += one(a.Teaches != noStatus)
		if got := count(); got != n {
			t.Errorf("%s: %d effects, want %d", a.Place, got, n)
		}
		if a.Teaches != noStatus && effectTexts[a.Teaches] == "" {
			t.Errorf("%s: %q is not explained", a.Place, a.Teaches.Name())
		}
	}
	for s := noStatus + 1; s < statusCount; s++ {
		if s.Name() == "" {
			t.Errorf("%v has no name", s)
		}
	}
}

// Whatever a player can equip does only what is known and says so.
func TestSkillsDoOnlyWhatIsKnown(t *testing.T) {
	var p Profile
	for _, a := range Places() {
		l := p.lore()
		for _, s := range Skills {
			if !s.ready(l) {
				continue
			}
			v := s.under(l)
			if len(v.missing(l)) > 0 || v.Passive != nil && !l.all(v.Passive.Effects) {
				t.Errorf("before %s: %s does something unknown", a.Place, s.ID)
			}
			for i := range v.Stages {
				m := &v.Stages[i]
				if len(m.Effects) == 0 || m.Skill != v || m.Follow != nil && !l.all(m.Follow.Effects) {
					t.Errorf("before %s: stage %d of %s is broken", a.Place, i, s.ID)
				}
			}
			if v != s && s.missing(l) != nil && v.Text == s.Text && sleepers[s.ID].Text != "" {
				t.Errorf("before %s: %s promises too much", a.Place, s.ID)
			}
		}
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	for id := range sleepers {
		if SkillByID(id) == nil {
			t.Errorf("there is no skill %q", id)
		}
	}
}

// The foes of an area know what is taught there, but nothing beyond.
func TestFoesDoOnlyWhatIsKnown(t *testing.T) {
	g := NewGame(Options{})
	for _, a := range Places() {
		l := g.Profile.lore()
		l[a.Teaches] = true
		for _, kind := range append(slices.Clone(a.Enemies), a.Boss) {
			e := newEnemy(kind, 1, false)
			basic := e.Chains[0].Skill.ID
			if e.know(l); len(e.Chains) == 0 || e.Chains[0].Skill.ID != basic {
				t.Fatalf("%s lost the basic attack", kind.Name)
			}
			for _, c := range e.Chains {
				if missing := c.Skill.missing(l); len(missing) > 0 {
					t.Errorf("%s: %s has %s", kind.Name, c.Skill.ID, missing[0].Name())
				}
			}
		}
		g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
	}
}

// The first victory over the first boss brings Poison, with its lesson and the
// skill that everybody has.
func TestTheFirstBossTeachesPoison(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	poison := SkillByID("basic_poison")
	if g.known(poison, false) != Asleep || g.known(poison, true) != Asleep || g.Profile.Wakes(poison) == "" {
		t.Error("Poison is there from the start")
	}
	beat(t, g, 0)
	if !g.Profile.Owns(poison.ID) || !g.Profile.Imprinted(poison) {
		t.Fatal("the player does not get Poison")
	}
	l := g.effectLesson(Poison)
	if !slices.Contains(l.Skills, poison) || slices.Contains(l.Skills, SkillByID("basic_heavy")) {
		t.Errorf("the lesson shows %d skills", len(l.Skills))
	}
	if p := NewGame(Options{Store: store}).Profile; !p.Imprinted(poison) || p.Wakes(poison) != "" {
		t.Error("Poison was not saved")
	}
}

// Whoever played before effects were locked loses nothing, it only waits.
func TestOldFindsWait(t *testing.T) {
	g := NewGame(Options{Store: &memStore{data: []byte(`{"rank":5,"scrap":9,"skills":["neon_redline","fire_kindling"],
		"loadout":["basic_blade","basic_blood","fire_kindling","neon_redline"],"imprints":{"plain_amulet":["fire_kindling"]},
		"gems":{"basic":1},"sockets":{"old_sword":"basic"}}`)}})
	p := &g.Profile
	if p.Loadout != defaultLoadout || p.GemIn(0) != nil || p.HasGems() {
		t.Errorf("loadout %v, gem %v", p.Loadout, p.GemIn(0))
	}
	kindling := SkillByID("fire_kindling")
	if !p.Owns(kindling.ID) || !p.Owns("neon_redline") || p.canImprint(kindling) {
		t.Errorf("skills %v", p.Skills)
	}
	openGems(t)
	p.graduate()
	if g.known(kindling, false) != Ready || p.GemIn(0) != &Gems[0] {
		t.Error("what was found does not come back")
	}
}

func TestGoalsWaitForTheirEffect(t *testing.T) {
	g := NewGame(Options{})
	waits := func(a Area, key string) bool {
		i := slices.IndexFunc(a.Challenges, func(c Challenge) bool { return c.Key == key })
		return a.Challenges[i].Goal.Waits(&g.Profile)
	}
	if !waits(Areas[0], "poison") || !waits(Areas[1], "burn") || waits(Areas[0], "perfects") {
		t.Error("a new player is asked for the wrong things")
	}
	g.Profile.graduate()
	for _, a := range Places() {
		for _, c := range a.Challenges {
			if waits(a, c.Key) {
				t.Errorf("%s: %q can never be reached", a.Place, c.Goal.Text)
			}
		}
	}
}

// Every place says what it needs, also one that waits for a finale.
func TestEveryPlaceSaysWhatItNeeds(t *testing.T) {
	p := newProfile()
	for _, a := range Places() {
		if p.Needs(a) == "" {
			t.Errorf("%s says nothing", a.Place)
		}
	}
}
