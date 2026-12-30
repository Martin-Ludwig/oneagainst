package core

import (
	"encoding/json"
	"fmt"
	"log"
	"slices"
	"strings"
	"time"
)

// Profile is everything that stays between runs.
type Profile struct {
	Rank   int  `json:"rank"`
	XP     int  `json:"xp"`               // towards the next rank
	Ranked bool `json:"ranked,omitempty"` // saved since worlds need a rank, see catchUp
	// Paced games begin with few places. In those from before that, everything was open.
	Paced      bool           `json:"paced,omitempty"`
	Gold       int            `json:"gold"`
	Supplies   int            `json:"supplies"`
	Points     int            `json:"points"`               // talent points, spent on upgrades later
	ShowAll    bool           `json:"showAll,omitempty"`    // names and numbers also where it is silent
	Notes      int            `json:"notes,omitempty"`      // read so far in the tins, see hush.go
	Sound      bool           `json:"sound"`                // off unless the player turns it on
	Difficulty string         `json:"difficulty,omitempty"` // Easy or Normal, empty until the player has chosen
	Skills     []string       `json:"skills"`               // all that the player owns
	Looked     []string       `json:"looked,omitempty"`     // found skills that the player has seen in the list, see NewSkill
	Loadout    Loadout        `json:"loadout"`              // in the order of Pieces
	Scouts     map[string]int `json:"scouts,omitempty"`     // steps done of the task in an area, by its id
	Pack       []string       `json:"finds,omitempty"`      // skills in a pack still closed; until 0.6 one to pick, hence the key

	// Material and what the workshop made of it. A gem has the id of its set.
	Loot  string         `json:"loot,omitempty"` // the set whose pack is still closed
	Tins  []string       `json:"tins,omitempty"` // the sets of packs that wait behind it
	Scrap int            `json:"scrap,omitempty"`
	Hunts map[string]int `json:"hunts,omitempty"` // victories over a boss that still has its rare skill, by area
	// Nights are the trips to an area since its boss was beaten, see tonight.
	Nights map[string]int `json:"nights,omitempty"`
	// Trips are all of them, by area. They count since the ninth act.
	Trips map[string]int `json:"trips,omitempty"`
	// ScrapParts are what is left of doubles, always fewer than make a scrap.
	ScrapParts int                 `json:"scrapParts,omitempty"`
	Raw        map[string]int      `json:"raw,omitempty"`      // raw stones by gem
	Gems       map[string]int      `json:"gems,omitempty"`     // cut ones, those in the equipment as well
	Imprints   map[string][]string `json:"imprints,omitempty"` // the skills in every piece
	Sockets    map[string]string   `json:"sockets,omitempty"`  // the gem in every piece that has a socket, maybe none

	Presets []Preset `json:"presets,omitempty"` // loadouts with a name, one for every hook
	Pocket  string   `json:"pocket,omitempty"`  // who travels along, a key of smalls
	Sparks  int      `json:"sparks,omitempty"`  // for At Once, see atonce.go
	Dishes  []string `json:"dishes,omitempty"`  // whose ingredient was found, by their keys, see dish.go
	Dish    string   `json:"dish,omitempty"`    // that was cooked last
	Cooked  bool     `json:"cooked,omitempty"`  // and nobody has eaten it yet
	Mould   Mould    `json:"mould,omitzero"`    // what was poured from one skill into another
	// Upgrades are the skills that the smith made better, by their ids.
	Upgrades []string       `json:"upgrades,omitempty"`
	Levels   map[string]int `json:"levels,omitempty"`  // how often the smith improved every piece
	Tiers    map[string]int `json:"tiers,omitempty"`   // and raised it, see tier.go
	Crumbs   int            `json:"crumbs,omitempty"`  // Star Crumbs
	Since    map[string]int `json:"since,omitempty"`   // victories over others since a boss gave a Star Crumb away, by area; without an entry there is one
	Errands  []Errand       `json:"errands,omitempty"` // the quests on the board
	Board    Board          `json:"board,omitzero"`    // the quests of today, see daily.go
	Asked    int            `json:"asked,omitempty"`   // where in Quests the next one comes from
	Told     []string       `json:"told,omitempty"`    // the parts of tales that are done
	Host     map[string]int `json:"host,omitempty"`    // how much of the quests of a host is done, by their keys
	Favours  int            `json:"favours,omitempty"` // what quests pay besides, see Favoured
	Bought   []string       `json:"bought,omitempty"`  // gems the trader has sold, by the ids of their sets

	Challenges   []string         `json:"challenges,omitempty"`   // reached, as area/key
	Stops        []string         `json:"stops,omitempty"`        // on the map, where the player had a look
	Heard        []string         `json:"heard,omitempty"`        // lines about lunch tins that come only once, by their keys
	Seen         []string         `json:"seen,omitempty"`         // scenes of the story, by their keys
	Met          []string         `json:"met,omitempty"`          // foes, by their ids
	Achievements []string         `json:"achievements,omitempty"` // earned, as world/key
	Tallies      map[string]Tally `json:"tallies,omitempty"`      // by world

	// Rushes are the worlds that were once complete, with the best time against all bosses.
	Rushes map[string]time.Duration `json:"rushes,omitempty"`

	Acres Acres  `json:"acres,omitzero"` // the free roam
	Raids Raided `json:"raids,omitzero"` // attacks on the village

	// What is only counted so far.
	Boosters int `json:"boosters,omitempty"` // packs opened
	Defeats  int `json:"defeats,omitempty"`  // runs lost, without those that were given up
	Drifted  int `json:"drifted,omitempty"`  // drifted roads taken, see Fork

	Cooled   int            `json:"cooled,omitempty"`   // times the oven was cooled down well
	Holds    int            `json:"holds,omitempty"`    // pulls in which the heroes held on
	Switched int            `json:"switched,omitempty"` // times the heroes changed to another skill after enough nods
	Sleeves  int            `json:"sleeves,omitempty"`  // of the Twins that were broken
	Noes     int            `json:"noes,omitempty"`     // that Madam Speaker heard
	Pushes   int            `json:"pushes,omitempty"`   // in front of the Doorman
	Counts   map[string]int `json:"counts,omitempty"`   // what the tricks have counted, by their keys
	Finished []string       `json:"finished,omitempty"` // worlds without a finale that were won, by their ids

	Chosen map[string]string `json:"helpers,omitempty"` // who stands at the ring, by area
	Aided  string            `json:"aided,omitempty"`   // who looks after the hero after a lost run

	Answers []string `json:"answers,omitempty"` // to what scenes asked, see Slide.Asks

	LostInARow int      `json:"lostInARow,omitempty"` // of them since the last victory
	Day        Day      `json:"day"`
	Evenings   []string `json:"evenings,omitempty"` // what was said on board, by the keys of the lines
}

