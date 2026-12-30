package core

import (
	"fmt"
	"math"
	"slices"
	"time"
)

// Region is a page of the star chart, one for every saga.
type Region struct {
	Name    string
	Planets []Planet
	Sites   []Site // in the order of the story
}

// Planet is a ball in the sky. Several worlds can be on the same one.
type Planet struct {
	Key  string // names its picture, empty as long as there is none
	At   Point  // its middle on the screen
	Veil string // names the dark picture it has until somebody was there
}

// Site is where the ship can land.
type Site struct {
	World  string // its ID, empty as long as it comes with a later version
	Planet int    // the index of its planet in the region
	At     Point  // on a planet with several sites, from the middle of it
}

// Where is the world of the site, nil as long as there is none.
func (s *Site) Where() *World {
	if i := slices.IndexFunc(Worlds, func(w World) bool { return w.ID == s.World }); i >= 0 {
		return &Worlds[i]
	}
	return nil
}

// Flies reports whether the ship can leave the first world. Until then nobody knows
// that there are others.
func (p *Profile) Flies() bool { return p.won(&Worlds[0]) || len(p.worlds()) > 1 }

// SiteState is what the star chart shows of a site.
type SiteState int

const (
	SiteDark  SiteState = iota // nobody knows what it is
	SiteShut                   // its name is known, but the rank is missing
	SiteReady                  // the ship can fly there for the first time
	SiteKnown                  // the player has been there
)

// Site tells what the chart shows of a site.
func (p *Profile) Site(s *Site) SiteState {
	w := s.Where()
	switch {
	case w == nil:
		return SiteDark
	case p.Arrived(w):
		return SiteKnown
	case p.Ahead() != w:
		return SiteDark
	case !p.MayFly(w):
		return SiteShut
	}
	return SiteReady
}

// sites are those of a region that the chart shows. Nothing says beforehand that the
// story comes back to a planet.
func (p *Profile) sites(r *Region) []*Site {
	var all []*Site
	for i := range r.Sites {
		s := &r.Sites[i]
		again := slices.ContainsFunc(r.Sites[:i], func(o Site) bool { return o.Planet == s.Planet })
		if !again || p.Site(s) != SiteDark {
			all = append(all, s)
		}
	}
	return all
}

// Bosses is how many bosses of a world were beaten.
func (p *Profile) Bosses(w *World) (have, all int) {
	for _, a := range p.all(w) {
		if all++; p.beaten(a.ID) {
			have++
		}
	}
	return have, all
}

// Chart is the map of the stars. Like on the map of a world, choosing a site sends the
// ship there and describes it, and the large button acts. The first buttons are the sites.
type Chart struct {
	ButtonList
	Region *Region
	Sites  []*Site
	Focus  int // the site that is described
	game   *Game
	from   *World // whose map the player came from
	ship   flight
}

// flight is the way of the ship. It is over once it is as old as flightTime.
type flight struct {
	from, to Point
	age      time.Duration
}

const flightTime = 900 * time.Millisecond

// regionOf is the page with a world.
func regionOf(w *World) *Region {
	i := slices.IndexFunc(Regions, func(r Region) bool {
		return slices.ContainsFunc(r.Sites, func(s Site) bool { return s.World == w.ID })
	})
	return &Regions[max(i, 0)]
}

// showChart opens the star chart. The ship comes from a world, and flies ahead by itself
// if the story goes on in another one.
func (g *Game) showChart(from *World) {
	to := from
	if onward := g.Profile.Onward(); onward != nil {
		to = onward
	}
	c := &Chart{game: g, from: from}
	c.turn(regionOf(to))
	at := c.index(from)
	if at >= 0 {
		c.ship = c.rest(c.Sites[at])
	}
	c.Focus = max(c.index(to), 0)
	c.Selected = c.Focus
	c.send()
	c.layout()
	g.Screen = c
}

// Onward is the world where the story waits for the player, nil if it waits nowhere.
func (p *Profile) Onward() *World {
	if ahead := p.Ahead(); ahead != nil {
		return ahead
	}
	if p.begin() != nil { // it leads back
		return worldByID(p.sequel().World)
	}
	if p.home() != nil {
		return p.Here()
	}
	return nil
}

