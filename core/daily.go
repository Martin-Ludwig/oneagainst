package core

import (
	"cmp"
	"fmt"
	"math/rand/v2"
	"slices"
)

// Board is what the village needs today: a few quests that can all be done in one area. In
// the morning there are new ones, somewhere else. What is done waits until the player comes
// for the reward, and what was only begun is paid by its share, so nothing gets lost.
type Board struct {
	Area string `json:"area,omitempty"`
	Left int    `json:"left,omitempty"` // quests of today that do not hang there yet
}

// venues are the open areas that can have the quests of a day: with a whole trip, and with
// foes who can all be beaten.
func (p *Profile) venues() []Area {
	if p.Locked() { // they cannot get anywhere else
		return p.venuesIn(p.Here())
	}
	var all []Area
	for _, w := range p.worlds() {
		all = append(all, p.venuesIn(w)...)
	}
	return all
}

func (p *Profile) venuesIn(w *World) []Area {
	return slices.DeleteFunc(p.areas(w), func(a Area) bool {
		return a.Duel || a.Told || len(a.Peaceful) > 0 || !p.MayEnter(a)
	})
}

// storyVenue is the area where the story goes on: the first one whose boss still stands, or
// the one that a host has a quest for. It is empty if there is none now.
func (p *Profile) storyVenue() string {
	w := p.Here()
	open := p.venuesIn(w)
	i := slices.IndexFunc(open, func(a Area) bool { return !p.beaten(a.ID) })
	if e := p.hosts(w); i < 0 && e != nil && !e.Done() {
		i = slices.IndexFunc(open, func(a Area) bool { return a.ID == e.Quest().Area })
	}
	if i < 0 {
		return ""
	}
	return open[i].ID
}

// firstVenue is where the quests are before anybody has slept.
func (p *Profile) firstVenue() string {
	open := p.venues()
	if len(open) == 0 {
		return Areas[0].ID
	}
	return cmp.Or(p.storyVenue(), open[len(open)-1].ID)
}

// nextVenue is where the quests of a new day are, never the same area twice in a row. Every
// other day that is where the story goes on, and the days between lead to another area of
// the same world. If it has too few, or if the story waits, they lead to any world.
func (p *Profile) nextVenue(rng *rand.Rand) string {
	story, last := p.storyVenue(), p.Board.Area
	if story != "" && story != last {
		return story
	}
	others := func(all []Area) []Area {
		return slices.DeleteFunc(all, func(a Area) bool { return a.ID == last })
	}
	open := others(p.venuesIn(p.Here()))
	if story == "" || len(open) < 2 {
		open = others(p.venues())
	}
	if len(open) == 0 {
		return last
	}
	return open[rng.IntN(len(open))].ID
}

// newQuests changes the quests with the night and says so. As long as nobody has been
// asked for anything, the first ones stay.
func (g *Game) newQuests() []string {
	p := &g.Profile
	if !p.InVillage() {
		return nil
	}
	var lines []string
	if share := p.newDay(g.rng); share != (Reward{}) {
		lines = append(lines, fmt.Sprintf(textShare, share.rewardText()))
	}
	return append(lines, fmt.Sprintf(textToday, p.venueName()))
}

// newDay takes the unfinished quests of the day down, pays their share and hangs up new
// ones. Tales stay as they are.
func (p *Profile) newDay(rng *rand.Rand) (share Reward) {
	p.Errands = slices.DeleteFunc(p.Errands, func(e Errand) bool {
		if !e.daily() || e.Done() {
			return false
		}
		q := e.Quest()
		part := q.Reward.part(e.Have, q.Need)
		p.gain(part, q.Area)
		share.Gold += part.Gold
		share.Supplies += part.Supplies
		share.Scrap += part.Scrap
		share.Shards += part.Shards
		return true
	})
	p.Board = Board{Area: p.nextVenue(rng), Left: questsPerDay}
	p.hangUp()
	return share
}

// part is the share of a reward for have of need.
func (r Reward) part(have, need int) Reward {
	return Reward{r.Gold * have / need, r.Supplies * have / need, r.Scrap * have / need, r.Shards * have / need}
}

// hangUp fills the board: with quests of today as long as there are any, and with the next
// part of a tale below them.
func (p *Profile) hangUp() {
	daily := 0
	for i := range p.Errands {
		daily += one(p.Errands[i].daily())
	}
	slices.SortStableFunc(p.Errands, func(a, b Errand) int { return one(b.daily()) - one(a.daily()) })
	for ; daily < questsPerDay && p.Board.Left > 0; daily++ {
		p.Board.Left--
		p.Errands = slices.Insert(p.Errands, daily, p.ask())
	}
	for tales := len(p.Errands) - daily; tales < talesShown; tales++ {
		q := p.tell()
		if q == nil {
			break
		}
		p.Errands = append(p.Errands, Errand{Key: q.Key})
	}
}

// ask is the next quest for today. The first one belongs to the area if it has any, and
// the others go on where the last day ended. They all come from different people and ask
// for different things.
func (p *Profile) ask() Errand {
	area := p.Board.Area
	fits := func(q *Quest, strict bool) bool {
		return !slices.ContainsFunc(p.Errands, func(e Errand) bool {
			o := e.Quest()
			return o.Key == q.Key || strict && e.daily() && o.Area == area && (o.What == q.What || o.Who == q.Who)
		})
	}
	own := func(e Errand) bool { return e.daily() && questByKey(e.Key).Area == area }
	from := p.Asked
	next := func(where string, strict bool) *Quest {
		for i := range Quests {
			at := (from + i) % len(Quests)
			if q := &Quests[at]; q.Area == where && fits(q, strict) {
				p.Asked = (at + 1) % len(Quests)
				return q
			}
		}
		return nil
	}
	if !slices.ContainsFunc(p.Errands, own) {
		if q := next(area, true); q != nil {
			p.Asked = from + 1 // so that the next time it is another one
			return Errand{Key: q.Key}
		}
	}
	q := next("", true)
	if q == nil {
		q = next("", false) // there are more than fit on the board
	}
	return Errand{Key: q.Key, Area: area}
}

// venueName is the area of today, with its world if the player is in another one.
func (p *Profile) venueName() string {
	a := areaByID(p.Board.Area)
	if w := WorldOf(a); w != p.Here() {
		return a.Place + ", " + w.Name
	}
	return a.Place
}

// Today says where the quests of the day are, or that all of them are done.
func (p *Profile) Today() string {
	if done, all := p.QuestsIn(p.Board.Area); all > 0 && done < all {
		return fmt.Sprintf(textQuestsToday, p.venueName())
	}
	return textQuestsLater
}

// QuestsIn counts the quests of today on the board that belong to an area, and those of
// them that are done.
func (p *Profile) QuestsIn(area string) (done, all int) {
	for i := range p.Errands {
		if e := &p.Errands[i]; e.daily() && e.Quest().Area == area {
			all++
			done += one(e.Done())
		}
	}
	return done, all
}

// Wanted reports whether a quest of today is still to be done in an area.
func (p *Profile) Wanted(area string) bool {
	done, all := p.QuestsIn(area)
	return p.InVillage() && done < all
}