// Store keeps the saved game. Every platform brings its own. Empty data is the
// same as no saved game, and that is no error.
type Store interface {
	Load() ([]byte, error)
	Save([]byte) error
	Aside([]byte) error // keeps data that cannot be read, so that saving does not destroy it
}

// NextRankXP is the experience needed to leave the current rank. It soon stays the same, so
// that every later act can ask for a rank.
func (p *Profile) NextRankXP() int {
	return min(rankXPBase+(p.Rank-1)*rankXPPerRank, rankXPLater)
}

func (p *Profile) addXP(xp int) {
	p.XP += xp
	for p.XP >= p.NextRankXP() {
		p.XP -= p.NextRankXP()
		p.Rank++
	}
}

// Owns reports whether the player has found the skill.
func (p *Profile) Owns(id string) bool {
	return slices.Contains(p.Skills, id)
}

// Found is how many skills of a set the player owns, and how many there are. Those with
// effects from later worlds count once the player has learned them.
func (p *Profile) Found(set *Set) (owned, all int) {
	comes := p.lore()
	if w := WorldOf(Area{Set: set}); w != nil {
		for s, known := range w.lore() {
			comes[s] = comes[s] || known
		}
	}
	return p.found(set, comes)
}

// found is the same for the skills that are ready with a lore.
func (p *Profile) found(set *Set, comes lore) (owned, all int) {
	for _, s := range Skills {
		if s.Set == set.ID && s.ready(comes) && !s.ChestSkill() {
			all++
			if p.Owns(s.ID) {
				owned++
			}
		}
	}
	return owned, all
}

