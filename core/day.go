package core

import (
	"fmt"
	"slices"
	"strings"
)

// Day is how far the day of the heroes is. It passes with their trips, never with the
// clock on the wall: after TripsPerDay of them, or after a lost one, they are back on the
// ship for the night.
type Day struct {
	Trips int `json:"trips,omitempty"`  // finished since the morning, given up ones do not count
	Spent int `json:"spent,omitempty"`  // supplies that they took
	Sold  int `json:"crumbs,omitempty"` // Star Crumbs that the ants had for this day
}

// Over reports whether it is evening.
func (d Day) Over() bool { return d.Trips >= TripsPerDay }

// lineOfDay is what somebody on board says in the evening or in the morning. Nobody talks
// about the fights.
type lineOfDay struct {
	Key     string // saved: never rename it
	World   string // it belongs to that one, empty if it fits anywhere
	Lines   []string
	When    func(p *Profile) bool // nil if it always fits
	Picture string                // empty for the usual one of the world
	Averse  bool                  // for the time of the quarrel, when no other one fits
	Button  string                // what ends the evening if there is something else to do, see Slide.Button
	Other   string                // that something, and only once
	Reply   []string              // what is said about it
	Soon    bool                  // it does not wait until the day is over, the first trip there is enough
}

// evening is what to see before the night.
func (p *Profile) evening() Slide {
	if p.Astray() {
		if p.LostInARow > 0 {
			return twoSpoons
		}
		return lightLeftOn
	}
	if p.Gone() {
		if p.LostInARow == lostInARow && p.saw(depotArrival) {
			return emptyBunk
		}
		if s, ok := p.helperAtHome(); ok {
			return s
		}
		return lightLeftOn
	}
	w := p.Here()
	if p.LostInARow == lostInARow && !p.shake().Averse {
		blanket := w.Blanket
		if w == &Worlds[0] && p.Duo() {
			blanket = halfABlanket
		}
		if p.Shipless() {
			blanket.Key = p.awayFromHome()
		}
		if p.Locked() {
			blanket.Key = w.Table
		}
		return blanket
	}
	e := p.lineOf(evenings)
	picture := e.Picture
	switch {
	case p.Shipless(): // also instead of the pictures of the galley
		picture = p.awayFromHome()
	case p.Locked(): // nor those then
		picture = w.Table
	case picture != "":
	case e.Averse:
		picture = quarrel.Key
	case w == &Worlds[0] && p.Duo(), p.has(doorOpens) && w.ID == "oldsun" && e.among():
		picture = "together"
	default:
		picture = w.Table
		if p.Aboard() {
			picture = p.byTheStove()
		}
	}
	return p.atTheSmallDoor(Slide{Key: picture, Lines: e.Lines, Button: e.Button, Other: e.Other, Reply: e.Reply})
}

// lineOf picks the first line that fits and that nobody has heard, those of the world
// before those that fit anywhere. Once all were told they come again.
func (p *Profile) lineOf(all []lineOfDay) *lineOfDay {
	averse, here := p.shake().Averse, p.Here().ID
	var fit []*lineOfDay
	for _, world := range [...]string{here, ""} {
		for i := range all {
			if l := &all[i]; l.World == world && l.Averse == averse && !(p.Astray() && l.names(PartnerName)) && (l.When == nil || l.When(p)) {
				fit = append(fit, l)
			}
		}
	}
	without := func(drop func(*lineOfDay) bool) { // unless nothing would be left to say
		if rest := slices.DeleteFunc(slices.Clone(fit), drop); len(rest) > 0 {
			fit = rest
		}
	}
	if p.Shipless() { // the ship says nothing from so far away
		without(func(l *lineOfDay) bool { return l.names("Ship:") })
	}
	if p.Locked() { // nobody else is there
		without(func(l *lineOfDay) bool { return l.World == "" && !l.among() })
	}
	if p.lent() {
		without(func(l *lineOfDay) bool { return l.names("Baron Magpie") })
	}
	i := slices.IndexFunc(fit, func(l *lineOfDay) bool { return !slices.Contains(p.Evenings, l.Key) })
	if i < 0 {
		i = 0
		p.Evenings = slices.DeleteFunc(p.Evenings, func(key string) bool {
			return slices.ContainsFunc(fit, func(l *lineOfDay) bool { return l.Key == key })
		})
	}
	p.Evenings = append(p.Evenings, fit[i].Key)
	return fit[i]
}

