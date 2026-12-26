package core

import (
	"slices"
	"testing"
	"time"
)

// beforeTheHill is a player who is done with everything up to the bay.
func beforeTheHill() *Game {
	g := atMarrowBay()
	p := &g.Profile
	for _, a := range bay.places() {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	for _, s := range p.untold(p.visits()) {
		p.Seen = append(p.Seen, s.Key)
	}
	p.Seen = append(p.Seen, bay.Ending.Key)
	p.Rank = picnicAreas[0].Rank
	return g
}

// onTheHill is a player who has seen who lives there now.
func onTheHill() *Game {
	g := beforeTheHill()
	g.Profile.Seen = append(g.Profile.Seen, picnicArrival.Key)
	return g
}

// afterTheHill is a player whose old king has a home again.
func afterTheHill() *Game {
	g := onTheHill()
	p := &g.Profile
	p.Challenges = append(p.Challenges, "picnic/"+bossKey)
	p.Seen = append(p.Seen, picnicHome.Key)
	p.boast(&picnicAreas[0])
	return g
}

// TestAnActLeadsBack: the world stays done, and nobody knows of the area too early.
func TestAnActLeadsBack(t *testing.T) {
	hill := areaByID("picnic")
	early := atMarrowBay()
	if p := &early.Profile; p.sequel() != nil || p.reached(hill) || p.MayEnter(hill) || !p.won(&rounds) || p.Aim() == sequels[0].Aim {
		t.Errorf("the story is ahead of itself: aim %q", p.Aim())
	}
	if needs := early.Profile.Needs(hill); needs != TextMoreToCome {
		t.Errorf("before its time the place says %q", needs)
	}

	g := beforeTheHill()
	p := &g.Profile
	if p.Rank--; p.home() != nil {
		t.Error("it begins without the rank")
	}
	p.Rank++
	step := p.home()
	if step == nil || step.To != "picnic" || p.Aim() != sequels[0].Aim || p.MayEnter(hill) {
		t.Fatalf("step %+v, aim %q", step, p.Aim())
	}
	p.Seen = append(p.Seen, picnicArrival.Key)
	if p.home() != nil || !p.MayEnter(hill) || p.Here().ID != rounds.ID || p.goal().ID != "picnic" {
		t.Errorf("after the arrival: step %+v, here %s, to %s", p.home(), p.Here().ID, p.goal().ID)
	}
	if !p.won(&rounds) || !p.won(&bay) || !p.Arrived(&bay) {
		t.Error("the act takes something back")
	}
	p.Challenges = append(p.Challenges, "picnic/"+bossKey)
	if p.Aim() == sequels[0].Aim {
		t.Error("the aim stays")
	}
}

// TestTheKingLifts: the longer the hero waits, the heavier what comes down on him.
func TestTheKingLifts(t *testing.T) {
	blow := Move{Time: time.Second, Energy: -4, Big: true, Effects: []Effect{{Do: doDamage, Amount: 1}}}
	jab := Move{Time: time.Second, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 1}}}
	kick := Move{Energy: -2, Effects: []Effect{{Do: doInterrupt}}}
	for _, c := range []struct {
		name string
		move Move
		at   float32
		load Load
		fell bool
	}{
		{"an early kick", kick, 0.2, Biscuit, true},
		{"a kick", kick, 0.5, JamJar, true},
		{"a big move", blow, 0.9, Basket, true},
		{"a jab", jab, 0.9, Basket, false},
	} {
		r := started(onTheHill(), picnicAreas[0])
		e := &r.Enemy
		e.MaxHP, e.HP, r.Hero.Energy = 9999, 9999, 9
		striker(r, c.move)
		loads(e, "ant_lift", 4500*time.Millisecond)
		e.Bar.Charged = time.Duration(float64(e.Bar.Time) * float64(c.at))
		if load, fell := e.Carries(); load != c.load || fell {
			t.Errorf("%s: he holds %v, fell %v", c.name, load, fell)
		}
		strike(r, 0, false)
		left := e.HP
		wait(r.game, 2*frame)
		load, fell := e.Carries()
		if fell != c.fell || load != c.load {
			t.Errorf("%s: %v fell: %v", c.name, load, fell)
		}
		if lost := left - e.HP; c.fell && lost < dropHurts[c.load] || !c.fell && lost >= dropHurts[Basket] {
			t.Errorf("%s: it took %d HP", c.name, lost)
		}
		if want := one(c.fell && c.load == Basket); r.Hero.Deeds.Baskets != want {
			t.Errorf("%s: %d baskets", c.name, r.Hero.Deeds.Baskets)
		}
	}
}