// mend fills in what older games did not save yet and drops skills that are
// gone.
func (p *Profile) mend() {
	unknown := func(id string) bool { return SkillByID(id) == nil }
	p.Skills = slices.DeleteFunc(p.Skills, unknown)
	p.addXP(0) // the ranks may have become cheaper
	p.catchUp()
	p.learn()
	p.Pack = slices.DeleteFunc(p.Pack, unknown)
	if p.Loot == "" && len(p.Pack) > 0 { // from before there was material
		p.Loot = SkillByID(p.Pack[0]).Set
	}
	if GemOf(p.Loot) == nil {
		p.Loot, p.Pack = "", nil
	}
	p.Tins = slices.DeleteFunc(p.Tins, func(id string) bool { return GemOf(id) == nil })
	p.Acres.mend()
	p.Sparks = min(max(p.Sparks, 0), onceSparks)
	l := p.lore()
	p.Pack = slices.DeleteFunc(p.Pack, func(id string) bool { return !SkillByID(id).ready(l) }) // to be found later
	for _, m := range [...]*map[string]int{&p.Scouts, &p.Hunts, &p.Nights, &p.Trips, &p.Raw, &p.Gems, &p.Levels, &p.Host, &p.Tiers, &p.Since, &p.Counts} {
		if *m == nil {
			*m = map[string]int{}
		}
	}
	if p.Rushes == nil {
		p.Rushes = map[string]time.Duration{}
	}
	if p.Chosen == nil {
		p.Chosen = map[string]string{}
	}
	if p.Tallies == nil {
		p.Tallies = map[string]Tally{}
	}
	p.mendEquipment()
	p.mendPresets()
	p.mendUpgrades()
	p.mendMould()
	p.mendErrands()
	for i := range Worlds {
		p.award(&Worlds[i]) // what older games had reached already
	}
}

// newProfile is the one of a new game.
func newProfile() Profile {
	p := Profile{Rank: 1, Paced: true}
	p.mend()
	return p
}

// loadProfile returns the saved profile, or a new one and false if there is none. An
// unreadable one is put aside, and a new one takes its place. After an error there may still be a saved game, and
// nothing must be saved over it.
func loadProfile(s Store) (p Profile, found bool, err error) {
	data, err := s.Load()
	if err != nil || len(data) == 0 {
		return newProfile(), false, err
	}
	p = Profile{Rank: 1}
	if bad := json.Unmarshal(data, &p); bad != nil {
		log.Printf("saved game is unreadable, starting over: %v", bad)
		return newProfile(), true, s.Aside(data)
	}
	p.mend()
	return p, true, nil
}

func saveProfile(s Store, p Profile) {
	if s == nil {
		return
	}
	data, err := json.Marshal(p)
	if err == nil {
		err = s.Save(data)
	}
	if err != nil {
		log.Printf("saving the game: %v", err)
	}
}

// risen says what the ranks above a former one bring, nothing if there are none.
func (p *Profile) risen(from int) string {
	var open []string
	for _, a := range Areas {
		if s := sequelTo(a.ID); a.Rank > from && a.Rank <= p.Rank && (s == nil || p.sequel() == s) {
			open = append(open, a.Place)
		}
	}
	if w := p.Ahead(); w != nil && w.Rank > from && w.Rank <= p.Rank {
		open = append(open, w.Name)
	}
	switch {
	case p.Rank == from:
		return ""
	case len(open) == 0:
		return fmt.Sprintf(textRankUp, p.Rank)
	}
	return fmt.Sprintf(textRankOpens, p.Rank, strings.Join(open, " and "))
}

// Waits tells what to do where the story of a world cannot go on yet, because all bosses
// of the open areas are beaten and the next one, or the next world, needs a higher rank or
// a quest. It is empty otherwise.
func (p *Profile) Waits(w *World) string {
	if ahead := p.shutAhead(w); ahead != nil {
		return fmt.Sprintf(textRankOpens, ahead.Rank, ahead.Name)
	}
	next, q := 0, p.hosts(w)
	for _, a := range p.areas(w) {
		switch {
		case p.MayEnter(a) && !p.beaten(a.ID):
			return ""
		case q != nil:
		case !p.MayEnter(a) && (next == 0 || a.Rank < next):
			next = a.Rank
		}
	}
	switch {
	case q != nil && q.Done():
		return fmt.Sprintf(textHostWaits, q.Quest().Who)
	case q != nil:
		return fmt.Sprintf(textHostWants, q.Quest().Who, q.Have, q.Quest().Need, q.Quest().What)
	case next == 0:
		return ""
	}
	return fmt.Sprintf(textWinOn, next)
}

// fights is how many fights were won or lost so far.
func (p *Profile) fights() int {
	n := p.Defeats
	for _, t := range p.Tallies {
		n += t.Foes
	}
	return n
}
