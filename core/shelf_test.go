package core

import (
	"slices"
	"strings"
	"testing"
	"time"
)

// afterYesterday is a player who has come home from the second saga.
func afterYesterday() *Game {
	g := NewGame(Options{Store: &memStore{}})
	p := &g.Profile
	for i := range Worlds {
		w := &Worlds[i]
		if slices.ContainsFunc(acts, func(a Act) bool { return a.World.ID == w.ID }) {
			break // everything from there on comes later
		}
		p.Seen = append(p.Seen, w.Arrival.Key, w.Ending.Key)
		for _, a := range w.places() {
			if a.ID != "shelf" {
				p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
			}
		}
		for _, q := range w.Host {
			if q.Area != "shelf" {
				p.Told = append(p.Told, q.Key)
			}
		}
	}
	for _, s := range slices.Concat(p.visits(), []Scene{ending, unmasking, partners}) {
		later := func(a Act) bool {
			return slices.ContainsFunc(a.Visits, func(v Scene) bool { return v.Key == s.Key })
		}
		if !slices.ContainsFunc(acts, later) {
			p.Seen = append(p.Seen, s.Key)
		}
	}
	for i := range homeSteps {
		p.Seen = append(p.Seen, homeSteps[i].Scene(p).Key)
	}
	for _, s := range sequels {
		if s.Area == "shelf" {
			break
		}
		p.Seen = append(p.Seen, s.Scene.Key, s.Home.Key)
	}
	p.Seen = append(p.Seen, owedKey, hailsKey(shelfAreas[0]), wordsKey(shelfAreas[0]), pullKey, holdKey)
	p.Rank, p.Supplies, p.Loadout = shelfAreas[0].Rank, 99, defaultLoadout
	return g
}

// outAtSea is the same after the arrival.
func outAtSea() *Game {
	g := afterYesterday()
	g.Profile.Seen = append(g.Profile.Seen, shelfArrival.Key)
	return g
}

// onTheShelf starts the fight with the boss, or with a common foe.
func onTheShelf(boss bool) *Run {
	g := outAtSea()
	a := shelfAreas[0]
	a.Midway, a.Words = Midway{}, nil
	if boss {
		a.Stages = 1
	}
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake = Shake{}
	r.Hero.HP, r.Hero.MaxHP, r.Hero.Traits = 9999, 9999, nil
	return r
}

func TestTheWayToTheShelf(t *testing.T) {
	g := afterYesterday()
	p := &g.Profile
	low := worldByID("low")
	shown := func(key string) bool {
		return slices.ContainsFunc(p.spots(low), func(s *Spot) bool { return s.Key == key })
	}
	if shown("shelf") || shown("dryring") || shown("seagrass") {
		t.Error("the map shows something of it too early")
	}
	if step := p.home(); step == nil || step.Spot != "lowshore" || p.Aim() != "Follow the lantern out to sea" || p.MayEnter(shelfAreas[0]) {
		t.Fatalf("step %+v, aim %q", step, p.Aim())
	}
	if p.Astray() || !p.Together() {
		t.Error("she is gone before anybody noticed")
	}
	p.Seen = append(p.Seen, shelfArrival.Key)
	if !shown("shelf") || !shown("dryring") || !shown("seagrass") || !p.MayEnter(shelfAreas[0]) || p.next(low) == nil || p.next(low).Key != "shelf" {
		t.Error("the map does not lead there")
	}
	if p.Aim() != "Find the boat" || p.wishIn("shelf") != nil || !p.Astray() || p.Together() || !p.Duo() {
		t.Errorf("aim %q, wish %v", p.Aim(), p.wishIn("shelf"))
	}
	p.Seen = append(p.Seen, shelfFound.Key)
	if p.Aim() != "Bring Riva home for breakfast" || p.wishIn("shelf") == nil || p.Astray() {
		t.Errorf("found, but aim %q, wish %v", p.Aim(), p.wishIn("shelf"))
	}
	p.Challenges = append(p.Challenges, "shelf/"+bossKey)
	if s := p.sequel(); s == nil || !p.ends(s) || p.past("shelf") {
		t.Error("the end waits for somebody")
	}
	p.Seen = append(p.Seen, shelfHome.Key)
	if p.Aim() != "Look at the other ship" && !strings.HasPrefix(p.Aim(), "Rank ") || !p.past("shelf") {
		t.Errorf("at the end the aim is %q", p.Aim())
	}
}

