package core

import (
	"fmt"
	"math"
	"slices"
	"strings"
	"time"
)

// Spot is a place on the map of a world: an area, a town, the ship or a stop on
// the way.
type Spot struct {
	Key   string  // the ID of its area, or a name of its own that also names the picture of a town
	Name  string  // an area has its own
	At    Point   // its middle on the screen
	From  string  // where the road to it begins, if that is not the spot before
	Way   []Point // where that road bends, it is round everywhere
	Lines []string
	News  []Hearsay // what is said in town after something happened, instead of Lines
	Stop  *Stop

	Market bool   // the town has people to go to
	Host   bool   // the one lives here whose quests open the areas of the world
	After  string // the area whose boss has to be beaten before anybody can go there, see Profile.Paced
	Hidden bool   // nobody sees it before the story comes there
	Soon   bool   // nobody can go there before a later version
}

// Hearsay is what people say in a town.
type Hearsay struct {
	After string // the area whose boss was beaten, or allParts of a world
	Lines []string
}

// Stop is a small thing beside the road that can be looked at once.
type Stop struct {
	Before   string   // the area it leads to, it is there once that one is open
	At       Point    // where it lies beside the road
	Touch    Point    // the middle of its button, which has to keep away from its neighbors
	Hint     string   // before anybody looked
	Text     string   // what there is to see
	More     []string // what comes after it, with every further look
	Gold     int
	Supplies int
	Listen   bool                // one has to be quiet there before anything is to be heard
	Later    string              // comes last of all, once the player has been to the area
	When     func(*Profile) bool // instead of that, if it is not nil
	After    string              // it is there only once the boss of this area was beaten, or once this scene was told
	Asks     *Slide              // a question that the first look asks
	Still    string              // a picture of its own, on which all of it is told. One can look at it again
}

// Path leads from one spot to another besides the road, so that nobody has to walk
// through an area that is shut.
type Path struct {
	From, To string
	Way      []Point // where it bends
}

const stopSize = 72

// shipSpot is the key of the ship on every map.
const shipSpot = "ship"

// SpotState is what the map shows of a spot.
type SpotState int

const (
	SpotShut SpotState = iota
	SpotOpen
	SpotFound // its boss was beaten, or somebody had a look
)

// Area is what can be explored at the spot, nil in a town and at the ship.
func (s *Spot) Area() *Area {
	if i := slices.IndexFunc(teachers, func(a Area) bool { return a.ID == s.Key }); i >= 0 {
		return &teachers[i]
	}
	return nil
}

// Title is what the spot is called.
func (s *Spot) Title() string {
	if a := s.Area(); a != nil {
		return a.Place
	}
	return s.Name
}

// Town reports whether people live here.
func (s *Spot) Town() bool { return len(s.Lines) > 0 }

// beaten reports whether the boss of an area was beaten once.
func (p *Profile) beaten(area string) bool {
	return slices.Contains(p.Challenges, area+"/"+bossKey)
}

// Beaten reports whether an area was won once.
func (p *Profile) Beaten(a *Set) bool { return p.beaten(a.ID) }

// Passed reports whether an area was won or a scene was told, by its key.
func (p *Profile) Passed(key string) bool { return p.beaten(key) || p.has(key) }

// Freed counts the areas of a world that were won once, with its finale.
func (p *Profile) Freed(w *World) int {
	n := 0
	for _, a := range w.Areas {
		if p.beaten(a.ID) {
			n++
		}
	}
	if w.Finale.Set != nil && p.beaten(w.Finale.ID) {
		n++
	}
	return n
}

// Homes says for every area of a world, with one bit each, whether it was won once. That is
// for a map that looks different depending on which of them it was.
func (p *Profile) Homes(w *World) int {
	n := 0
	for i, a := range w.Areas {
		if p.beaten(a.ID) {
			n |= 1 << i
		}
	}
	return n
}

// Spot tells what the map shows of a spot.
func (p *Profile) Spot(s *Spot) SpotState {
	switch a := s.Area(); {
	case s.Soon || p.Paced && s.After != "" && !p.beaten(s.After):
		return SpotShut
	case p.Calls(s):
		return SpotOpen
	case s.Stop != nil:
		if slices.Contains(p.Stops, s.Key) {
			return SpotFound
		}
		return SpotOpen
	case a == nil:
		return SpotOpen
	case !p.MayEnter(*a):
		return SpotShut
	case p.beaten(a.ID):
		return SpotFound
	}
	return SpotOpen
}

