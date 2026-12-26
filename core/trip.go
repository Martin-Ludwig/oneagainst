package core

import (
	"fmt"
	"math/rand/v2"
	"slices"
	"time"
)

// Acres is what stays of the free roam.
type Acres struct {
	Trip   *Trip          `json:"trip,omitempty"`   // the one that is not over yet
	Told   map[string]int `json:"told,omitempty"`   // chapters done of the story of an area, by its set
	Chests int            `json:"chests,omitempty"` // opened
	Misses int            `json:"misses,omitempty"` // chests since the last one with a skill
}

// Trip is one walk over the map from the first gate to the chest, as it is saved. What
// stands where follows from it, see arrange.
type Trip struct {
	Seed    uint64        `json:"seed"`
	Sky     string        `json:"sky"` // the key of its weather
	Jobs    []Job         `json:"jobs"`
	Phase   RoamPhase     `json:"phase"`
	At      Point         `json:"at"`
	HP      int           `json:"hp"`
	Level   int           `json:"level"`
	Beaten  int           `json:"beaten"` // foes
	Groups  [10]int       `json:"groups"` // of foes left in every field of grass
	Done    []Point       `json:"done"`   // places that are used up
	Quiet   int           `json:"quiet"`  // so many steps in the grass until foes come
	Time    time.Duration `json:"time"`
	Finding int           `json:"finding"` // which place has the small surprise
}

// RoamPhase is how far the hero is.
type RoamPhase int

const (
	AtGate RoamPhase = iota
	AtBoard
	OnQuests
	AtLastFoe
	AtChest
)

// Weather is what the player chooses for a trip: one rule for everybody who fights, and
// two skills that only the chest has and that go well with the rule.
type Weather struct {
	Key, Name string
	Text      string
	Longer    []Status // last twice as long
	Skills    []string
}

func weatherOf(key string) *Weather {
	if i := slices.IndexFunc(Weathers, func(w Weather) bool { return w.Key == key }); i >= 0 {
		return &Weathers[i]
	}
	return nil
}

// Weather is that of the trip.
func (t *Trip) Weather() *Weather { return weatherOf(t.Sky) }

// lasts is what the weather makes of the time that a status takes.
func (w *Weather) lasts(s Status, d time.Duration) time.Duration {
	if w != nil && slices.Contains(w.Longer, s) {
		return 2 * d
	}
	return d
}

// Deed is what somebody asks for.
type Deed int

const (
	Beat   Deed = iota // a strong foe
	Halt               // interrupt its big moves so many times, or beat it
	Hunt               // beat so many groups in the grass of the area
	Search             // pick up so many things that lie around
)

// Plea is one part of the story of an area. Every trip tells one.
type Plea struct {
	Who        string // asks for it
	Kind       Deed
	Goal       string
	Thing      string // to search for, a key for its picture
	Need       int
	Foe        EnemyKind
	At         Point // where the foe stands, empty if it is the one who asks
	Ask, After []string
	Return     bool // to who asked, before it is done
}

// place is where the foe of a chapter stands.
func (c *Plea) place(z *RoamZone) Point {
	if c.At == (Point{}) {
		return z.Home
	}
	return c.At
}

// RoamZone is an area of the map in which somebody wants help.
type RoamZone struct {
	Set      string // whose foes live there
	Home     Point  // where the one stands who asks
	Help     string // what changes on this trip once it is done
	Chapters []Plea
}

// JobStep is how far somebody is helped.
type JobStep int

const (
	JobNew JobStep = iota
	JobOpen
	JobBack // only the way back is left
	JobDone
)

// Job is a chapter on a trip.
type Job struct {
	Zone    int     `json:"zone"`
	Chapter int     `json:"chapter"`
	Step    JobStep `json:"step"`
	Have    int     `json:"have,omitempty"`
	Got     []Point `json:"got,omitempty"` // the things picked up
}

func (t *Job) zone() *RoamZone { return &roamZones[t.Zone] }
func (t *Job) chapter() *Plea  { return &t.zone().Chapters[t.Chapter] }