// The first run goes on after the scene in its middle as it was, and nobody has to look
// for her twice.
func TestSheIsFoundInTheMiddleOfTheRun(t *testing.T) {
	g := outAtSea()
	p := &g.Profile
	g.startRun(shelfAreas[0])
	r := g.Screen.(*Run)
	if r.Hero.Duo || !r.Hero.Strange || r.Shake.Lasts != 0 && !r.Shake.Alone {
		t.Errorf("she is there: %+v", r.Shake)
	}
	r.Stage, r.Hero.HP, r.Hero.Energy = r.Area.Midway.After, 41, 3
	left := r.Pull.Next
	r.next()
	s, ok := g.Screen.(*Story)
	if !ok || r.Stage != r.Area.Midway.After {
		t.Fatalf("%T on stage %d", g.Screen, r.Stage)
	}
	for g.Screen == Screen(s) {
		wait(g, slideAfter+frame)
		slide := s.Slide()
		for i, look := range slide.Looks { // each as often as one likes
			g.Update(Input{Tap: middle(s.Buttons[i].Area)}, 0)
			if g.Screen != Screen(s) || s.Slide().Lines[0] != look.Line {
				t.Fatalf("%s says %q", look.Label, s.Slide().Lines)
			}
			if !reachesAll(s.ButtonList) {
				t.Error("the d-pad does not lead to every shell")
			}
		}
		g.Update(Input{Back: slide.Button == "" || slide.Looks != nil, Confirm: slide.Button != "" && slide.Looks == nil}, 0)
	}
	if g.Screen != Screen(r) || r.Stage != r.Area.Midway.After+1 || r.Hero.HP != 41 || r.Hero.Energy != 3 || r.Pull.Next != left {
		t.Fatalf("%T, stage %d, %d HP, %d energy, pull in %v", g.Screen, r.Stage, r.Hero.HP, r.Hero.Energy, r.Pull.Next)
	}
	if !r.Hero.Duo || r.Hero.Strange || p.Astray() {
		t.Error("she is still away")
	}
	g.Profile.Seen = slices.DeleteFunc(p.Seen, func(k string) bool { return k == shelfFound.Key })
	g.startRun(Areas[0])
	if h := g.Screen.(*Run).Hero; h.Duo || h.Watched || h.Strange {
		t.Error("she is seen somewhere else meanwhile")
	}
	p.Seen = append(p.Seen, shelfFound.Key)
	g.startRun(shelfAreas[0]) // that one was lost
	if r = g.Screen.(*Run); !r.Hero.Duo || r.Hero.Strange {
		t.Error("she is lost again")
	}
	if r.Stage = r.Area.Midway.After; r.meets() {
		t.Error("the scene comes twice")
	}
}

func reachesAll(l ButtonList) bool {
	for _, b := range l.Buttons {
		if b.Area.H < 72 || b.Area.W < 72 {
			return false
		}
	}
	return len(l.Buttons) > 1
}

func TestThePullTakesWhoeverDoesNotHoldOn(t *testing.T) {
	r := onTheShelf(false)
	p, hero, foe := r.Pull, &r.Hero, &r.Enemy
	if p == nil || r.Tide != nil {
		t.Fatal("the tides are at work, or no pull")
	}
	foe.MaxHP, foe.HP = 9999, 9999
	holdsStill(foe)
	passes(r, pullFirst-grassLies-2*frame)
	if p.Lies() || p.Pulls != 0 {
		t.Error("the grass lies too early")
	}
	passes(r, 4*frame)
	if !p.Lies() {
		t.Error("nothing warns the player")
	}
	passes(r, grassLies)
	if p.Pulls != 1 || hero.Drift == 0 || foe.Drift == 0 || p.Missed {
		t.Fatalf("%+v, hero %v, foe %v", p, hero.Drift, foe.Drift)
	}
	hero.press(0, &foe.Fighter)
	counter := hero.Bar.Counter
	passes(r, pullDrifts/2)
	if hero.Bar.Counter != counter || hero.Bar.Move == nil {
		t.Error("the bar goes on while the hero drifts, or the move is gone")
	}
	passes(r, 3*time.Second)
	if hero.Drift != 0 || hero.Bar.Counter == counter {
		t.Error("the hero drifts for good")
	}
	hero.rest()
	for i := range hero.Chains { // only what comes from her holds
		p.Held = 0
		hero.Energy = MaxEnergy
		hero.land(i, &foe.Fighter, false)
		if (p.Held == pullHolds) != Pieces[i].Hers {
			t.Errorf("%s holds for %v", Pieces[i].Name, p.Held)
		}
	}
	p.Held, p.Next = pullHolds, frame
	r.flow(2 * frame)
	if hero.Drift != 0 || foe.Drift == 0 || !p.Missed || hero.Deeds.Held != 1 {
		t.Errorf("held, but %v, %+v", hero.Drift, p)
	}
	r.Enemy.HP = 0
	left := p.Next
	r.nextStage()
	if r.Pull != p || p.Next != left {
		t.Error("the next foe brings another clock")
	}
}

