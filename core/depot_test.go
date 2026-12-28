package core

import (
	"slices"
	"strings"
	"testing"
	"time"
)

// alone is a player whose partner has left and who has just come to the Depot.
func inTheDepot() *Game {
	g := caseClosed()
	p := &g.Profile
	p.Challenges = append(p.Challenges, nowServing.ID+"/"+bossKey)
	p.Seen = append(p.Seen, verdict.Key, depotArrival.Key)
	p.Rank, p.Supplies = depot.Rank, 99
	return g
}

// in the Depot with all aisles behind the player.
func beforeTheDrawer() *Game {
	g := inTheDepot()
	p := &g.Profile
	for i, a := range depotAreas {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
		p.Told = append(p.Told, depotTale[i].Key)
	}
	for _, s := range depotVisits {
		p.Seen = append(p.Seen, s.Key)
	}
	return g
}

// started is a run whose first foe is the boss, without any words before.
func started(g *Game, a Area) *Run {
	a.Stages, a.Words, a.Hails = 1, nil, nil
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	r.layout()
	return r
}

// strike lets the hero land a move at once.
func strike(r *Run, i int, early bool) { r.Hero.land(i, &r.Enemy.Fighter, early) }

func TestTheSignFillsAndStays(t *testing.T) {
	g := inTheDepot()
	a := depotAreas[0]
	a.Hails = nil
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	if r.Ring == nil || r.Ring.Next().Key != "magpie" || r.Hero.Duo {
		t.Fatalf("%+v at the ring, she is here: %v", r.Ring, r.Hero.Duo)
	}
	r.Enemy.MaxHP, r.Enemy.HP = 9999, 9999
	strike(r, shoes, false)
	strike(r, shoes, true)
	wait(g, 2*frame)
	if r.Ring.Points != moveCounts*3 {
		t.Errorf("%d points for a plain and a perfect move", r.Ring.Points)
	}
	r.Enemy.HP = 0
	wait(g, stagePause+5*frame)
	if r.Stage != 2 || r.Ring.Points != moveCounts*3 {
		t.Errorf("stage %d, %d points", r.Stage, r.Ring.Points)
	}
}

func TestTheBaronWaitsForABigMove(t *testing.T) {
	g := inTheDepot()
	r := started(g, depotAreas[0])
	big := &r.Enemy.Chains[1]
	r.Ring.Points = r.Ring.Need
	r.cheer(0)
	if r.Ring.Acts != 0 {
		t.Fatal("he sells nothing")
	}
	r.Enemy.charging, r.Enemy.steady = 1, steadyTime // nobody else could interrupt it now
	r.Enemy.Bar.start(big.Next(), 3*time.Second)
	r.cheer(0)
	if r.Ring.Acts != 1 || r.Ring.Sold != 1 || r.Ring.Points != 0 || r.Enemy.Bar.Move != nil || !r.Twist.Shown() {
		t.Errorf("%+v", r.Ring)
	}
}

func TestTheOthersHelp(t *testing.T) {
	r := started(inTheDepot(), depotAreas[0])
	m := r.Enemy.Chains[0].Next()
	if lightsOut(r) {
		t.Error("she puts somebody to sleep who does nothing")
	}
	r.Enemy.Bar.start(m, m.Time)
	if !lightsOut(r) || r.Enemy.Dozes != dozeLasts || r.Enemy.Bar.Move != nil {
		t.Error("the foe is awake")
	}
	r.Enemy.HP = 9999
	for left := dozeLasts - 5*frame; left > 0; left -= frame {
		r.Enemy.act(frame, &r.Hero, r.game.rng)
		if r.Enemy.Bar.Move != nil {
			t.Fatal("it moves in its sleep")
		}
	}
	before := r.Hero.speed(m)
	comeIn(r)
	if got := r.Hero.speed(m); got != before*(100+tideFast)/100 {
		t.Errorf("speed %d after %d", got, before)
	}
	if makeVoid(r) {
		t.Error("there was nothing to stamp")
	}
	r.Enemy.give(Rage, 3, &r.Enemy.Fighter)
	r.Enemy.give(Shield, 9, &r.Enemy.Fighter)
	if !makeVoid(r) || r.Enemy.Has(Rage)+r.Enemy.Has(Shield) > 0 {
		t.Error("the foe keeps something")
	}
}

