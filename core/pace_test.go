package core

import (
	"math/rand/v2"
	"slices"
	"testing"
	"time"
)

// journey is how a simulated player gets through all acts, from a new game to the
// victory in the last finale.
type journey struct {
	runs, lost int
	fighting   time.Duration
	plain, dry int            // runs that brought nothing new, and the most of them in a row
	visits     map[string]int // runs for each area
	skills     int            // found on the way
	gold       int            // left at the end
	common     int            // pieces that the smith raised
	nights     int            // slept on the ship
	gifts      int            // supplies found in the morning
	acts       []stay
}

// stay is how a player came through one act.
type stay struct {
	runs   int // from the end of the act before to the victory in the finale
	waited int // of them only for the rank that the act needs
	rank   int // at the end
}

// journeyMost is where a player who is stuck gives up.
const journeyMost = 150

// journey lets b always go where the story goes on, or else where the most is to
// be won. It keeps the first skills, so real players have it easier. Hosts are always paid
// a visit. If asks is set, so is the board in the village, and whoever has nothing else to
// do goes where a quest leads. If buys is set, all gold and scrap goes to the smith and to
// the ants, else only supplies are bought.
func (b *bot) journey(seed uint64, asks, buys bool) journey {
	g := NewGame(Options{})
	g.rng = rand.New(rand.NewPCG(seed, 11))
	p := &g.Profile
	out := journey{visits: map[string]int{}}
	owned, dry := len(p.Skills), 0
	act, acts := stay{}, closings()
	for len(out.acts) < len(acts) && out.runs < journeyMost {
		if w := p.Ahead(); w != nil && p.MayFly(w) {
			p.Seen = append(p.Seen, w.Arrival.Key)
		} else if w != nil {
			act.waited++
		} else if s := p.sequel(); s != nil && !p.reached(s.area()) {
			if p.begin() != nil {
				p.Seen = append(p.Seen, s.Scene.Key)
			} else {
				act.waited++
			}
		}
		if buys {
			p.spend()
		}
		a := p.goal()
		if q := p.hosts(p.Here()); q != nil && !q.Done() && p.beaten(a.ID) && q.Quest().Area != "" && p.MayEnter(areaByID(q.Quest().Area)) {
			a = areaByID(q.Quest().Area) // the aim says so
		}
		if asks && p.beaten(a.ID) && p.hosts(p.Here()) == nil {
			a = p.errand(a)
		}
		if missing := max(a.Supplies-p.Supplies, 0); p.Gold >= missing*SupplyPrice {
			p.Gold -= missing * SupplyPrice
			p.Supplies += missing
		} else {
			a = Areas[0]
		}
		rank, goals := p.Rank, len(p.Challenges)
		g.startRun(a)
		r := g.Screen.(*Run)
		player := b.fresh(seed*1000 + uint64(out.runs))
		for range 60 * 1200 {
			if r.Outcome != Fighting {
				break
			}
			if !r.Between() && g.Screen == Screen(r) {
				out.fighting += frame
			}
			g.Update(player.press(r), frame)
		}
		out.runs++
		out.visits[a.ID]++
		if r.Outcome != Won {
			out.lost++
		}
		if p.Day.Over() {
			before := p.Supplies
			g.nightfall(func() {})
			out.nights++
			out.gifts += p.Supplies - before
		}
		opened := slices.ContainsFunc(Areas, func(a Area) bool { return a.Rank > rank && a.Rank <= p.Rank })
		if dry++; opened || len(p.Pack) > 0 || len(p.Challenges) > goals {
			dry = 0
		} else {
			out.plain++
		}
		out.dry = max(out.dry, dry)
		for _, id := range p.Pack {
			if !p.Owns(id) {
				p.Skills = append(p.Skills, id)
			}
		}
		p.Pack = nil
		for i := range Worlds {
			if q := p.hosts(&Worlds[i]); q != nil && q.Done() {
				p.pay(q.Quest())
			}
		}
		for i := range p.Errands {
			if asks && p.Errands[i].Done() {
				p.collect(i)
			}
		}
		act.runs++
		if s := p.sequel(); s != nil && p.ends(s) {
			p.Seen = append(p.Seen, s.Home.Key)
		}
		if p.farewell() != nil {
			p.Seen = append(p.Seen, p.farewell().Scene(p).Key)
		}
		if end := acts[len(out.acts)].last; p.past(end) {
			p.Seen = append(p.Seen, ending.Key)
			act.rank = p.Rank
			out.acts = append(out.acts, act)
			act = stay{}
		}
	}
	out.skills, out.gold = len(p.Skills)-owned, p.Gold
	for i := range Pieces {
		out.common += p.Tier(i)
	}
	return out
}