func TestOnlyTheShelfHasPulls(t *testing.T) {
	for _, a := range Places() {
		g := NewGame(Options{})
		g.startRun(a)
		if r := g.Screen.(*Run); (r.Pull != nil) != (a.ID == "shelf") {
			t.Errorf("%s: %v", a.Place, r.Pull)
		}
	}
}

func TestTheUndertowDressesUp(t *testing.T) {
	r := onTheShelf(true)
	e := &r.Enemy
	h := e.Hem
	if h == nil || e.Chains[tuckMove].Skill.Name != "Tuck In" {
		t.Fatal("she has no hem")
	}
	hit := func(n int) { e.change(Hit{HP: -n}); e.dress(0) }
	hit(9999)
	if h.Wears != Helmet || e.HP != e.MaxHP*costumesAt[0]/100 {
		t.Fatalf("she wears %d at %d HP", h.Wears, e.HP)
	}
	if kept := h.swallow(20); kept != helmetKeeps || h.swallow(20) != 0 {
		t.Errorf("the helmet keeps %d", kept)
	}
	at := e.HP
	hit(9999) // what is too much is lost
	if h.Wearing() || h.Shed != Helmet || e.HP != at {
		t.Errorf("%+v at %d HP", h, e.HP)
	}
	if hit(9999); h.Wears != Beard {
		t.Fatalf("she wears %d", h.Wears)
	}
	at = e.HP
	e.dress(beardEvery + frame)
	if want := at + e.MaxHP*beardHeals/100; e.HP != want {
		t.Errorf("the beard makes %d HP, want %d", e.HP, want)
	}
	hit(9999)
	usual := e.speedAt(nil, false)
	if hit(9999); h.Wears != Plumes || e.speedAt(nil, false) <= usual {
		t.Errorf("she wears %d and is not faster", h.Wears)
	}
	hit(9999)
	if h.empty(e) || e.floor != 0 {
		t.Error("the hem is empty too early")
	}
	hit(e.HP - e.MaxHP/3 + 1)
	r.flow(frame)
	if !e.Empty() || !r.Pull.Last || r.Pull.Next > pullLast {
		t.Fatalf("%+v", r.Pull)
	}
	r.Pull.Next, r.Hero.Drift = frame, 0
	r.flow(2 * frame)
	if r.Hero.Drift != 0 || e.Drift == 0 || h.tuck != 0 || r.Pull.Next > pullLast {
		t.Error("in the end the pull takes only her")
	}
}

func TestTheBigMoveComesAfterThePull(t *testing.T) {
	for _, holds := range []bool{false, true} {
		r := onTheShelf(true)
		e := &r.Enemy
		if holds {
			r.Pull.Held = pullEvery
		}
		for range 60 * 8 {
			if e.charging == tuckMove && e.Bar.Move != nil {
				break
			}
			if e.Bar.Move != nil && r.Pull.Pulls == 0 && e.charging == tuckMove {
				t.Fatal("it comes without a pull")
			}
			r.advance(frame)
		}
		if r.Pull.Pulls != 1 || e.Bar.Move == nil || !e.Bar.Move.Big {
			t.Fatalf("no big move: %+v", r.Pull)
		}
		if got := e.Hem.gentle(tuckMove); (got == tuckGentle) != holds {
			t.Errorf("holding on %v: damage times %v", holds, got)
		}
		e.interrupted()
		if e.Bar.Move != nil {
			t.Error("it can not be interrupted")
		}
	}
}