// The helper who fits best is chosen, and what the player wants instead is kept.
func TestWhoStandsThere(t *testing.T) {
	g := inTheDepot()
	p := &g.Profile
	dream := depotAreas[1]
	if h := p.HelperFor(dream); h.Key != "magpie" || len(p.Helpers()) != 1 {
		t.Errorf("%s comes before the boss is beaten", h.Name)
	}
	p.Challenges = append(p.Challenges, "parcel/"+bossKey, "mail/"+bossKey)
	p.Told = append(p.Told, "refund")
	if h := p.HelperFor(dream); h.Key != "hush" {
		t.Errorf("%s instead of her", h.Name)
	}
	g.showBriefing(dream)
	tap(t, g, "Madame Hush")
	if h := p.HelperFor(dream); h.Key != "magpie" {
		t.Errorf("%s was not changed", h.Name)
	}
	for _, h := range Helpers {
		for _, a := range depotAreas {
			if h.Views != nil && h.Views[a.ID] == "" {
				t.Errorf("%s has nothing to say about %s", h.Name, a.Place)
			}
		}
	}
}

func TestPaperTearsLayerByLayer(t *testing.T) {
	r := started(inTheDepot(), depotAreas[0])
	f := &r.Enemy.Fighter
	hp := f.HP
	f.hurt(100, 1)
	if f.Paper.Layers != PaperLayers-1 || hp-f.HP != 100-paperHolds {
		t.Errorf("%d layers, %d HP lost", f.Paper.Layers, hp-f.HP)
	}
	f.hurt(9, 3)
	if f.Paper.Layers != 0 || hp-f.HP != 100-paperHolds {
		t.Errorf("%d layers after a move with three hits", f.Paper.Layers)
	}
	f.HP = f.MaxHP // so that nothing gets taped
	r.Enemy.house(wrapsAfter, &r.Hero, r.game.rng)
	if f.Paper.Layers != PaperLayers {
		t.Error("she does not wrap herself again")
	}
}

func TestTapeTearsOrGivesWay(t *testing.T) {
	r := started(inTheDepot(), depotAreas[0])
	r.Hero.Energy = MaxEnergy
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	r.Enemy.house(frame, &r.Hero, r.game.rng)
	i := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool { return c.Taped > 0 })
	if i < 1 || r.Hero.CanPress(i) {
		t.Fatalf("skill %d is taped", i)
	}
	strike(r, 0, true) // any other may be the one, and cool down
	if r.Hero.CanPress(i) {
		t.Error("one perfect move is enough")
	}
	strike(r, 0, true)
	if !r.Hero.CanPress(i) {
		t.Error("two are not enough")
	}
	r.Hero.Chains[i].Taped, r.Hero.Chains[i].Tape = tapeHolds, tapeStrips
	r.Hero.recover(tapeHolds)
	if !r.Hero.CanPress(i) {
		t.Error("it never gives way")
	}
}

func TestNumberSevenGetsTheHerd(t *testing.T) {
	g := inTheDepot()
	r := started(g, depotAreas[1])
	r.Hero.Deeds.Landed = 40 // of the foes before
	r.Enemy.house(frame, &r.Hero, g.rng)
	for range HerdRuns - 1 {
		strike(r, shoes, false)
	}
	r.Enemy.house(frame, &r.Hero, g.rng)
	if r.Enemy.Herd.Count != HerdRuns-1 || r.Hero.HP != r.Hero.MaxHP {
		t.Fatalf("%+v", *r.Enemy.Herd)
	}
	hp := r.Enemy.HP
	r.Enemy.Deeds.Landed++ // the sheep forgets to wait
	r.Enemy.house(frame, &r.Hero, g.rng)
	if h := r.Enemy.Herd; h.Count != 0 || h.Hero || hp-r.Enemy.HP != herdHurts || r.Hero.HP != r.Hero.MaxHP {
		t.Errorf("%+v", *h)
	}
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	r.Enemy.house(frame, &r.Hero, g.rng)
	if r.Enemy.Herd.Says() != HerdRuns {
		t.Errorf("backwards it begins with %d", r.Enemy.Herd.Says())
	}
}