func (c *Chart) index(w *World) int {
	return slices.IndexFunc(c.Sites, func(s *Site) bool { return s.World == w.ID })
}

// turn opens a page. The ship waits outside on the left until it is sent somewhere.
func (c *Chart) turn(r *Region) {
	c.Region, c.Sites, c.Focus = r, c.game.Profile.sites(r), 0
	c.ship = flight{from: Point{-60, 220}, to: Point{-60, 220}, age: flightTime}
}

// page turns to the next region, or to the one before.
func (c *Chart) page(by int) {
	i := slices.IndexFunc(Regions, func(r Region) bool { return &c.Region.Sites[0] == &r.Sites[0] })
	c.turn(&Regions[(i+by+len(Regions))%len(Regions)])
	if at := c.index(c.from); at >= 0 {
		c.Focus = at
		c.ship = c.rest(c.Sites[at])
	}
	c.Selected = c.Focus
	c.layout()
}

// Site is the one that is described.
func (c *Chart) Site() *Site { return c.Sites[c.Focus] }

// Planet is the one of a site.
func (c *Chart) Planet(s *Site) *Planet { return &c.Region.Planets[s.Planet] }

// Alone reports whether nothing else is shown on the planet of the site.
func (c *Chart) Alone(s *Site) bool {
	n := 0
	for _, o := range c.Sites {
		if o.Planet == s.Planet {
			n++
		}
	}
	return n == 1
}

// At is where a site is on the screen: the middle of its planet as long as it is the only one.
func (c *Chart) At(s *Site) Point {
	at := c.Planet(s).At
	if !c.Alone(s) {
		at.X, at.Y = at.X+s.At.X, at.Y+s.At.Y
	}
	return at
}

// berth is where the ship waits: beside the planet, or above the site if there are more on it.
func (c *Chart) berth(s *Site) Point {
	at := c.At(s)
	if c.Alone(s) {
		return Point{at.X - 52, at.Y + 46}
	}
	return Point{at.X, at.Y - 44}
}

func (c *Chart) rest(s *Site) flight {
	at := c.berth(s)
	return flight{from: at, to: at, age: flightTime}
}

const siteSize = 76

func (c *Chart) layout() {
	g := c.game
	c.Buttons = c.Buttons[:0]
	for i, s := range c.Sites {
		at := c.At(s)
		label := textUnknown
		if g.Profile.Site(s) != SiteDark {
			label = s.Where().Name
		}
		c.Buttons = append(c.Buttons, Button{
			Label: label, Area: Rect{at.X - siteSize/2, at.Y - siteSize/2, siteSize, siteSize}, Do: func() { c.choose(i) },
		})
	}
	c.Buttons = append(c.Buttons, c.action(),
		Button{Label: textEquipment, Area: Rect{380, 392, 72, 88}, Key: KeyX, Do: func() { g.showEquipment(0, func() { g.showChart(c.from) }) }},
		Button{Label: textBack, Area: Corner, Do: c.back},
		Button{Label: textNextRegion, Area: worldArea, Key: KeyR, Do: func() { c.page(1) }},
		Button{Label: textNextRegion, Key: KeyL, Passed: true, Do: func() { c.page(-1) }},
	)
}

// Action is the index of the large button.
func (c *Chart) Action() int { return len(c.Sites) }

func (c *Chart) action() Button {
	s, g := c.Site(), c.game
	b := Button{Label: textLand, Area: Rect{456, 392, 184, 88}}
	w := s.Where()
	if g.Profile.Locked() && w != g.Profile.Here() {
		b.Disabled, b.Why = true, g.Profile.Unreached(s)
		return b
	}
	switch g.Profile.Site(s) {
	case SiteKnown:
		b.Do = func() { g.showWorld(w) }
	case SiteReady:
		b.Do = func() { g.fly(w) }
	default:
		b.Disabled, b.Why = true, g.Profile.Unreached(s)
	}
	return b
}