// Nothing on board shows her while she is out there.
func TestTheDaysWithoutHer(t *testing.T) {
	g := outAtSea()
	p := &g.Profile
	for range 20 {
		p.LostInARow = 0
		evening, morning := sleep(t, g)
		if evening.Key != lightLeftOn.Key || strings.Contains(strings.Join(morning.Lines, ""), PartnerName) || strings.HasSuffix(morning.Key, "_two") {
			t.Fatalf("%+v, %+v", evening, morning)
		}
	}
	p.LostInARow = 1
	if evening, _ := sleep(t, g); !slices.Equal(evening.Lines, twoSpoons.Lines) {
		t.Errorf("after a lost run: %+v", evening)
	}
	for _, a := range []Area{Areas[0], shelfAreas[0]} {
		g.startRun(a)
		r := g.Screen.(*Run)
		if r.Shake.Lasts != 0 && !r.Shake.Alone || r.Hero.Duo {
			t.Errorf("%s: %+v, both %v", a.Place, r.Shake, r.Hero.Duo)
		}
	}
}

func TestBreakfastBringsAPlateAndTheMorningAShip(t *testing.T) {
	g := outAtSea()
	p := &g.Profile
	p.Seen = append(p.Seen, shelfFound.Key)
	p.Challenges = append(p.Challenges, "shelf/"+bossKey)
	if SkillByID("shelf_plate") == nil || p.Owns("shelf_plate") {
		t.Fatal("the plate is there already")
	}
	g.tellOnce([]Scene{shelfHome}, g.goHome)
	s := g.Screen.(*Story)
	for g.Screen == Screen(s) {
		wait(g, slideAfter+3*frame)
		if s.Slide().Choices != nil {
			if s.skip(); g.Screen != Screen(s) {
				t.Fatal("the question can be skipped")
			}
			g.Update(Input{Tap: middle(s.Buttons[2].Area)}, 0)
			if s.Slide().Key != "shelf_her_name_not_yet" {
				t.Errorf("the bowl shows %q", s.Slide().Key)
			}
			continue
		}
		g.Update(Input{Tap: middle(s.Buttons[0].Area)}, 0)
	}
	if !p.Owns("shelf_plate") || p.Answered(bowlName) != "not yet" {
		t.Errorf("plate %v, answer %q", p.Owns("shelf_plate"), p.Answered(bowlName))
	}
	if his, hers := p.Outfits(); his != "hero_sail" || hers != "partner_molted" {
		t.Errorf("they wear %s and %s", his, hers)
	}
	p.Day.Trips = TripsPerDay
	g.nightfall(g.goHome)
	pastStory(t, g)
	if s, ok := g.Screen.(*Story); !ok || s.Slide().Key != secondShip.Key {
		t.Fatalf("%T in the morning", g.Screen)
	}
	pastStory(t, g)
	if p.wakes(); !p.saw(secondShip) {
		t.Error("the morning will come again")
	}
}

func TestGiftsLieInNoTin(t *testing.T) {
	for id, from := range given {
		s := SkillByID(id)
		if s == nil || from == "" || slices.Contains(rareSkills, id) {
			t.Errorf("%s: %v", id, s)
		}
		g := outAtSea()
		for range 60 * ScoutSteps {
			g.scout(areaByID(s.Set))
			if slices.Contains(g.Profile.Pack, id) {
				t.Fatalf("%s lies in a tin", id)
			}
			g.Profile.Pack = nil
		}
	}
}

func TestTheFirstRunBringsATin(t *testing.T) {
	g := outAtSea()
	beat(t, g, slices.IndexFunc(Areas, func(a Area) bool { return a.ID == "shelf" }))
	if len(g.Profile.Pack) == 0 {
		t.Error("no tin")
	}
}

func TestTheDrifterSaysHelloOnce(t *testing.T) {
	g := outAtSea()
	g.Profile.Seen = slices.DeleteFunc(g.Profile.Seen, func(s string) bool { return s == hailsKey(shelfAreas[0]) })
	g.startRun(shelfAreas[0])
	r := g.Screen.(*Run)
	if !r.Speaking() || r.Enemy.Name != "Drifter" {
		t.Fatalf("%s, speaking %v", r.Enemy.Name, r.Speaking())
	}
	r.heard()
	if g.startRun(shelfAreas[0]); g.Screen.(*Run).Speaking() {
		t.Error("it says so again")
	}
}

func TestShelf(t *testing.T) { measure(t, shelfAreas) }
