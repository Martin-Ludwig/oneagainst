package core

import (
	"encoding/json"
	"slices"
	"strings"
	"testing"
	"time"
)

const (
	kickAt     = 4 // in the default loadout
	breatherAt = 1
	oneCharge  = 20 * time.Second // of the kick, for the player
)

// riveted is a hero after the smith has worked on some skills, and a foe that nothing happens to.
func riveted(ids ...string) (Profile, Fighter, *Fighter) {
	p := upTo("")
	p.Upgrades = ids
	h := p.hero(defaultLoadout)
	h.Traits, h.Energy = nil, 0 // the shoes shorten cooldowns
	return p, h, &Fighter{HP: 99999, MaxHP: 99999, Power: 100, Chains: []Chain{{Skill: SkillByID("basic_jab")}}}
}

// kicks presses the kick and reports whether it landed.
func kicks(h, foe *Fighter) bool {
	used := h.Chains[kickAt].uses
	h.press(kickAt, foe)
	return h.Chains[kickAt].uses > used
}

func TestTwoKicksInARow(t *testing.T) {
	_, h, foe := riveted("basic_kick")
	c := &h.Chains[kickAt]
	if c.Rest() != oneCharge {
		t.Fatalf("a charge takes %v", c.Rest())
	}
	if !kicks(&h, foe) || !kicks(&h, foe) {
		t.Fatal("two kicks in a row do not work")
	}
	if kicks(&h, foe) || c.Charges() != 0 {
		t.Error("there is a third charge")
	}
	for n := 3; n <= 4; n++ {
		if h.advance(oneCharge-frame, foe); kicks(&h, foe) {
			t.Errorf("kick %d comes too early", n)
		}
		if h.advance(frame, foe); c.Charges() != 1 || !kicks(&h, foe) {
			t.Errorf("kick %d does not come after %v", n, oneCharge)
		}
	}
	if h.advance(2*oneCharge, foe); c.Charges() != 2 || c.Charge() != 1 {
		t.Errorf("%d charges after a long time", c.Charges())
	}
	if h.advance(time.Hour, foe); c.Charges() != 2 {
		t.Errorf("%d charges after an hour", c.Charges())
	}
}

func TestAKickInVainKeepsItsCharge(t *testing.T) {
	_, h, foe := riveted("basic_kick")
	foe.steady = steadyTime
	var l ButtonList
	if l.setSkills(&h, foe); l.Buttons[kickAt-1].Why != TextFoeSteady || l.Buttons[kickAt-1].Disabled {
		t.Errorf("the button says %q", l.Buttons[kickAt-1].Why)
	}
	c := &h.Chains[kickAt]
	if kicks(&h, foe) || c.Charges() != 2 || c.Refused == 0 || h.Waiting != nil || foe.HP != foe.MaxHP {
		t.Errorf("%d charges, and it did something", c.Charges())
	}
	c.Called = true
	if !kicks(&h, foe) {
		t.Error("a kick that is up for sale cannot be kept")
	}
	foe.steady, h.Chains[kickAt] = 0, Chain{Skill: c.Skill, pace: h.Pace}
	if l.setSkills(&h, foe); l.Buttons[kickAt-1].Why != "" {
		t.Error("the button still says that the foe is steady")
	}
	c.Cooldown = time.Second
	if l.setSkills(&h, foe); l.Buttons[kickAt-1].Why != "" {
		t.Error("the button says something about the foe, but no charge is left")
	}
	c.Cooldown = 0
	foe.Bar.start(foe.Chains[0].Next(), time.Second)
	if !kicks(&h, foe) || foe.Bar.Move != nil || h.InVain(kickAt, foe) != true {
		t.Error("the first kick does not interrupt, or the second would be wasted")
	}

	// The usual kick works as ever.
	_, h, foe = riveted()
	foe.steady = steadyTime
	if !kicks(&h, foe) {
		t.Error("the usual kick is refused")
	}
	// And every button finishes the running move, also one in vain.
	_, h, foe = riveted("basic_kick")
	h.goOn(foe)
	foe.steady, h.Bar.Charged = steadyTime, h.Bar.Time-frame
	if h.press(kickAt, foe); h.Deeds.Perfects != 1 || h.Chains[kickAt].Charges() != 2 {
		t.Error("the kick does not finish the basic attack")
	}
}