// Text says what to do next.
func (t *Job) Text() string {
	c := t.chapter()
	switch {
	case t.Step == JobNew:
		return fmt.Sprintf(textTalkTo, c.Who)
	case t.Step == JobBack:
		return fmt.Sprintf(textBackTo, c.Who)
	case c.Kind == Hunt || c.Kind == Search:
		return fmt.Sprintf("%s %d/%d", c.Goal, t.Have, c.Need)
	}
	return c.Goal
}

// grass are all tiles of tall grass, and fieldSets the set whose foes hide in every field.
var grass, fieldSets = func() (all []Point, sets [10]string) {
	var tiles [10]map[string]int
	for y := range int32(RoamH) {
		for x := range int32(RoamW) {
			p := Point{x, y}
			if f := FieldAt(p); f > 0 {
				all = append(all, p)
				if tiles[f] == nil {
					tiles[f] = map[string]int{}
				}
				set := setAt(p)
				if tiles[f][set]++; tiles[f][set] > tiles[f][sets[f]] {
					sets[f] = set
				}
			}
		}
	}
	return all, sets
}()

// newTrip is a trip in some weather. The areas with the least of their story told come
// first, and one stays away.
func (g *Game) newTrip(w *Weather) *Trip {
	t := &Trip{Seed: g.rng.Uint64(), Sky: w.Key, At: roamStart, Level: 1, Finding: g.rng.IntN(len(roamFinds)), Quiet: quietMost}
	t.HP = g.Profile.hero(g.Profile.Loadout).MaxHP
	for i := range t.Groups {
		t.Groups[i] = groupsPerField
	}
	told := g.Profile.Acres.Told
	order := g.rng.Perm(len(roamZones))
	slices.SortStableFunc(order, func(a, b int) int { return told[roamZones[a].Set] - told[roamZones[b].Set] })
	order = order[:tasksPerTrip]
	slices.Sort(order)
	for _, i := range order {
		z := &roamZones[i]
		c := told[z.Set]
		if c >= len(z.Chapters) { // the whole story is told, so any part of it may come again
			c = g.rng.IntN(len(z.Chapters))
		}
		t.Jobs = append(t.Jobs, Job{Zone: i, Chapter: c})
	}
	return t
}

// sound reports whether a saved trip can go on in this version of the game.
func (t *Trip) sound() bool {
	return t.Weather() != nil && t.HP > 0 && t.Level > 0 && t.Phase >= AtGate && t.Phase <= AtChest && onMap(t.At) &&
		t.Finding >= 0 && t.Finding < len(roamFinds) && len(t.Jobs) == tasksPerTrip &&
		!slices.ContainsFunc(t.Jobs, func(k Job) bool {
			return k.Zone < 0 || k.Zone >= len(roamZones) || k.Chapter < 0 || k.Chapter >= len(roamZones[k.Zone].Chapters)
		})
}

func (a *Acres) mend() {
	if a.Told == nil {
		a.Told = map[string]int{}
	}
	if a.Trip != nil && !a.Trip.sound() {
		a.Trip = nil
	}
}

// helped reports whether somebody was helped in an area on this trip.
func (t *Trip) helped(set string) bool {
	return slices.ContainsFunc(t.Jobs, func(k Job) bool { return k.zone().Set == set && k.Step == JobDone })
}

// things are where the things of a task lie. They are at the same places whenever the
// trip goes on.
func (t *Trip) things(k *Job) []Point {
	z, c := k.zone(), k.chapter()
	rng := rand.New(rand.NewPCG(t.Seed, uint64(k.Zone)))
	var all []Point
	for tries := 0; len(all) < c.Need && tries < 10000; tries++ {
		p := Point{z.Home.X + rng.Int32N(2*searchReach+1) - searchReach, z.Home.Y + rng.Int32N(2*searchReach+1) - searchReach}
		apart := int32(searchApart)
		if tries > 5000 {
			apart = 1
		}
		if !onMap(p) || acres[p.Y][p.X] == '#' || setAt(p) != z.Set || taken(p) ||
			slices.ContainsFunc(all, func(o Point) bool { return away(o, p) < apart*apart }) {
			continue
		}
		all = append(all, p)
	}
	return all
}