// spots are those of the world that are there. A stop shows up together with the
// area it leads to.
func (p *Profile) spots(w *World) []*Spot {
	var there []*Spot
	for i := range w.Spots {
		s := &w.Spots[i]
		if key := s.Key; s.Hidden {
			if s.Stop != nil {
				key = s.Stop.Before
			}
			if !p.reached(areaByID(key)) {
				continue
			}
		}
		if s.Stop == nil || p.Spot(w.spot(s.Stop.Before)) != SpotShut && (s.Stop.After == "" || p.beaten(s.Stop.After) || p.has(s.Stop.After)) {
			there = append(there, s)
		}
	}
	return there
}

// next is where the story of a world goes on: the host whom the player has not met yet,
// then the first open area whose boss is unbeaten. If there is none, it is where the
// quest of the host leads, or the hardest area that is open. It is the ship once the
// finale is won and there is another world to fly to, the hardest area as long as that
// world needs a higher rank, and nil if nothing is left.
func (p *Profile) next(w *World) *Spot {
	if step := p.home(); step != nil {
		if s := w.spot(step.Spot); s != nil {
			return s
		}
		return &w.Spots[0]
	}
	if s := p.sequel(); s != nil && s.World == w.ID && p.reached(s.area()) && !p.beaten(s.last()) {
		area, _ := s.next(p)
		return w.spot(area)
	}
	if p.shutAhead(w) != nil || p.shutSequel(w) {
		open := p.areas(w)
		return w.spot(open[len(open)-1].ID)
	}
	if p.won(w) {
		if ahead := p.Ahead(); ahead != nil && (w.follows(ahead) || p.MayFly(ahead)) { // also on the map of an old world
			return &w.Spots[0]
		}
		if w.Finale.Set != nil {
			return nil
		}
	}
	host := w.HostTown()
	if host != nil && !slices.Contains(p.Stops, host.Key) {
		return host
	}
	id, left := "", false
	for _, a := range w.places() {
		if !p.MayEnter(a) {
			continue
		}
		id = a.ID
		if left = !p.beaten(a.ID); left {
			break
		}
	}
	if left {
		return w.spot(id)
	}
	if e := p.hosts(w); e != nil {
		if e.Done() && host != nil {
			return host
		}
		return w.spot(e.Quest().Area)
	}
	if w.Finale.Set == nil { // what follows comes with a later version
		return nil
	}
	return w.spot(id)
}

// HostTown is the town of the one whose quests open the areas, nil if there is none.
func (w *World) HostTown() *Spot {
	if i := slices.IndexFunc(w.Spots, func(s Spot) bool { return s.Host }); i >= 0 {
		return &w.Spots[i]
	}
	return nil
}

// spot is the one with a key, nil if there is none.
func (w *World) spot(key string) *Spot {
	if i := slices.IndexFunc(w.Spots, func(s Spot) bool { return s.Key == key }); i >= 0 {
		return &w.Spots[i]
	}
	return nil
}

// Map shows a world. Choosing a spot sends the hero there and describes it, the
// large button acts. The first buttons are the spots.
type Map struct {
	ButtonList
	World  *World
	Spots  []*Spot
	Focus  int           // the spot that is described
	Next   *Spot         // where the story goes on, nil when it is over
	Quiet  time.Duration // left until something is to be heard at the stop
	Turned int           // how much more there is to see at the stop was looked at
	Road   []Point       // from the first spot to the last one
	game   *Game
	links  []link
	walk   walk
}

// link is a piece of road or a path between two spots.
type link struct {
	from, to string
	way      []Point
}

// walk is the way of the hero from one spot to another.
type walk struct {
	from, to string
	way      []Point // from where the hero turned to where they go
	back     []Point // from there to where they came from
	age      time.Duration
}

// walkTime is how long the hero needs for any way.
const walkTime = 450 * time.Millisecond