func TestChargesFillFaster(t *testing.T) {
	_, h, foe := riveted("basic_kick")
	c := &h.Chains[kickAt]
	h.Traits = []Effect{{Do: doModify, Stat: statCooldown, Amount: 25}}
	kicks(&h, foe)
	kicks(&h, foe)
	if h.advance(oneCharge*4/5, foe); c.Charges() != 1 {
		t.Error("skills ready sooner do not fill the first charge")
	}
	if h.advance(oneCharge*4/5, foe); c.Charges() != 2 {
		t.Error("nor the second one")
	}

	h.Traits = nil
	kicks(&h, foe)
	left := c.Filling
	if h.speedUp(0, 3); c.Filling != left-6*time.Second {
		t.Errorf("speed_cooldowns leave %v of %v", c.Filling, left)
	}
	kicks(&h, foe) // what is over goes on into the next charge
	kicks(&h, foe)
	left = c.Cooldown + c.Filling
	if h.speedUp(0, 9); c.Cooldown != 0 || c.Filling != left-18*time.Second {
		t.Errorf("%v and %v are left of %v", c.Cooldown, c.Filling, left)
	}
}

func TestChargesOverARun(t *testing.T) {
	g := NewGame(Options{})
	g.Profile = upTo("")
	g.Profile.Upgrades, g.Profile.Loadout = []string{"basic_kick"}, defaultLoadout
	for range 2 { // every run begins with both
		g.startRun(areaByID("basic"))
		r := g.Screen.(*Run)
		c := &r.Hero.Chains[kickAt]
		if c.Charges() != 2 {
			t.Fatalf("a run begins with %d charges", c.Charges())
		}
		c.step()
		c.step()
	}
	_, h, foe := riveted("basic_kick")
	kicks(&h, foe)
	kicks(&h, foe)
	h.rest()
	if c := &h.Chains[kickAt]; c.Charges() != 0 {
		t.Error("the end of a fight fills the charges")
	} else if h.recover(oneCharge); c.Charges() != 1 { // the way to the next foe
		t.Errorf("%d charges after the way to the next foe", c.Charges())
	}
}

func TestBreatherGivesRegen(t *testing.T) {
	_, h, foe := riveted("basic_breather")
	if h.HP != h.MaxHP {
		t.Fatal("the hero is hurt")
	}
	if h.press(breatherAt, foe); h.Has(Regen) == 0 || h.states[Regen].left != 8*time.Second {
		t.Errorf("Regen for %v", h.states[Regen].left)
	}
	if h.Waiting == nil {
		t.Error("its follow-up is gone")
	}
	_, h, foe = riveted()
	if h.press(breatherAt, foe); h.Has(Regen) != 0 {
		t.Error("the usual Breather gives Regen")
	}
}

func TestOldGamesHaveNoUpgrades(t *testing.T) {
	var p Profile
	if err := json.Unmarshal([]byte(`{"rank": 40, "seen": ["two_pillows"], "skills": ["basic_kick"]}`), &p); err != nil {
		t.Fatal(err)
	}
	p.mend()
	kick := SkillByID("basic_kick")
	if len(p.Upgrades) != 0 || p.View(kick).Upgraded || p.View(kick).Cooldown != kick.Cooldown {
		t.Error("an old game has upgrades")
	}
	if data, _ := json.Marshal(p); strings.Contains(string(data), "upgrades") {
		t.Error("and saves some")
	}
	p.Upgrades = []string{"basic_kick", "gone", "basic_blade", "basic_kick"}
	data, _ := json.Marshal(p)
	p = Profile{}
	if err := json.Unmarshal(data, &p); err != nil {
		t.Fatal(err)
	}
	if p.mend(); !slices.Equal(p.Upgrades, []string{"basic_kick"}) || !p.View(kick).Upgraded {
		t.Errorf("a saved game comes back with %v", p.Upgrades)
	}
}