// nightfall lets the heroes sleep if the day is over. In the morning there are some
// supplies, up to half of what the day took, so that nobody can earn anything by losing.
func (g *Game) nightfall(then func()) {
	p := &g.Profile
	if !p.Day.Over() && !p.early() {
		then()
		return
	}
	if raid := g.raided(); raid != nil && p.occasion() == nil {
		g.showRaid(raid, false, func() { g.sleep(then) })
		return
	}
	g.sleep(then)
}

// sleep shows the evening and the morning after it.
func (g *Game) sleep(then func()) {
	p := &g.Profile
	found := 1 + g.rng.IntN(p.Day.Spent/2+1)
	basket := textFoundSupply
	if found > 1 {
		basket = fmt.Sprintf(textFoundSupplies, found)
	}
	special := p.occasion()
	var evening []Slide
	if special == nil {
		evening = []Slide{p.evening()}
	}
	morning := p.lineOf(mornings)
	table := "basket"
	if p.Together() { // by now there are curtains
		table = "basket_two"
	}
	if p.Locked() { // the basket stands on board
		table = p.Here().Table
	}
	p.Supplies += found
	p.Day = Day{}
	lines := append(append(slices.Clone(morning.Lines), basket), g.newQuests()...)
	g.save()
	night := func() {
		g.showStory(append(evening, Slide{Key: table, Lines: lines}), func() { g.tellOnce(p.wakes(), then) })
	}
	if special != nil {
		g.tellOnce([]Scene{*special}, night)
		return
	}
	night()
}

// occasion is the scene that takes the place of this evening, nil if it is one like all others.
func (p *Profile) occasion() *Scene {
	for i := range caseVisits {
		s := &caseVisits[i]
		if a := sequelTo(s.After); s.Evening && p.beaten(s.After) && (s.When == nil || s.When(p)) && !p.saw(*s) && (a == nil || !p.ends(a)) && p.Together() {
			return s
		}
	}
	return nil
}

// early reports whether something is to be said that cannot wait for the end of the day.
func (p *Profile) early() bool {
	here := p.Here().ID
	return p.Day.Trips > 0 && (p.occasion() != nil || p.Locked() && !p.near(p.Board.Area) || slices.ContainsFunc(evenings, func(l lineOfDay) bool {
		return l.Soon && (l.When == nil || l.When(p)) && l.World == here && !slices.Contains(p.Evenings, l.Key)
	}))
}

// wakes are the scenes that begin with a morning.
func (p *Profile) wakes() []Scene {
	if p.saw(shelfHome) {
		return []Scene{secondShip}
	}
	return nil
}

// names reports whether somebody says something there or is spoken of.
func (l *lineOfDay) names(who string) bool {
	return slices.ContainsFunc(l.Lines, func(line string) bool { return strings.Contains(line, who) })
}

// ended counts a run that was won or lost.
func (p *Profile) ended(won bool) {
	if p.Day.Trips++; won {
		p.LostInARow = 0
		return
	}
	p.Defeats++
	p.LostInARow++
	p.Day.Trips = max(p.Day.Trips, TripsPerDay) // home, and to bed
}

// Stove are the pictures of the galley with somebody asleep in the only warm place.
var Stove = [...]string{"stove_smith", "stove_trader", "stove_anvil", "stove_dog"}

// byTheStove is the one with whoever the player gave that place to, until the dog comes.
func (p *Profile) byTheStove() string {
	switch who := p.Answered(warmPlace); {
	case p.beaten("halfopen"):
		return Stove[3]
	case who == "trader":
		return Stove[1]
	case who == "the anvil":
		return Stove[2]
	}
	return Stove[0]
}
