package core

import (
	"slices"
	"strings"
	"testing"
)

// texts are the tips that p gets.
func (p *Profile) texts() string {
	var all []string
	for _, t := range p.tips() {
		all = append(all, t.Text)
	}
	return strings.Join(all, "\n")
}

func TestTipsNameOnlyWhatIsMissing(t *testing.T) {
	p := newProfile()
	p.Paced = true
	p.Gold, p.Scrap = 1000, 100
	if got := p.texts(); got != "" {
		t.Errorf("a new game, where nobody can do anything yet: %q", got)
	}

	p.Challenges = append(p.Challenges, "meadow/"+bossKey, "basic/"+bossKey)
	for _, a := range Areas[:5] {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	if !p.InVillage() {
		t.Fatal("the village is still shut")
	}
	if got := p.texts(); !strings.Contains(got, Pieces[tipOrder[0]].Name) || !strings.Contains(got, "smith") {
		t.Errorf("the smith has work: %q", got)
	}
	if got := p.texts(); strings.Contains(got, "gem") {
		t.Errorf("there are no gems yet: %q", got)
	}

	for i := range Pieces { // the smith is done
		p.Levels[Pieces[i].ID] = len(Improvements)
	}
	if got := p.texts(); got != "" {
		t.Errorf("nothing is left: %q", got)
	}
}

func TestGemTip(t *testing.T) {
	p := newProfile()
	for _, a := range Areas[:5] {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	for i := range Pieces {
		p.Levels[Pieces[i].ID] = len(Improvements)
	}
	gem := &Gems[0]
	p.Bought = append(p.Bought, gem.ID)
	p.Gems[gem.ID], p.Scrap = len(Pieces), SocketPrice*len(Pieces)
	for n := range Pieces {
		if tip := p.gemTip(); !strings.Contains(tip.Text, Pieces[tipOrder[n]].Name) {
			t.Fatalf("%d gems are in, the tip is %q", n, tip.Text)
		}
		p.equipGem(gem, tipOrder[n])
	}
	if tip := p.gemTip(); tip.On() {
		t.Errorf("all gems are in: %q", tip.Text)
	}
}

func TestSavingTipOnlyWithoutAnother(t *testing.T) {
	p := newProfile()
	for _, a := range Areas[:5] {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	p.Gold, p.Scrap = Improvements[0].Gold-15, 50
	if got := p.texts(); !strings.HasPrefix(got, "With 15 more gold") {
		t.Errorf("the smith needs a little more gold: %q", got)
	}
}

func TestEveryDefeatBringsAnotherTip(t *testing.T) {
	g := NewGame(Options{})
	p := &g.Profile
	for _, a := range Areas[:5] {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	p.Gold, p.Scrap = 1000, 100
	p.Bought = append(p.Bought, Gems[0].ID)
	p.Gems[Gems[0].ID] = 1
	all := p.tips()
	if len(all) < 2 {
		t.Fatalf("only %v", all)
	}
	first, second := g.advise(), g.advise()
	if first == second || !slices.Contains(all, second) {
		t.Errorf("%v, then %v", first, second)
	}
	if got := g.still(all[0]); got != all[0] {
		t.Errorf("nobody followed %v, and now it is %v", all[0], got)
	}
	p.equipGem(&Gems[0], tipOrder[0])
	for _, old := range all {
		if got := g.still(old); !slices.Contains(p.tips(), got) {
			t.Errorf("%v is still there", got)
		}
	}
}

func TestLostModesBringATip(t *testing.T) {
	g := NewGame(Options{})
	p := &g.Profile
	for _, a := range Areas[:6] {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	p.Gold, p.Scrap = 1000, 100
	lose := func() {
		t.Helper()
		r := g.Screen.(*Run)
		r.Outcome = Lost
		r.leave()
	}
	g.showRush(&Worlds[0], true, g.showTown)
	rush := g.Screen.(*Rush)
	rush.start()
	lose()
	g.showArena(&Modes[0], g.showTown)
	arena := g.Screen.(*Arena)
	arena.start()
	lose()
	g.showRaid(&Raids[0], true, g.showTown)
	raid := g.Screen.(*Siege)
	raid.start()
	lose()
	if !rush.Tip.On() || !arena.Tip.On() || !raid.Tip.On() {
		t.Errorf("rush %v, arena %v, raid %v", rush.Tip, arena.Tip, raid.Tip)
	}
	arena.start()
	g.Screen.(*Run).leave() // given up
	if arena.Tip.On() {
		t.Errorf("nobody lost: %v", arena.Tip)
	}
}