func TestOffTheBarrel(t *testing.T) {
	r := started(inTheDepot(), depotAreas[2])
	plain := r.Hero.factor(&Fighter{})
	if got := r.Hero.factor(&r.Enemy.Fighter); got != plain*seatedHits {
		t.Errorf("sitting %v, want %v", got, plain*seatedHits)
	}
	i := slices.IndexFunc(r.Enemy.Chains, func(c Chain) bool { return c.Next().Big })
	r.Enemy.land(i, &r.Hero, false)
	r.Enemy.house(frame, &r.Hero, r.game.rng)
	if got := r.Hero.factor(&r.Enemy.Fighter); got != plain*aloftHits {
		t.Errorf("aloft %v, want %v", got, plain*aloftHits)
	}
	strike(r, shoes, false)
	if r.Hero.Deeds.Aloft != 1 {
		t.Error("the hit does not count")
	}
}

func TestEmptyDrawersStayEmpty(t *testing.T) {
	r := started(beforeTheDrawer(), lowestDrawer)
	e := &r.Enemy
	if e.Size() != DrawerSizes || !e.Drawers() {
		t.Fatalf("size %d", e.Size())
	}
	e.charging = 1
	e.Bar.start(e.Chains[1].Next(), time.Second)
	if !e.interrupted() || !e.Chains[1].Empty || e.CanPress(1) || e.Size() != DrawerSizes-1 {
		t.Error("the drawer is not empty")
	}
	e.charging = 0
	e.steady = 0
	e.Bar.start(e.Chains[0].Next(), time.Second)
	if e.interrupted(); e.Chains[0].Empty {
		t.Error("the small move is no drawer")
	}
}

// Whoever was perfect last laughs along.
func TestTheLaughterOfATown(t *testing.T) {
	r := started(beforeTheDrawer(), lowestDrawer)
	strike(r, shoes, true)
	r.Enemy.land(3, &r.Hero, false)
	if r.Hero.Has(Rage) != 3 || r.Enemy.Has(Rage) != 0 {
		t.Errorf("%d for the hero, %d for him", r.Hero.Has(Rage), r.Enemy.Has(Rage))
	}
	strike(r, shoes, false)
	r.Enemy.land(3, &r.Hero, false)
	if r.Enemy.Has(Rage) != 3 {
		t.Error("he does not laugh")
	}
}

// She comes back in the middle of the fight, and nothing else changes.
func TestSheComesBack(t *testing.T) {
	g := beforeTheDrawer()
	r := started(g, lowestDrawer)
	if r.Hero.Duo || len(r.Ring.Team) != len(Helpers) {
		t.Fatal("she is there from the start, or a helper is missing")
	}
	r.Hero.press(1, &r.Enemy.Fighter)
	r.Hero.Bar.Charged = 100 * time.Millisecond
	r.Enemy.HP = r.Enemy.MaxHP * comesBackAt / 100
	bar, energy, clock := r.Hero.Bar, r.Hero.Energy, r.Time
	r.rescue()
	if !r.Speaking() || !r.Hero.Duo || r.Ring != nil {
		t.Fatalf("speaking %v, duo %v", r.Speaking(), r.Hero.Duo)
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, frame)
	if r.Speaking() {
		t.Fatal("she says more")
	}
	for range int(reunionLasts/frame) - 2 {
		g.Update(Input{Key: KeyL}, frame)
	}
	if r.Hero.Bar != bar || r.Hero.Energy != energy || r.Time != clock {
		t.Errorf("a press got through: %+v, was %+v", r.Hero.Bar, bar)
	}
	if r.Enemy.Dozes != dozeLasts {
		t.Errorf("the foe has only %v left", r.Enemy.Dozes)
	}
	again := started(g, lowestDrawer)
	again.Enemy.HP = 1
	again.rescue()
	if again.Speaking() || !again.Shake.Twice {
		t.Error("the second time there are only the fists")
	}
}