// taken reports whether something always stands on a tile or beside it.
func taken(p Point) bool {
	near := func(o Point) bool { return away(o, p) <= 2 }
	return near(roamFort) || slices.ContainsFunc(roamFinds, near) || slices.ContainsFunc(roamFires, near) || slices.ContainsFunc(roamDoors[:], near) ||
		slices.ContainsFunc(roamGuards, func(s RoamSpot) bool { return near(s.At) || near(Point{s.At.X + 1, s.At.Y}) }) ||
		slices.ContainsFunc(roamZones, func(z RoamZone) bool { return near(z.Home) })
}

// arrange puts everything on the map where it is now.
func (r *Roam) arrange() {
	used := func(p Point) bool { return slices.Contains(r.Done, p) }
	r.Spots = r.Spots[:0]
	for _, s := range roamGuards {
		if !used(s.At) {
			r.Spots = append(r.Spots, s)
		}
	}
	r.Spots = append(r.Spots, RoamSpot{Kind: Fort, At: roamFort, Foe: gavel})
	fires := roamFires[:len(roamFires)-1]
	if r.helped("fire") {
		fires = roamFires
	}
	for _, p := range fires {
		r.Spots = append(r.Spots, RoamSpot{Kind: Campfire, At: p, Done: used(p)})
	}
	if p := roamFinds[r.Finding]; !used(p) {
		r.Spots = append(r.Spots, RoamSpot{Kind: Find, At: p})
	}
	if r.Phase < OnQuests {
		return
	}
	if r.helped("basic") {
		for _, p := range roamDoors {
			r.Spots = append(r.Spots, RoamSpot{Kind: Door, At: p})
		}
	}
	for i := range r.Jobs {
		t := &r.Jobs[i]
		z, c := t.zone(), t.chapter()
		r.Spots = append(r.Spots, RoamSpot{Kind: Giver, At: z.Home, Who: c.Who, Set: z.Set, Foe: c.Foe, task: i})
		switch {
		case t.Step != JobOpen:
		case c.Kind == Search:
			for _, p := range r.things(t) {
				if !slices.Contains(t.Got, p) {
					r.Spots = append(r.Spots, RoamSpot{Kind: Thing, At: p, Who: c.Thing, task: i})
				}
			}
		case c.At != (Point{}):
			r.Spots = append(r.Spots, RoamSpot{Kind: Champion, At: c.At, Who: c.Foe.Name, Set: z.Set, Foe: c.Foe, task: i})
		}
	}
}

// help is what the hero can do for whoever stands there.
func (r *Roam) help(s *RoamSpot) (Button, bool) {
	t := &r.Jobs[s.task]
	c := t.chapter()
	fight := func() {
		r.meet(setByID(s.Set), []EnemyKind{s.Foe}, func() { r.count(t) })
		if c.Kind == Halt {
			r.stops = c.Need
		}
	}
	switch {
	case s.Kind == Champion, t.Step == JobOpen && c.Foe.Name == c.Who:
		return Button{Label: TextFightFoe, Do: fight}, true
	case t.Step == JobBack:
		return Button{Label: textTalk, Do: func() { r.finish(t) }}, true
	}
	return Button{Label: textTalk, Do: func() {
		r.speak(c.Ask, func() {
			if t.Step == JobNew {
				t.Step = JobOpen
				if c.Kind == Hunt { // whoever was there before finds new ones
					r.fill(t)
				}
				r.keep()
			}
		})
	}}, true
}

// fill makes sure that there are enough foes in the grass for a hunt.
func (r *Roam) fill(t *Job) {
	for have := 0; ; have = 0 {
		least := 0
		for f, set := range fieldSets {
			if set == t.zone().Set {
				have += r.Groups[f]
				if least == 0 || r.Groups[f] < r.Groups[least] {
					least = f
				}
			}
		}
		if have >= t.chapter().Need {
			return
		}
		r.Groups[least]++
	}
}