// spend improves and raises the pieces in turn and buys a Star Crumb every night.
func (p *Profile) spend() {
	for range len(Pieces) * (len(Improvements) + 1) {
		slot := 0
		for i := range Pieces { // the one that is behind
			if p.Level(i)+p.Tier(i) < p.Level(slot)+p.Tier(slot) {
				slot = i
			}
		}
		price, ok := p.ImprovePrice(slot)
		missing := max(price.Scrap-p.Scrap, 0)
		if !ok || p.Gold < price.Gold+missing*ScrapPrice || p.Crumbs < price.Crumbs {
			break
		}
		p.Gold, p.Scrap = p.Gold-missing*ScrapPrice, p.Scrap+missing // the trader has it
		p.Gold, p.Scrap, p.Crumbs = p.Gold-price.Gold, p.Scrap-price.Scrap, p.Crumbs-price.Crumbs
		if p.Raises(slot) {
			p.Tiers[Pieces[slot].ID]++
		} else {
			p.Levels[Pieces[slot].ID]++
		}
	}
	if p.Rarity() && !p.Day.Sold && p.Gold >= CrumbPrice+SupplyPrice*20 {
		p.Gold, p.Crumbs, p.Day.Sold = p.Gold-CrumbPrice, p.Crumbs+1, true
	}
}

// closing is how an act ends, and an act is what a player calls one: a world, or an area that was added to one.
type closing struct{ name, last string }

// closings are the acts in the order of the story.
func closings() []closing {
	var all []closing
	for i := range Worlds {
		w := &Worlds[i]
		if first := w.first(); w.Finale.Set != nil {
			all = append(all, closing{w.Name, w.Finale.ID})
		} else if w.Ending.Key != "" {
			all = append(all, closing{w.Name, w.ID})
		} else {
			all = append(all, closing{w.Name, first[len(first)-1].ID})
		}
		for _, s := range sequels {
			if all[len(all)-1].last == s.area().After || w.End() == s.area().After {
				all = append(all, closing{s.area().Place, s.Area})
			}
		}
	}
	return all
}

// goal is the first open area whose boss still stands, or else the last open one.
func (p *Profile) goal() Area {
	last := Areas[0]
	for _, a := range Places() {
		if !p.MayEnter(a) {
			continue
		}
		if !p.beaten(a.ID) {
			return a
		}
		if !a.Duel {
			last = a
		}
	}
	return last
}

// errand is where the first quest on the board leads, or else a.
func (p *Profile) errand(a Area) Area {
	for _, e := range p.Errands {
		if q := e.Quest(); !e.Done() && q.Area != "" {
			return areaByID(q.Area)
		}
	}
	return a
}

// How long the acts take and how often they bring something new:
//
//	go test ./core -run Pace -search -v
func TestPace(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	const players = 40
	acts := closings()
	for i := range 3 * len(bots) {
		b, asks, buys := bots[i/3], i%3 > 0, i%3 > 1
		t.Run(b.name+[]string{"", ", with quests", ", with quests and the smith"}[i%3], func(t *testing.T) {
			t.Parallel()
			var all journey
			finished, visits, stays := 0, map[string]int{}, make([][]stay, len(acts))
			for seed := range uint64(players) {
				j := b.journey(seed, asks, buys)
				if len(j.acts) == len(acts) {
					finished++
				}
				for i, act := range j.acts {
					stays[i] = append(stays[i], act)
				}
				all.runs += j.runs
				all.lost += j.lost
				all.fighting += j.fighting
				all.plain += j.plain
				all.dry = max(all.dry, j.dry)
				all.skills += j.skills
				all.gold += j.gold
				all.common += j.common
				all.nights += j.nights
				all.gifts += j.gifts
				for id, n := range j.visits {
					visits[id] += n
				}
			}
			mean := func(n int) float64 { return float64(n) / players }
			t.Logf("%d of %d finished, %.1f runs, %.1f lost, %.0f min of fights, %.1f skills found, %.0f gold left",
				finished, players, mean(all.runs), mean(all.lost), all.fighting.Minutes()/players, mean(all.skills), mean(all.gold))
			t.Logf("%.1f pieces raised", mean(all.common))
			t.Logf("%.1f nights with %.1f supplies found", mean(all.nights), mean(all.gifts))
			t.Logf("%.1f runs without anything new, at most %d in a row", mean(all.plain), all.dry)
			for i, all := range stays {
				runs, waited, most, rank := 0, 0, 0, 0
				for _, s := range all {
					runs, waited, most, rank = runs+s.runs, waited+s.waited, max(most, s.waited), rank+s.rank
				}
				n := float64(max(len(all), 1))
				t.Logf("%-12s %d finished, %.1f runs, %.1f of them for the rank, at most %d, rank %.1f at the end",
					acts[i].name, len(all), float64(runs)/n, float64(waited)/n, most, float64(rank)/n)
			}
			for _, a := range Places() {
				t.Logf("%-14s %4.1f runs", a.Place, mean(visits[a.ID]))
			}
		})
	}
}
