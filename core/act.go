package core

import (
	"maps"
	"slices"
	"time"
)

// Act is everything that an act brings along, in one place. It lives in a file of its own
// and gets one line in acts. Nothing else has to be registered in this package.
type Act struct {
	World World // a new one, or nothing for an act that leads back to an older one

	// For an act that leads back: what it adds to the world of its sequel. An area with Duel is
	// a finale: nothing can be found there. The order of the spots is the road, so a spot with
	// the key of an older one, maybe a shut place, moves from there to the end.
	Sequel *Sequel
	Areas  []Area
	Spots  []Spot
	Paths  []Path
	Host   Tale

	Gems   []Gem             // one for every new set
	Tins   map[string]string // what the scout says with the first tin, by set
	Rare   []string          // skills that only bosses and chests bring
	Nights map[string][]Night
	Moves  []*Skill          // of single foes, those that are not in the design
	Bosses map[string]Master // by area, for bosses who are more than their skills in the design

	Finds    []Part
	Visits   []Scene // on board, after the finds
	Voices   []string
	Outfits  []outfit
	Evenings []lineOfDay
	Mornings []lineOfDay
	Gossip   []Hearsay // in the first town
	Last     addition  // the picture after the end, not every act needs one

	Smalls    []Small    // who can travel along in the pocket from then on
	Souvenirs []Souvenir // what hangs in the galley from then on

	Region string // the page of the star chart whose next empty place it takes, a new page for a new name
	Planet Planet
	Guide  []lesser
}

// Master is what makes a boss different from all others.
type Master struct {
	Moves []*Skill     // instead of those in the design, the basic attack first
	Trick func() Trick // maybe none

	Peaceful bool // it never attacks, see peace.go
}

// jab is a plain basic attack for a boss whose rules make the difference. It takes so many
// milliseconds and does so much damage.
func jab(id, name, color, spark string, ms time.Duration, damage int) *Skill {
	return &Skill{ID: id, Name: name, Slot: Auto, Color: color, Spark: spark, Stages: []Move{
		{Name: name, Time: ms * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: damage}}},
	}}
}

// swing is the plain big move that goes with it.
func swing(id, name, color, spark string, ms time.Duration, damage int) *Skill {
	return &Skill{ID: id, Name: name, Slot: Free, Color: color, Spark: spark, Cooldown: 6 * time.Second, Stages: []Move{
		{Name: name, Time: ms * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: damage}}},
	}}
}

// Own are the moves that only this foe has, none for most.
func (k EnemyKind) Own() []*Skill { return k.own }

// lesser is a page of the guide that opens once a key was seen, see Run.sayOnce.
type lesser struct {
	guideText
	Key  string
	Mark string // its sign, one of the marks of the interface
}

// guideActs are the pages of the guide that came with the acts.
var guideActs []lesser

// GuideMark is the sign of a page that came with an act, empty for all others.
func GuideMark(key string) string {
	if i := slices.IndexFunc(guideActs, func(g lesser) bool { return g.guideText.Key == key }); i >= 0 {
		return guideActs[i].Mark
	}
	return ""
}

// ActOf is the place in the story of the act that brings an area or a scene with this key, -1
// for the acts that are spread over content.go.
func ActOf(key string) int {
	return slices.IndexFunc(acts, func(a Act) bool {
		w := &a.World
		scenes := append([]Scene{w.Arrival, w.Meeting, w.Ending}, a.Visits...)
		if a.Sequel != nil {
			scenes = append(scenes, a.Sequel.Scene, a.Sequel.Home)
		}
		return slices.ContainsFunc(append(w.places(), a.Areas...), func(b Area) bool { return b.ID == key }) ||
			slices.ContainsFunc(scenes, func(s Scene) bool { return s.Key == key })
	})
}

// This file comes first, so everything else that begins with the lists finds them complete.
func init() {
	for i := range acts {
		acts[i].join()
	}
}