// showMap opens the map with a spot. Whenever the story goes on somewhere else
// than before, it is that spot instead, so that nobody has to look for it.
func (g *Game) showMap(key string) {
	m := &Map{World: g.Profile.Here(), game: g}
	for i := range Worlds {
		if Worlds[i].spot(key) != nil {
			m.World = &Worlds[i]
		}
	}
	m.Road, m.links = m.World.links()
	m.Spots = g.Profile.spots(m.World)
	m.Next = g.Profile.next(m.World)
	if m.Next != nil && m.Next.Key != g.next {
		g.next, key = m.Next.Key, m.Next.Key
	}
	m.Focus = max(m.index(key), 0)
	m.Selected = m.Focus
	if m.index(g.at) < 0 {
		g.at = m.Spots[0].Key // a new game starts at the ship
	}
	m.walk = m.rest(g.at)
	m.send()
	m.layout()
	g.Screen = m
	if p := &g.Profile; p.has(behindKey) && !p.has(backSeen) {
		p.Seen = append(p.Seen, backSeen)
		g.tell(textBackDoors)
		g.save()
	}
}

// onward reports whether the story goes on somewhere else in the world of an area than when
// the player looked at its map: the host waits with thanks, or the rank is high enough.
func (g *Game) onward(a Area) bool {
	w := WorldOf(a)
	if g.Profile.HostDone(w) {
		return true
	}
	next := g.Profile.next(w)
	return g.next != "" && next != nil && next.Key != g.next
}

func (m *Map) index(key string) int {
	return slices.IndexFunc(m.Spots, func(s *Spot) bool { return s.Key == key })
}

// Spot is the one that is described.
func (m *Map) Spot() *Spot { return m.Spots[m.Focus] }

const spotSize = 76

func (m *Map) layout() {
	m.Buttons = m.Buttons[:0]
	for i, s := range m.Spots {
		b := Button{
			Label: m.game.Profile.Title(s),
			Area:  Rect{s.At.X - spotSize/2, s.At.Y - spotSize/2, spotSize, spotSize},
			Do:    func() { m.choose(i) },
		}
		if stop := s.Stop; stop != nil { // once it was looked at, the d-pad does not stop there again
			b.Area = Rect{stop.Touch.X - stopSize/2, stop.Touch.Y - stopSize/2, stopSize, stopSize}
			b.Passed = m.game.Profile.Spot(s) == SpotFound
		}
		m.Buttons = append(m.Buttons, b)
	}
	m.Buttons = append(m.Buttons, m.action(),
		Button{Label: textTrophies, Area: Rect{380, 392, 72, 88}, Key: KeyY, Do: func() { m.game.showTrophies(m.World, m.Spot().Key) }},
		Button{Label: textBack, Area: Corner, Do: m.game.showTown},
	)
	key := m.Spot().Key
	beside := Button{Label: textEquipment, Area: Rect{304, 392, 72, 88}, Key: KeyX, Do: func() {
		m.game.showEquipment(0, func() { m.game.showMap(key) })
	}}
	if m.game.Profile.opens(key) {
		beside.Label, beside.Do = neighbors[key], func() { m.visit(key) }
	}
	m.Buttons = append(m.Buttons, beside)
	if chart := func() { m.game.showChart(m.World) }; m.game.Profile.Flies() {
		m.Buttons = append(m.Buttons,
			Button{Label: textChart, Area: worldArea, Key: KeyR, Do: chart},
			Button{Label: textChart, Key: KeyL, Passed: true, Do: chart},
		)
	}
}

// fly leads to a world for the first time.
func (g *Game) fly(w *World) {
	var scenes []Scene
	if w.After == firstLight.ID { // nobody may miss who comes along
		scenes = []Scene{ending, unmasking}
	}
	g.tellOnce(append(scenes, w.Arrival), func() { g.showMap(w.Spots[0].Key) })
}

// Action is the index of the large button.
func (m *Map) Action() int { return len(m.Spots) }