// count does a part of a task, which may be the last one.
func (r *Roam) count(t *Job) {
	c := t.chapter()
	if t.Have++; (c.Kind == Hunt || c.Kind == Search) && t.Have < c.Need {
		r.keep()
		r.game.tell(t.Text())
		return
	}
	if c.Return {
		t.Step = JobBack
		r.keep()
		r.game.tell(t.Text())
		return
	}
	r.finish(t)
}

// finish is the end of a chapter: the last words, the pay, and what it changes on this trip.
func (r *Roam) finish(t *Job) {
	z := t.zone()
	r.path = nil
	t.Step = JobDone
	a := &r.game.Profile.Acres
	if t.Chapter == a.Told[z.Set] {
		a.Told[z.Set]++
	}
	r.levelUp()
	paid := r.pay(z.Help)
	if z.Set == "neon" {
		for f, set := range fieldSets {
			if set == z.Set {
				r.Groups[f] = 0
			}
		}
	}
	if done, all := r.QuestsDone(); done == all {
		r.Phase = AtLastFoe
	}
	r.keep()
	r.speak(t.chapter().After, func() { r.game.tell(paid) })
}

// pay is what every step of the trip brings. The player keeps it, whatever comes. It
// returns the text that says so.
func (r *Roam) pay(text string) string {
	p := &r.game.Profile
	p.Gold += stepGold
	p.Scrap += stepScrap
	if p.Favoured() {
		p.Favours++
	}
	return fmt.Sprintf("%s, %d gold", text, stepGold)
}

// halted reports whether the foe was interrupted as often as somebody asked for.
func (r *Roam) halted(run *Run) bool {
	n := run.Hero.Deeds.Stopped
	if r.stops == 0 || n == run.stopped {
		return false
	}
	run.stopped = n
	run.say(fmt.Sprintf(textStopped, min(n, r.stops), r.stops))
	return n >= r.stops
}

// Haul is what was in a chest.
type Haul struct {
	Gold, Scrap, Tins, XP int
	RankUp                string
	Skill                 *Skill // nil if it had none
	Chance                int    // percent that the next one has a skill, 0 if the player has them all
}

// ChestSkill reports whether s comes only from the chest of the free roam.
func (s *Skill) ChestSkill() bool {
	return slices.ContainsFunc(Weathers, func(w Weather) bool { return slices.Contains(w.Skills, s.ID) })
}

// chestSkills are those the chest may hold: the two of the weather, or any other once the
// player has both.
func (p *Profile) chestSkills(w *Weather) []*Skill {
	l := p.lore()
	missing := func(ids []string) (all []*Skill) {
		for _, id := range ids {
			if s := SkillByID(id); !p.Owns(id) && s.ready(l) {
				all = append(all, s)
			}
		}
		return all
	}
	if some := missing(w.Skills); len(some) > 0 {
		return some
	}
	var all []*Skill
	for _, o := range Weathers {
		all = append(all, missing(o.Skills)...)
	}
	return all
}

// ChestChance is how likely the next chest has a skill in some weather, in percent. It
// grows with every chest that had none.
func (p *Profile) ChestChance(w *Weather) int {
	if len(p.chestSkills(w)) == 0 {
		return 0
	}
	return min(chestLuck*(p.Acres.Misses+1), 100)
}

// openChest ends a trip and gives the player what is in the chest.
func (g *Game) openChest(t *Trip) Haul {
	p := &g.Profile
	h := Haul{Gold: chestGold, Scrap: chestScrap, Tins: chestTins, XP: chestXP}
	if skills := p.chestSkills(t.Weather()); len(skills) > 0 {
		if g.rng.IntN(100) < p.ChestChance(t.Weather()) {
			h.Skill = skills[g.rng.IntN(len(skills))]
			p.Skills = append(p.Skills, h.Skill.ID)
			p.Acres.Misses = 0
		} else {
			p.Acres.Misses++
		}
	}
	h.Chance = p.ChestChance(t.Weather())
	p.Gold += h.Gold
	p.Scrap += h.Scrap
	for _, i := range g.rng.Perm(len(t.Jobs))[:h.Tins] {
		p.Tins = append(p.Tins, t.Jobs[i].zone().Set)
	}
	rank := p.Rank
	p.addXP(h.XP)
	h.RankUp = p.risen(rank)
	p.Acres.Chests++
	p.Acres.Trip = nil
	for i := range Worlds {
		p.award(&Worlds[i])
	}
	g.save()
	return h
}