// The foes keep the skills as they are in the data, and so does the data itself.
func TestOnlyThePlayerHasUpgrades(t *testing.T) {
	p, _, _ := riveted("basic_kick", "basic_breather")
	for _, id := range p.Upgrades {
		s := SkillByID(id)
		v := p.View(s)
		if s.Upgraded || s.Charges != 0 || v == s || v.Text == s.Text || strings.Contains(v.Text, "4 charges") {
			t.Errorf("%s: %q becomes %q", id, s.Text, v.Text)
		}
		if v.Stages[0].Follow == nil || v.Stages[0].Skill != v {
			t.Errorf("%s has lost what it leaves", id)
		}
		if terms := termNames(v.terms(p.lore())); !slices.Contains(terms, map[string]string{"basic_kick": "Charges", "basic_breather": "Regen"}[id]) {
			t.Errorf("%s is explained with %v", id, terms)
		}
	}
	usher := newEnemy(kindOf("mesmer", "usher"), 1, false)
	if c := usher.Chains[1]; c.Skill != SkillByID("basic_kick") || c.Most() != 1 {
		t.Error("a foe has the better kick")
	}
}

// The mould, gems and loadouts go on with a better skill.
func TestUpgradesGoWithTheRest(t *testing.T) {
	p := upTo("")
	p.Skills = append(p.Skills, "slag_toll")
	kick, toll := SkillByID("basic_kick"), SkillByID("slag_toll")
	p.Mould = Mould{kick.ID, toll.ID}
	p.mendMould()
	plain := *p.View(toll).Stages[0].Follow
	p.Upgrades = []string{kick.ID}
	if p.mend(); p.Mould.From != kick.ID {
		t.Fatal("the mould is empty")
	}
	if v := p.View(kick); v.Charges != 2 || v.Stages[0].Follow != nil || v.Stages[0].Lent != toll {
		t.Error("the better kick is not poured")
	}
	if got := *p.View(toll).Stages[0].Follow; got.Text != plain.Text {
		t.Errorf("Bell Toll leaves %q instead of %q", got.Text, plain.Text)
	}
	p.Loadout = defaultLoadout
	if l := p.Fit(Preset{Name: "x", Skills: defaultLoadout}); l != defaultLoadout || p.hero(l).Chains[kickAt].Skill.Charges != 2 {
		t.Error("a loadout does without it")
	}
}