// action is what can be done at the spot.
func (m *Map) action() Button {
	s, g := m.Spot(), m.game
	b := Button{Area: Rect{456, 392, 184, 88}}
	back := func() { g.showMap(s.Key) }
	switch a := s.Area(); {
	case g.Profile.Calls(s):
		step := g.Profile.home()
		if step.To != "" {
			back = func() { g.showMap(step.To) }
		}
		b.Label, b.Do = step.Label, func() { g.tellOnce([]Scene{step.Scene(&g.Profile)}, back) }
	case s.Soon:
		b.Label, b.Disabled, b.Why = textGo, true, TextMoreToCome
	case a == nil && s.Stop == nil && g.Profile.Spot(s) == SpotShut:
		b.Label, b.Disabled, b.Why = textVisit, true, s.Needs()
	case a != nil && sequelTo(a.ID) != nil && g.Profile.Rewards(m.World, s):
		b.Label, b.Do = neighbors[a.ID], func() { m.visit(a.ID) }
	case a != nil:
		b.Label, b.Do = textGo, func() { g.showBriefing(*a) }
		b.Disabled, b.Why = !g.Profile.MayEnter(*a), g.Profile.Needs(*a)
	case s.Stop != nil:
		b.Label, b.Do = textLook, m.look
		b.Disabled, b.Why = s.Stop.Still == "" && g.Profile.Spot(s) == SpotFound && m.Turned >= len(m.more(s)), textLooked
		switch {
		case m.Quiet > 0:
			b.Label, b.Disabled, b.Why = textListen, true, textShh
		case s.Stop.Listen && !b.Disabled && g.Profile.Spot(s) != SpotFound:
			b.Label = textListen
		}
	case s.Market:
		b.Label, b.Do = textVisit, func() { g.showVillage(s, theBoard, back) }
	case s.Host && g.Profile.Locked(): // all three are there
		b.Label, b.Do = textVisit, func() { g.showVillage(village(), theBoard, back) }
	case s.Host:
		b.Label, b.Do = textVisit, func() { g.meet(m.World, back) }
	case s == &m.World.Spots[0] && g.Profile.Flies():
		b.Label, b.Do = textFly, func() { g.showChart(m.World) }
	case s.Town():
		b.Label, b.Do = textVisit, func() { g.showStory([]Slide{{Key: "town_" + s.Key, Lines: g.hears(s)}}, back) }
	default:
		b.Label, b.Do = textView, func() { g.showShip(back) }
	}
	return b
}

// Sight is what is written about the stop that is described: a hint until somebody looks.
func (m *Map) Sight() string {
	s := m.Spot()
	switch {
	case m.game.Profile.Spot(s) != SpotFound:
		return s.Stop.Hint
	case m.Turned > 0:
		return m.more(s)[m.Turned-1]
	case s.Stop.Asks != nil && len(s.Stop.Asks.Choices) > 0:
		return fmt.Sprintf(textSender, s.Stop.Asks.chosen(&m.game.Profile))
	}
	return s.Stop.Text
}

// more is what there is to see at a stop for whoever looks again.
func (m *Map) more(s *Spot) []string {
	p := &m.game.Profile
	when := s.Stop.When
	if when == nil {
		when = told(m.World.spot(s.Stop.Before).Area().Opening.Key)
	}
	if s.Stop.Later != "" && when(p) {
		return append(slices.Clone(s.Stop.More), s.Stop.Later)
	}
	return s.Stop.More
}

// hear pays for listening at the last place that an area asks for.
func (m *Map) hear(s *Spot) {
	g, a := m.game, m.World.spot(s.Stop.Before).Area()
	p := &g.Profile
	for _, c := range a.Challenges {
		if c.Key == a.Instead && !p.Done(*a, c) && c.Goal.reached(&Run{Area: *a, game: g}) {
			p.Challenges = append(p.Challenges, a.ID+"/"+c.Key)
			p.Gold += a.Pays(c.Goal)
			g.tell(fmt.Sprintf(textAllHeard, a.Pays(c.Goal)))
		}
	}
}

// look takes what there is at a stop, after a moment if one has to listen there. Whoever
// looks again sees the next thing.
func (m *Map) look() {
	s, g := m.Spot(), m.game
	p := &g.Profile
	if still := s.Stop.Still; still != "" {
		var slides []Slide
		for _, line := range append([]string{s.Stop.Text}, s.Stop.More...) {
			slides = append(slides, Slide{Key: p.atWindow(still), Lines: []string{line}})
		}
		g.showStory(slides, func() {
			if p.Spot(s) != SpotFound {
				m.find(s)
			}
			g.showMap(s.Key)
		})
		return
	}
	if s.Stop.Asks != nil && p.Spot(s) != SpotFound {
		g.showStory([]Slide{*s.Stop.Asks}, func() {
			m.find(s)
			g.showMap(s.Key)
		})
		return
	}
	if p.Spot(s) == SpotFound {
		m.Turned++
		m.layout()
		return
	}
	if s.Stop.Listen && m.Quiet == 0 {
		m.Quiet = listenTime
		m.layout()
		return
	}
	m.Quiet = 0
	m.find(s)
	m.layout()
}