// Unreached says what it takes to fly to a site.
func (p *Profile) Unreached(s *Site) string {
	w := s.Where()
	switch {
	case w == nil:
		return TextMoreToCome
	case p.Locked():
		return textDoorLocked
	}
	return fmt.Sprintf(textNeedRank, w.Rank)
}

// Before is what else it takes as long as nobody knows the world: the finale of the one
// where the player is. It is empty if there is more in between.
func (p *Profile) Before(s *Site) string {
	w := s.Where()
	if w == nil || p.Site(s) != SiteDark || !p.Here().follows(w) {
		return ""
	}
	if p.Here().Finale.Set == nil {
		return fmt.Sprintf(textAfterWorld, p.Here().Name)
	}
	return fmt.Sprintf(textAfterFinale, p.Here().Name)
}

// back returns to the map that the player came from.
func (c *Chart) back() { c.game.showWorld(c.from) }

// showWorld opens the map of a world where its story goes on.
func (g *Game) showWorld(w *World) {
	key := w.Spots[0].Key
	if w.spot(g.at) != nil {
		key = g.at
	} else if next := g.Profile.next(w); next != nil {
		key = next.Key
	}
	g.showMap(key)
}

// choose describes a site. Whoever presses the same one again wants to land.
func (c *Chart) choose(i int) {
	if i == c.Focus {
		c.do(c.Buttons[c.Action()])
		return
	}
	c.focus(i)
}

func (c *Chart) focus(i int) {
	c.Focus = i
	c.send()
	c.layout()
}

// send lets the ship fly to the site that is described, unless it is shut.
func (c *Chart) send() {
	if s := c.Site(); c.game.Profile.Site(s) >= SiteReady && c.ship.to != c.berth(s) {
		x, y, _, _ := c.Ship()
		c.ship = flight{from: Point{int32(x), int32(y)}, to: c.berth(s)}
	}
}

// siteAt is the site that a tap means, the closest one that is near enough, or -1.
func (c *Chart) siteAt(p Point) int {
	best, least := -1, float32(90)
	for i, s := range c.Sites {
		if way := apart(p, c.At(s)); way < least {
			best, least = i, way
		}
	}
	return best
}

// Update handles one frame: input first, then time passes.
func (c *Chart) Update(in Input, dt time.Duration) {
	if in.Back {
		c.back()
		return
	}
	sites := len(c.Sites)
	if bar := c.Buttons[c.Action()].Area.Y; in.Tap != nil && in.Tap.Y < bar && !Corner.Contains(*in.Tap) && !worldArea.Contains(*in.Tap) {
		if i := c.siteAt(*in.Tap); i >= 0 {
			c.Selected = i
			c.choose(i)
		}
	} else if near := (ButtonList{Buttons: c.Buttons[:sites], Selected: c.Focus}); c.Selected == c.Focus && near.move(in) {
		c.Selected = near.Selected // the other sites before the headline and the bar
		c.focus(c.Selected)
	} else if in.Up && (c.Selected == c.Action() || c.Selected == c.Action()+1) {
		c.Selected = c.Focus // from the bar back to the site it describes
	} else {
		c.press(in)
		if in.moved() && c.Selected < len(c.Sites) && c.Selected != c.Focus {
			c.focus(c.Selected)
		}
	}
	c.ship.age += dt
}

// Ship is where the ship is, whether it flies, and whether that is to the left. It takes
// off slowly, lands slowly and flies in a bow.
func (c *Chart) Ship() (x, y float32, flies, left bool) {
	f := c.ship
	if f.age >= flightTime {
		return float32(f.to.X), float32(f.to.Y), false, false
	}
	t := float64(f.age) / float64(flightTime)
	t = t * t * (3 - 2*t)
	bow := math.Sin(t*math.Pi) * float64(apart(f.from, f.to)) * 0.16
	mix := func(a, b int32) float64 { return float64(a) + float64(b-a)*t }
	return float32(mix(f.from.X, f.to.X)), float32(mix(f.from.Y, f.to.Y) - bow), true, f.to.X < f.from.X
}