func TestBelowHalfHeStartsHigher(t *testing.T) {
	r := started(onTheHill(), picnicAreas[0])
	e := &r.Enemy
	e.HP = e.MaxHP / 3
	loads(e, "ant_lift", 4500*time.Millisecond)
	e.lift(false, &r.Hero)
	if got := e.Bar.Progress(); got < 0.33 || got > 0.34 {
		t.Errorf("he begins at %.2f", got)
	}
	e.Bar.Charged = 0 // something pushed him back, that stays
	if e.lift(false, &r.Hero); e.Bar.Charged != 0 {
		t.Error("he takes the help twice in one move")
	}
}

func TestTheAntsSellOneANight(t *testing.T) {
	g := afterTheHill()
	p := &g.Profile
	p.Gold = 2500
	g.showMap("picnic")
	tap(t, g, TextAnts)
	a := g.Screen.(*Neighbors)
	reachable(t, "ants", a.ButtonList)
	had := p.Crumbs
	tap(t, g, TextForSale)
	tap(t, g, TextForSale)
	if p.Crumbs != had+1 || p.Gold != 2500-CrumbPrice {
		t.Errorf("%d crumbs more, %d gold left", p.Crumbs-had, p.Gold)
	}
	if note, _ := g.Note(); note != textOneANight {
		t.Errorf("the second one: %q", note)
	}
	p.Day = Day{}
	a.layout()
	tap(t, g, TextForSale)
	p.Day = Day{}
	a.layout()
	if tap(t, g, TextForSale); p.Crumbs != had+2 {
		t.Error("they give one away")
	}
	tap(t, g, textBack)
	if m, ok := g.Screen.(*Map); !ok || m.Spot().Key != "picnic" {
		t.Errorf("back leads to %T", g.Screen)
	}
}

func TestTheKingPays(t *testing.T) {
	g := afterTheHill()
	p := &g.Profile
	g.showNeighbors("picnic", func() {})
	a := g.Screen.(*Neighbors)
	if a.Errand == nil || a.Errand.Quest().Key != "halfhill" || a.Errand.Done() {
		t.Fatalf("he asks for %+v", a.Errand)
	}
	gold := p.Gold
	if a.answer(); p.Gold != gold {
		t.Fatal("he pays too early")
	}
	p.Host = map[string]int{"halfhill": 14}
	a.layout()
	a.answer()
	if p.Gold != gold+360 || !a.Talk.Speaking() || p.hosts(&rounds) != nil {
		t.Errorf("%d gold, thanks %v", p.Gold-gold, a.Talk.Lines)
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
	if a.Talk.Speaking() || len(a.Buttons) != 2 {
		t.Errorf("%d buttons are left", len(a.Buttons))
	}
}

func TestPicnicLinesFit(t *testing.T) {
	for _, s := range []Scene{picnicArrival, picnicHome} {
		for _, slide := range s.Slides {
			for _, l := range slide.Lines {
				if len(l) > 53 {
					t.Errorf("%s: %q has %d characters", slide.Key, l, len(l))
				}
			}
		}
	}
	p := &afterTheHill().Profile
	if !slices.ContainsFunc(p.guideLater(), func(e Entry) bool { return e.Key == guideRarity.Key }) {
		t.Error("the guide says nothing about the tiers")
	}
}
