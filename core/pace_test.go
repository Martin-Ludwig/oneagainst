package core

import (
	"encoding/json"
	"flag"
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
	losses     map[string]int // of them lost
	left       map[string]int // percent of HP at the end of them, all added up
	skills     int            // found on the way
	gold       int            // left at the end
	common     int            // pieces that the smith raised
	nights     int            // slept on the ship
	gifts      int            // supplies found in the morning
	acts       []stay
}

// stay is how a player came through one act.
type stay struct {
	runs     int // from the end of the act before to the victory in the finale
	waited   int // of them only for the rank that the act needs
	rank     int // at the end
	lost     int
	fighting time.Duration
	hp       int // percent left at the end of every run, 0 after a lost one
	skills   int // found
	gold     int // won and not spent on supplies
}

// tries equips what the player has found where it helps against a, as somebody who likes to
// try things out would, and sets every gem that there is room for.
func (b *bot) tries(p *Profile, a Area) {
	score := func(l Loadout) (total int) {
		for seed := range uint64(6) {
			g := NewGame(Options{})
			data, _ := json.Marshal(p)
			_ = json.Unmarshal(data, &g.Profile)
			g.Profile.mend()
			g.rng = rand.New(rand.NewPCG(seed, 5))
			g.Profile.Loadout, g.Profile.Supplies = l, a.Supplies
			g.startRun(a)
			r, player := g.Screen.(*Run), b.fresh(seed)
			for range 60 * 1200 {
				if r.Outcome != Fighting {
					break
				}
				g.Update(player.press(r), frame)
			}
			total += r.Stage*100/a.Stages + 2*r.Hero.HP*100/r.Hero.MaxHP
		}
		return total
	}
	now := -1
	for _, id := range slices.Clone(p.Skills) {
		s := SkillByID(id)
		if !p.canImprint(s) || slices.Contains(p.Looked, id) {
			continue
		}
		p.Looked = append(p.Looked, id)
		if now < 0 {
			now = score(p.Loadout)
		}
		l := p.Loadout
		l[PieceFor(s)] = id
		if then := score(l); then > now {
			now = then
			p.imprint(s)
		}
	}
	for i := range Pieces {
		for _, gem := range p.gems() {
			if scrap, raw := p.GemPrice(gem, i); p.GemIn(i) == nil && p.Scrap >= scrap && p.Raw[gem.ID] >= raw {
				p.equipGem(gem, i)
			}
		}
	}
}

// trace is called after every run, to look at single journeys.
var trace func(r *Run, p *Profile)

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
	p.Difficulty = b.level
	out := journey{visits: map[string]int{}, losses: map[string]int{}, left: map[string]int{}}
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
		had, knew := p.Gold, len(p.Skills)
		if buys && *upgraded {
			for _, id := range p.Loadout {
				if s := SkillByID(id); p.Loose(s) && p.upgradeNeeds(s) == "" {
					p.upgrade(s)
				}
			}
		}
		if buys {
			p.spend()
		}
		a := p.goal()
		if b.grows {
			b.tries(p, a)
		}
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
				act.fighting += frame
			}
			g.Update(player.press(r), frame)
		}
		out.runs++
		act.lost += one(r.Outcome != Won)
		act.hp += r.Hero.HP * 100 / r.Hero.MaxHP
		if trace != nil {
			trace(r, p)
		}
		out.visits[a.ID]++
		out.losses[a.ID] += one(r.Outcome != Won)
		out.left[a.ID] += r.Hero.HP * 100 / r.Hero.MaxHP
		if r.Outcome != Won {
			out.lost++
		}
		if p.Day.Over() {
			before := p.Supplies
			g.sleep(func() {}) // whatever happens in the village meanwhile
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
		for i := len(p.Errands) - 1; i >= 0; i-- { // what hangs there next is not done
			if asks && p.Errands[i].Done() {
				p.collect(i)
			}
		}
		act.runs++
		act.gold += p.Gold - had
		act.skills += len(p.Skills) - knew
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

// spend improves and raises the pieces in turn and buys Star Crumbs every night.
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
	for p.Rarity() && p.Day.Sold < crumbsANight && p.Gold >= CrumbPrice+SupplyPrice*20 {
		p.Gold, p.Crumbs, p.Day.Sold = p.Gold-CrumbPrice, p.Crumbs+1, p.Day.Sold+1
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

var (
	journeys = flag.Int("journeys", 40, "players of each kind for the pace")
	upgraded = flag.Bool("upgraded", false, "whoever goes to the smith has him make skills better, too")
	level    = flag.String("level", Normal, "difficulty for the pace, Easy or Normal")
)

// How long the acts take and how often they bring something new:
//
//	go test ./core -run Pace -search -v
func TestPace(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	players := *journeys
	acts := closings()
	everybody := append([]bot{casual}, bots...)
	for i := range 3 * len(everybody) {
		b, asks, buys := everybody[i/3], i%3 > 0, i%3 > 1
		b.level, b.grows, b.knows = *level, buys, true
		t.Run(b.name+[]string{"", ", with quests", ", with quests and the smith"}[i%3], func(t *testing.T) {
			t.Parallel()
			var all journey
			finished, stays := 0, make([][]stay, len(acts))
			visits, losses, left := map[string]int{}, map[string]int{}, map[string]int{}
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
					losses[id] += j.losses[id]
					left[id] += j.left[id]
				}
			}
			mean := func(n int) float64 { return float64(n) / float64(players) }
			t.Logf("%d of %d finished, %.1f runs, %.1f lost, %.0f min of fights, %.1f skills found, %.0f gold left",
				finished, players, mean(all.runs), mean(all.lost), all.fighting.Minutes()/float64(players), mean(all.skills), mean(all.gold))
			t.Logf("%.1f pieces raised", mean(all.common))
			t.Logf("%.1f nights with %.1f supplies found", mean(all.nights), mean(all.gifts))
			t.Logf("%.1f runs without anything new, at most %d in a row", mean(all.plain), all.dry)
			for i, all := range stays {
				runs, waited, most, rank := 0, 0, 0, 0
				var sum stay
				for _, s := range all {
					sum.lost, sum.hp, sum.skills, sum.gold = sum.lost+s.lost, sum.hp+s.hp, sum.skills+s.skills, sum.gold+s.gold
					sum.fighting += s.fighting
					runs, waited, most, rank = runs+s.runs, waited+s.waited, max(most, s.waited), rank+s.rank
				}
				n := float64(max(len(all), 1))
				t.Logf("%-15s %2d finished, %4.1f runs, %.1f of them for the rank, at most %d, rank %4.1f at the end, %4.1f lost, %4.1f min, %2.0f%% HP left, %4.1f skills, %5.0f gold",
					acts[i].name, len(all), float64(runs)/n, float64(waited)/n, most, float64(rank)/n,
					float64(sum.lost)/n, sum.fighting.Minutes()/n, float64(sum.hp)/float64(max(runs, 1)), float64(sum.skills)/n, float64(sum.gold)/n)
			}
			for _, a := range Places() {
				t.Logf("%-20s %4.1f runs, %2.0f%% lost, %2d%% HP left", a.Place, mean(visits[a.ID]),
					float64(100*losses[a.ID])/float64(max(visits[a.ID], 1)), left[a.ID]/max(visits[a.ID], 1))
			}
		})
	}
}