// find pays for the first look at a stop.
func (m *Map) find(s *Spot) {
	g := m.game
	p := &g.Profile
	p.Stops = append(p.Stops, s.Key)
	p.Gold += s.Stop.Gold
	p.Supplies += s.Stop.Supplies
	switch {
	case s.Stop.Gold > 0:
		g.tell(fmt.Sprintf(textFoundGold, s.Stop.Gold))
	case s.Stop.Supplies > 0:
		g.tell(fmt.Sprintf(textFoundSupplies, s.Stop.Supplies))
	}
	if s.Stop.Listen {
		m.hear(s)
	}
	g.save()
}

// visit leads to those who live in an area, who ask for something or sell it.
func (m *Map) visit(area string) {
	m.game.showNeighbors(area, func() { m.game.showMap(area) })
}

// choose describes a spot, and the hero goes there if it is open. Whoever presses the same one again wants to go there.
func (m *Map) choose(i int) {
	if i == m.Focus {
		m.do(m.Buttons[m.Action()])
		return
	}
	m.focus(i)
}

// Needs says what opens a town that is shut.
func (s *Spot) Needs() string { return fmt.Sprintf(textNeedBoss, areaByID(s.After).Place) }

// opened says which towns the first victory over the boss of an area has opened, nothing
// if there are none.
func (p *Profile) opened(a Area) string {
	var names []string
	for _, s := range WorldOf(a).Spots {
		if p.Paced && s.After == a.ID {
			names = append(names, s.Name)
		}
	}
	switch len(names) {
	case 0:
		return ""
	case 1:
		return fmt.Sprintf(textTownOpen, names[0])
	}
	return fmt.Sprintf(textTownsOpen, strings.Join(names, " and "))
}

// Quiet reports whether nobody fights here: in a town and at the ship.
func (s *Spot) Quiet() bool { return s.Area() == nil && s.Stop == nil && !s.Soon }

// Sign is where the sign of the spot is: beside an area, above a quiet place and above an
// area at the edge of the map.
func (s *Spot) Sign() Rect {
	if s.Quiet() {
		return Rect{s.At.X - 20, s.At.Y - 86, 40, 48}
	}
	if s.At.X+22+48 > 640 { // the screen is that wide
		return Rect{s.At.X - 24, s.At.Y - 90, 48, 48}
	}
	return Rect{s.At.X + 22, s.At.Y - 52, 48, 48}
}

// spotAt is the spot that a tap means: the one whose sign or whose button was
// hit, or else the closest one nearby. It is -1 if there is none.
func (m *Map) spotAt(p Point) int {
	for i, s := range m.Spots {
		if s.Stop == nil && m.game.Profile.Spot(s) != SpotShut && s.Sign().Contains(p) {
			return i
		}
	}
	for i := range m.Spots {
		if m.Buttons[i].Area.Contains(p) {
			return i
		}
	}
	best, least := -1, float32(70)
	for i, s := range m.Spots {
		if way := apart(p, s.At); way < least {
			best, least = i, way
		}
	}
	return best
}

// neighbor is the spot next on the road, if that is where in points to. The
// closest one on the screen could be on another part of the road. It is -1 if
// there is none.
func (m *Map) neighbor(in Input) int {
	if !in.moved() || m.Selected != m.Focus {
		return -1
	}
	for _, step := range [...]int{1, -1} {
		i := m.Focus + step
		for i >= 0 && i < len(m.Spots) && m.Buttons[i].Passed {
			i += step
		}
		if i < 0 || i >= len(m.Spots) {
			continue
		}
		x, y := m.Spots[i].At.X-m.Spot().At.X, m.Spots[i].At.Y-m.Spot().At.Y
		if max(x, -x) >= max(y, -y) {
			if in.Right && x > 0 || in.Left && x < 0 {
				return i
			}
		} else if in.Down && y > 0 || in.Up && y < 0 {
			return i
		}
	}
	return -1
}

func (m *Map) focus(i int) {
	m.Focus, m.Turned, m.Quiet = i, 0, 0
	m.send()
	m.layout()
}