// home plays from the last hit to the end of the saga.
func TestTheEndOfTheSaga(t *testing.T) {
	store := &memStore{}
	g := beforeTheDrawer()
	g.options.Store = store
	p := &g.Profile
	r := started(g, lowestDrawer)
	r.Returned, r.Enemy.HP = true, r.Enemy.floor
	wait(g, 2*frame)
	if !r.won() || !r.Enemy.Alive() || !p.Gone() {
		t.Fatalf("won %v, he stands %v", r.won(), r.Enemy.Alive())
	}
	g = NewGame(Options{Store: store}) // closed in the middle of it
	p = &g.Profile
	through(t, g, false)
	f, ok := g.Screen.(*Form)
	if !ok {
		t.Fatalf("no form but %T", g.Screen)
	}
	g.Update(Input{Back: true}, frame)
	for _, want := range []string{textAlwaysSo, textLeaveEmpty} {
		wait(g, slideAfter+frame)
		tap(t, g, FormBoxes[1])
		tap(t, g, textHandIn)
		if g.Screen != Screen(f) || f.Line != want || slices.Contains(f.Ticked[:], true) {
			t.Fatalf("%q, ticked %v", f.Line, f.Ticked)
		}
	}
	wait(g, slideAfter+frame)
	tap(t, g, textHandIn)
	keys := through(t, g, false)
	if !p.Duo() || !p.Returned() || !slices.Contains(keys, "same_side") {
		t.Errorf("she is back: %v, seen %v", p.Duo(), keys)
	}
	if p.Aim() != textMillAim {
		t.Errorf("%q", p.Aim())
	}
	g.showMap("")
	if at(t, g) != "landing" { // the ship flies home
		t.Errorf("it goes on at %q", at(t, g))
	}
	for _, step := range homeSteps {
		g.showMap(step.Spot)
		if at(t, g) != step.Spot {
			t.Fatalf("%q instead of %q", at(t, g), step.Spot)
		}
		tap(t, g, step.Label)
		if len(through(t, g, false)) == 0 {
			t.Errorf("nothing happens at %s", step.Spot)
		}
	}
	if p.home() != nil || p.next(&Worlds[0]) != nil || !p.shake().Twice || p.shake().Alone {
		t.Error("the way home has no end")
	}
	r = started(g, lowestDrawer) // nobody has to fill in the form again
	r.Returned, r.Enemy.HP = true, r.Enemy.floor
	wait(g, 2*frame)
	if !r.won() || g.Screen != Screen(r) {
		t.Errorf("%T after the second victory", g.Screen)
	}
}

// What she says about her bowl and the window goes by what the player did.
func TestSmallThingsAreRemembered(t *testing.T) {
	p := Profile{}
	last := func() string { s := p.nothingOwed().Slides; return s[len(s)-1].Lines[0] }
	if last() != textBowlKept {
		t.Errorf("%q", last())
	}
	p.Seen = []string{soupKey}
	if last() != textBowlWarm {
		t.Errorf("%q", last())
	}
	lines := func() []string {
		s := p.feast().Slides
		return s[slices.IndexFunc(s, func(s Slide) bool { return s.Key == "recipe" })].Lines
	}
	if len(lines()) != 2 {
		t.Errorf("%q without an answer", lines())
	}
	p.Answers = []string{answer("window", PartnerName)}
	if l := lines(); len(l) != 3 || !strings.HasPrefix(l[2], PartnerName) {
		t.Errorf("%q", l)
	}
}

func TestTheDropFindsTheBox(t *testing.T) {
	g := inTheDepot()
	sea := depotAreas[2]
	sea.Opening = Scene{}
	g.Profile.Seen = append(g.Profile.Seen, unmasking.Key, partners.Key)
	g.enter(sea)
	s, ok := g.Screen.(*BoxSearch)
	if !ok {
		t.Fatalf("%T", g.Screen)
	}
	s.open(0)
	if s.Line != textPullsRight || s.Found {
		t.Errorf("%q", s.Line)
	}
	s.open(searchBoxes - 1)
	if s.Line != textPullsLeft {
		t.Errorf("%q", s.Line)
	}
	s.open(s.right)
	wait(g, continueAfter+frame)
	tap(t, g, textContinue)
	r, ok := g.Screen.(*Run)
	if !ok || !r.Shake.Alone || !r.Shake.Helped {
		t.Fatalf("%T", g.Screen)
	}
	g.enter(sea)
	if r, ok := g.Screen.(*Run); !ok || r.Shake.Helped {
		t.Error("it is to be found twice, or the helper shakes hands again")
	}
}

// After a lost run whoever stood at the ring looks after him, each of them once.
func TestHelpersAtHome(t *testing.T) {
	g := inTheDepot()
	p := &g.Profile
	lose := func() Slide {
		r := started(g, depotAreas[0])
		r.Hero.HP = 0
		wait(g, 2*frame)
		return p.evening()
	}
	if s := lose(); s.Lines[0] != Helpers[0].Lost {
		t.Errorf("%q", s.Lines)
	}
	if s := lose(); s.Key != lightLeftOn.Key {
		t.Errorf("%q", s.Lines)
	}
	if s := lose(); s.Key != emptyBunk.Key {
		t.Errorf("%q after three", s.Lines)
	}
}