// AcresGate is the screen before a trip: the weather to choose, or the trip that goes on.
type AcresGate struct {
	ButtonList
	Weather *Weather
	Trip    *Trip // the one that goes on, nil if there is none
	Chance  int
	Sure    bool // asked once whether the trip should really end
	game    *Game
}

// showAcres is where every trip begins and where the way back leads.
func (g *Game) showAcres() {
	m := &AcresGate{Trip: g.Profile.Acres.Trip, game: g}
	if m.Weather = &Weathers[g.Profile.Acres.Chests%len(Weathers)]; m.Trip != nil {
		m.Weather = m.Trip.Weather()
	}
	m.layout()
	m.Selected = len(m.Buttons) - 1
	g.Screen = m
}

// skillPlace is where one of the two skills of the weather is described.
func skillPlace(i int) Rect { return Rect{16 + 308*int32(i), 184, 300, 156} }

func (m *AcresGate) layout() {
	g := m.game
	m.Chance = g.Profile.ChestChance(m.Weather)
	m.Buttons = m.Buttons[:0]
	back := Button{Label: textBack, Area: Corner, Do: g.showPrototypes}
	if m.Trip == nil {
		for i := range Weathers {
			w := &Weathers[i]
			m.Buttons = append(m.Buttons, Button{Label: w.Name, Area: Rect{16 + 206*int32(i), 76, 196, 72}, Do: func() {
				m.Weather = w
				m.layout()
				m.next(g.Keys)
			}})
		}
	}
	for i, id := range m.Weather.Skills {
		s := SkillByID(id)
		m.Buttons = append(m.Buttons, Button{Label: s.Name, Area: skillPlace(i), Do: func() { g.showInfo(s, func() { g.Screen = m }) }})
	}
	m.Buttons = append(m.Buttons, back)
	if m.Trip == nil {
		m.Buttons = append(m.Buttons, Button{Label: textSetOut, Area: Rect{190, 392, 260, 80}, Do: func() {
			g.Profile.Acres.Trip = g.newTrip(m.Weather)
			g.save()
			g.play()
		}})
		return
	}
	over := Button{Label: textStartOver, Area: Rect{60, 392, 252, 80}, Do: func() {
		if !m.Sure {
			m.Sure = true
			m.layout()
			return
		}
		g.Profile.Acres.Trip = nil
		g.save()
		g.showAcres()
	}}
	if m.Sure {
		over.Label = textConfirm
	}
	m.Buttons = append(m.Buttons, over, Button{Label: textContinue, Area: Rect{328, 392, 252, 80}, Do: g.play})
}

// next puts the selection on the way out to the map, for who walks with keys.
func (m *AcresGate) next(keys bool) {
	if keys {
		m.Selected = len(m.Buttons) - 1
	}
}

// Update handles one frame of input.
func (m *AcresGate) Update(in Input, _ time.Duration) {
	if in.Back {
		m.game.showPrototypes()
		return
	}
	m.press(in)
}

// RoamNames are all who stand on the free map, and RoamTalk is everything they say.
func RoamNames() (names []string) {
	names = append(names, gavel.Name)
	for _, s := range roamGuards {
		names = append(names, s.Foe.Name)
	}
	for _, z := range roamZones {
		for _, c := range z.Chapters {
			if names = append(names, c.Who); c.Foe.Name != "" {
				names = append(names, c.Foe.Name)
			}
		}
	}
	return names
}

func RoamTalk() []string {
	lines := slices.Concat(roamOpening, roamBoard, roamLast)
	for _, z := range roamZones {
		for _, c := range z.Chapters {
			lines = slices.Concat(lines, c.Ask, c.After)
		}
	}
	return lines
}