func TestTheSmithTightensARivet(t *testing.T) {
	g := NewGame(Options{})
	g.Profile = upTo("corridor")
	p, kick := &g.Profile, SkillByID("basic_kick")
	p.Raw["basic"] = upgradeRaw - 1
	list := func() *SkillList {
		g.showSmith(PieceFor(kick), func() {})
		g.Screen.(*Equipment).skills()
		return g.Screen.(*SkillList)
	}
	told := func() bool {
		return slices.ContainsFunc(p.guideLater(), func(e Entry) bool { return e.Key == guideUpgrades.Key })
	}
	if p.Rivets() || p.NewUpgrade(kickAt) || list().Upgrade() >= 0 || told() {
		t.Error("something shows it before the end of the act")
	}
	p.Seen = append(p.Seen, guideUpgradeAfter)
	if !p.NewUpgrade(kickAt) || !p.NewUpgrade(breatherAt) || p.NewUpgrade(0) || !told() {
		t.Error("nothing shows it after the act")
	}
	if g.showSkills(kick, func() {}); g.Screen.(*SkillList).Upgrade() >= 0 {
		t.Error("it is there without the smith")
	}
	m := list()
	i := m.Upgrade()
	if i < 0 || m.Buttons[i].Area.H < 72 {
		t.Fatal("no button for it")
	}
	g.Update(Input{Key: KeyX}, frame)
	r, ok := g.Screen.(*Rivet)
	if !ok || !r.Talk.Speaking() || p.NewUpgrade(kickAt) || !r.Then.Upgraded || r.Now.Upgraded {
		t.Fatal("X does not lead to it")
	}
	hear := func() {
		for range 20 {
			g.Update(Input{Confirm: r.Talk.Speaking()}, time.Second)
		}
	}
	hear()
	short := func(why string) {
		t.Helper()
		r.layout()
		if b := r.Buttons[0]; !b.Disabled || b.Why != why {
			t.Errorf("the button says %q, not %q", b.Why, why)
		}
		if g.Update(Input{Confirm: true}, frame); len(p.Upgrades) != 0 {
			t.Error("it was done without the price")
		}
	}
	short("Shards: lunch tins from Green Meadow")
	p.Raw["basic"], p.Scrap = upgradeRaw, upgradeScrap-1
	short("You need 4 scrap")
	p.Scrap, p.Gold = upgradeScrap, upgradeGold-1
	short("You need 1000 gold")
	p.Gold = upgradeGold
	r.layout()
	g.Update(Input{Confirm: true}, frame)
	if !slices.Equal(p.Upgrades, []string{kick.ID}) || p.Gold != 0 || p.Scrap != 0 || p.Raw["basic"] != 0 {
		t.Fatalf("%v with %d gold, %d scrap and %d shards", p.Upgrades, p.Gold, p.Scrap, p.Raw["basic"])
	}
	if !r.Talk.Speaking() || r.Talk.Lines[0] != textTight || !r.Buttons[0].Disabled {
		t.Error("the smith says nothing about it")
	}
	hear()
	if g.Update(Input{Back: true}, frame); g.Screen != Screen(m) && g.Screen == Screen(r) {
		t.Error("there is no way back")
	}
	if list().Upgrade() >= 0 {
		t.Error("it can be done twice")
	}
	// With a skill that is not worn both buttons have room.
	p.Loadout[kickAt], p.Upgrades = "wild_roar", nil
	m = list()
	m.Focus = kick
	m.layout()
	a, b := m.Buttons[m.Action()].Area, m.Buttons[m.Upgrade()].Area
	if a.H < 72 || b.H < 72 || b.Y+b.H > a.Y || a.Y+a.H > 480 {
		t.Errorf("the buttons lie at %v and %v", a, b)
	}
}

func TestUpgradesAreChecked(t *testing.T) {
	regen := []Effect{{Do: doApply, Status: Regen, Amount: 4, To: bySelf}}
	for what, bad := range map[string]Upgrade{
		"no text":     {Charges: 2},
		"no change":   {Text: "x"},
		"one charge":  {Text: "x", Charges: 1},
		"bad effects": {Text: "x", Effects: []Effect{{Do: "sing"}}},
		"wrong side":  {Text: "x", Effects: []Effect{{Do: doApply, Status: Regen, Amount: 4, To: byFoe}}},
	} {
		if bad.check(SkillByID("basic_kick")) == nil {
			t.Error(what, "is fine")
		}
	}
	good := Upgrade{Text: "x", Effects: regen}
	if good.check(SkillByID("basic_kick")) != nil || good.check(SkillByID("basic_blade")) == nil {
		t.Error("not every skill can have an upgrade")
	}
	data := strings.Replace(string(skillData), `"charges": 2`, `"charge": 2`, 1)
	if _, _, err := loadSkills([]byte(data)); err == nil {
		t.Error("an unknown field is not noticed")
	}
}

// The simulated players can use better skills: with both they keep at least as much HP.
func TestBotsUseUpgrades(t *testing.T) {
	a, b := areaByID("cooling"), bots[1]
	b.level = Normal
	left := func(b bot) (hp int) {
		for seed := range uint64(24) {
			if f := b.explore(a, defaultLoadout, seed); f.won {
				hp += f.hp
			}
		}
		return hp / 24
	}
	plain := left(b)
	b.better = []string{"basic_kick", "basic_breather"}
	if better := left(b); better < plain {
		t.Errorf("%d%% HP left with upgrades, %d%% without", better, plain)
	} else {
		t.Logf("%d%% HP left with upgrades, %d%% without", better, plain)
	}
}