// Update handles one frame: input first, then time passes.
func (m *Map) Update(in Input, dt time.Duration) {
	if in.Back {
		m.game.showTown()
		return
	}
	title := slices.IndexFunc(m.Buttons, func(b Button) bool { return b.Area == worldArea })
	if bar := m.Buttons[m.Action()].Area.Y; in.Tap != nil && in.Tap.Y < bar && !Corner.Contains(*in.Tap) && (title < 0 || !worldArea.Contains(*in.Tap)) {
		if i := m.spotAt(*in.Tap); i >= 0 {
			m.Selected = i
			m.choose(i)
		}
	} else if spots := len(m.Spots); in.Up && m.Selected >= spots && m.Buttons[m.Selected].Area != Corner && m.Selected != title {
		m.Selected = m.Focus // from the bar back to the spot it describes
	} else if i := m.neighbor(in); i >= 0 {
		m.Selected = i
		m.focus(i)
	} else {
		m.press(in)
		if in.moved() && m.Selected < spots && m.Selected != m.Focus {
			m.focus(m.Selected)
		}
	}
	m.walk.age += dt
	if m.Quiet > 0 {
		if m.Quiet = m.Quiet - dt; m.Quiet <= 0 {
			m.Quiet = -1 // it is time
			m.look()
		}
	}
}

// send lets the hero walk to the spot that is described, unless it is shut.
func (m *Map) send() {
	s := m.Spot()
	if m.game.Profile.Spot(s) == SpotShut {
		return
	}
	m.game.at = s.Key
	m.walk = m.route(s.Key)
}

// route is the walk to a spot from where the hero is now: on to where they
// wanted to go or back to where they came from, whichever is shorter.
func (m *Map) route(to string) walk {
	k, _ := m.walk.now()
	if k == len(m.walk.way)-1 {
		m.walk = m.rest(m.walk.to)
		k = 0
	}
	x, y, _, _ := m.Hero()
	now := []Point{{int32(math.Round(float64(x))), int32(math.Round(float64(y)))}}
	rest, back := join(now, m.walk.way[k+1:]), slices.Clone(m.walk.way[:k+1])
	slices.Reverse(back)
	back = join(now, back, m.walk.back)
	ahead, behind := join(rest, m.between(m.walk.to, to)), join(back, m.between(m.walk.from, to))
	if length(behind) < length(ahead) {
		return walk{from: m.walk.to, to: to, way: behind, back: rest}
	}
	return walk{from: m.walk.from, to: to, way: ahead, back: back}
}

// rest is the end of any walk to a spot.
func (m *Map) rest(at string) walk {
	here := []Point{m.World.spot(at).At}
	return walk{from: at, to: at, way: here, back: here}
}

// join puts ways together and leaves out what leads there and back again.
func join(ways ...[]Point) []Point {
	var out []Point
	for _, p := range slices.Concat(ways...) {
		switch n := len(out); {
		case n > 0 && out[n-1] == p:
		case n > 1 && out[n-2] == p:
			out = out[:n-1]
		default:
			out = append(out, p)
		}
	}
	return out
}

func length(way []Point) float32 {
	sum := float32(0)
	for k := range way[1:] {
		sum += apart(way[k], way[k+1])
	}
	return sum
}

// between is the shortest way between two spots that does not lead through a shut
// area. If there is none, it is the shortest of all.
func (m *Map) between(from, to string) []Point {
	if way := m.shortest(from, to, false); way != nil {
		return way
	}
	return m.shortest(from, to, true)
}

func (m *Map) shortest(from, to string, through bool) []Point {
	best := map[string][]Point{from: {m.World.spot(from).At}}
	for open := []string{from}; len(open) > 0; open = open[1:] {
		at := open[0]
		if at != from && !through && m.shut(at) {
			continue
		}
		for _, l := range m.links {
			next, way := l.to, l.way
			switch at {
			case l.from:
			case l.to:
				next, way = l.from, slices.Clone(l.way)
				slices.Reverse(way)
			default:
				continue
			}
			way = join(best[at], way)
			if old, ok := best[next]; !ok || length(way) < length(old) {
				best[next] = way
				open = append(open, next)
			}
		}
	}
	return best[to]
}

func (m *Map) shut(key string) bool {
	return m.game.Profile.Spot(m.World.spot(key)) == SpotShut
}