// join puts an act into the lists of the game.
func (a *Act) join() {
	for _, s := range a.Moves {
		s.link()
	}
	for area, rule := range a.Bosses {
		boss := a.boss(area)
		for _, s := range rule.Moves {
			s.link()
		}
		boss.peaceful = rule.Peaceful
		if boss.trick = rule.Trick; len(rule.Moves) > 0 {
			boss.Skills, boss.own = nil, rule.Moves
		}
	}
	for _, b := range append(a.World.places(), a.Areas...) {
		b.mustBeInOrder()
	}
	areas := slices.Clone(a.World.Areas)
	if a.World.ID != "" {
		Worlds = append(Worlds, a.World)
	} else {
		a.grow(worldByID(a.Sequel.World))
		if a.Sequel.areas = nil; len(a.Areas) > 1 {
			for _, b := range a.Areas {
				a.Sequel.areas = append(a.Sequel.areas, b.ID)
			}
		}
		sequels = append(sequels, *a.Sequel)
		areas = slices.Clone(a.Areas)
	}
	areas = slices.DeleteFunc(areas, func(b Area) bool { return b.Duel })
	allAreas = append(allAreas, areas...)
	Areas = append(Areas, areas...)

	Gems = append(Gems, a.Gems...)
	maps.Copy(scoutLines, a.Tins)
	rareSkills = append(rareSkills, a.Rare...)
	maps.Copy(nights, a.Nights)
	finds = append(finds, a.Finds...)
	caseVisits = append(caseVisits, a.Visits...)
	Souvenirs = append(Souvenirs, a.Souvenirs...)
	smalls = append(smalls, a.Smalls...)
	voices = append(voices, a.Voices...)
	outfits = append(outfits, a.Outfits...)
	evenings = append(slices.Clone(a.Evenings), evenings...) // the newest first
	mornings = append(slices.Clone(a.Mornings), mornings...)
	if a.Last.In != "" {
		a.Last.Last = true
		additions = append(additions, a.Last)
	}
	town := worldByID("green").spot("highbough")
	town.News = append(town.News, a.Gossip...)
	guideActs = append(guideActs, a.Guide...)
	a.land()
}

// boss is the one of an area or of a finale, to be changed.
func (a *Act) boss(area string) *EnemyKind {
	for _, b := range append(a.World.places(), a.Areas...) {
		if b.ID == area {
			return &b.Set.Boss
		}
	}
	panic("the act has no area " + area)
}

// grow adds the places of an act that leads back to its world.
func (a *Act) grow(w *World) {
	w.Areas = append(slices.Clip(w.Areas), a.Areas...)
	w.Paths = append(slices.Clip(w.Paths), a.Paths...)
	w.Host = append(slices.Clip(w.Host), a.Host...)
	w.Spots = slices.DeleteFunc(slices.Clone(w.Spots), func(old Spot) bool {
		return slices.ContainsFunc(a.Spots, func(s Spot) bool { return s.Key == old.Key })
	})
	w.Spots = append(w.Spots, a.Spots...)
}

// land gives a new world the next free place on its page of the star chart.
func (a *Act) land() {
	if a.World.ID == "" {
		return
	}
	if a.Region != "" && !slices.ContainsFunc(Regions, func(r Region) bool { return r.Name == a.Region }) {
		Regions = append(Regions, newRegion(a.Region))
	}
	for i := range Regions {
		r := &Regions[i]
		if r.Name != a.Region {
			continue
		}
		site := slices.IndexFunc(r.Sites, func(s Site) bool { return s.World == "" })
		r.Sites[site].World = a.World.ID
		p := &r.Planets[r.Sites[site].Planet]
		p.Key, p.Veil = a.Planet.Key, a.Planet.Veil
		if a.Planet.At != (Point{}) {
			p.At = a.Planet.At
		}
	}
}

// newRegion is a page of the star chart for a new saga, with nothing but dark places.
func newRegion(name string) Region {
	r := Region{Name: name, Planets: []Planet{
		{At: Point{84, 296}, Veil: "small"},
		{At: Point{176, 168}, Veil: "large"},
		{At: Point{252, 312}, Veil: "small"},
		{At: Point{336, 196}, Veil: "ring"},
		{At: Point{412, 320}, Veil: "moon"},
		{At: Point{464, 164}, Veil: "small"},
		{At: Point{540, 288}, Veil: "plain"},
		{At: Point{584, 148}, Veil: "small"},
	}}
	for i := range r.Planets {
		r.Sites = append(r.Sites, Site{Planet: i})
	}
	return r
}