// Open are the pieces of road that one can walk already. A stop that is not there
// yet leads to a shut area.
func (m *Map) Open() [][]Point {
	closed := func(key string) bool { return m.shut(key) || m.index(key) < 0 }
	var open [][]Point
	for _, l := range m.links {
		if !closed(l.from) && !closed(l.to) {
			open = append(open, l.way)
		}
	}
	return open
}

// bends is how many straight pieces make up the road between two points.
const bends = 8

// curve is a round line through all points (Catmull-Rom).
func curve(through []Point) []Point {
	var line []Point
	at := func(i int) Point { return through[min(max(i, 0), len(through)-1)] }
	for i := range len(through) - 1 {
		a, b, c, d := at(i-1), at(i), at(i+1), at(i+2)
		for k := range bends {
			t := float64(k) / bends
			mix := func(a, b, c, d int32) int32 {
				p, q, r, s := float64(a), float64(b), float64(c), float64(d)
				return int32(math.Round((2*q + (r-p)*t + (2*p-5*q+4*r-s)*t*t + (3*q-p-3*r+s)*t*t*t) / 2))
			}
			line = append(line, Point{mix(a.X, b.X, c.X, d.X), mix(a.Y, b.Y, c.Y, d.Y)})
		}
	}
	return append(line, at(len(through)-1))
}

// road is the line through all spots and the bends between them. Where it begins anew at
// an earlier spot, there is another line behind the first one. stops says where on it the
// spots are, and starts where the way to each of them begins.
func (w *World) road() (road []Point, stops, starts []int) {
	var through []Point // the points of the line that is laid now
	begin := 0
	for i := range w.Spots {
		if from := w.Spots[i].From; from != "" {
			road = append(road, curve(through)...)
			begin, through = len(road), []Point{w.spot(from).At}
			starts = append(starts, begin)
		} else {
			starts = append(starts, -1)
		}
		if w.Spots[i].Stop != nil { // it lies where the road leads anyway
			stops = append(stops, -1)
			continue
		}
		through = append(append(through, w.Spots[i].Way...), w.Spots[i].At)
		stops = append(stops, begin+(len(through)-1)*bends)
	}
	road = append(road, curve(through)...)
	for i := range stops {
		if stops[i] < 0 {
			stops[i] = max(slices.Index(road, w.Spots[i].At), 0)
		}
		if starts[i] < 0 && i > 0 {
			starts[i] = stops[i-1]
		}
	}
	return road, stops, starts
}

// links cuts the road into pieces from spot to spot and adds the paths.
func (w *World) links() (road []Point, links []link) {
	road, stops, starts := w.road()
	for i, s := range w.Spots[1:] {
		from := s.From
		if from == "" {
			from = w.Spots[i].Key
		}
		links = append(links, link{from, s.Key, road[starts[i+1] : stops[i+1]+1]})
	}
	for _, p := range w.Paths {
		through := slices.Concat([]Point{w.spot(p.From).At}, p.Way, []Point{w.spot(p.To).At})
		links = append(links, link{p.From, p.To, curve(through)})
	}
	return road, links
}

func apart(a, b Point) float32 {
	return float32(math.Hypot(float64(b.X-a.X), float64(b.Y-a.Y)))
}

// now is the piece of the way where the hero is, and how much of it is behind
// them.
func (w walk) now() (k int, share float32) {
	if w.age >= walkTime || len(w.way) < 2 {
		return len(w.way) - 1, 0
	}
	gone := length(w.way) * float32(w.age) / float32(walkTime)
	for k = range len(w.way) - 1 {
		long := apart(w.way[k], w.way[k+1])
		if gone < long {
			return k, gone / long
		}
		gone -= long
	}
	return len(w.way) - 1, 0
}

// Hero is where the hero is on the screen, whether they walk, and whether that
// is to the left.
func (m *Map) Hero() (x, y float32, walks, left bool) {
	k, share := m.walk.now()
	a := m.walk.way[k]
	if k == len(m.walk.way)-1 {
		return float32(a.X), float32(a.Y), false, false
	}
	b := m.walk.way[k+1]
	return float32(a.X) + float32(b.X-a.X)*share, float32(a.Y) + float32(b.Y-a.Y)*share, true, b.X < a.X
}
