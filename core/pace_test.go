package core

import (
	"math/rand/v2"
	"slices"
	"testing"
	"time"
)

// journey is how a simulated player gets through a whole act, from a new game to
// the victory in its finale.
type journey struct {
	runs, lost  int
	fighting    time.Duration
	plain, dry  int            // runs that brought nothing new, and the most of them in a row
	visits      map[string]int // runs for each area
	skills      int            // found on the way
	gold        int            // left at the end, only supplies are bought
	reachedDawn bool
}

// journeyMost is where a player who is stuck gives up.
const journeyMost = 90

// journey lets b always go where the story goes on, or else where the most is to
// be won. It keeps the first skills, so real players have it easier.
func (b *bot) journey(seed uint64) journey {
	g := NewGame(Options{})
	g.rng = rand.New(rand.NewPCG(seed, 11))
	p := &g.Profile
	out := journey{visits: map[string]int{}}
	owned, dry := len(p.Skills), 0
	for !out.reachedDawn && out.runs < journeyMost {
		a := p.goal()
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
			if !r.Between() {
				out.fighting += frame
			}
			g.Update(player.play(&r.Hero, &r.Enemy.Fighter, frame), frame)
		}
		out.runs++
		out.visits[a.ID]++
		if r.Outcome != Won {
			out.lost++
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
		out.reachedDawn = a.Duel && r.Outcome == Won
	}
	out.skills, out.gold = len(p.Skills)-owned, p.Gold
	return out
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

// How long the act takes and how often it brings something new:
//
//	go test ./core -run Pace -search -v
func TestPace(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	const players = 40
	for _, b := range bots {
		t.Run(b.name, func(t *testing.T) {
			t.Parallel()
			var all journey
			finished, visits := 0, map[string]int{}
			for seed := range uint64(players) {
				j := b.journey(seed)
				if j.reachedDawn {
					finished++
				}
				all.runs += j.runs
				all.lost += j.lost
				all.fighting += j.fighting
				all.plain += j.plain
				all.dry = max(all.dry, j.dry)
				all.skills += j.skills
				all.gold += j.gold
				for id, n := range j.visits {
					visits[id] += n
				}
			}
			mean := func(n int) float64 { return float64(n) / players }
			t.Logf("%d of %d finished, %.1f runs, %.1f lost, %.0f min of fights, %.1f skills found, %.0f gold left",
				finished, players, mean(all.runs), mean(all.lost), all.fighting.Minutes()/players, mean(all.skills), mean(all.gold))
			t.Logf("%.1f runs without anything new, at most %d in a row", mean(all.plain), all.dry)
			for _, a := range Places() {
				t.Logf("%-14s %4.1f runs", a.Place, mean(visits[a.ID]))
			}
		})
	}
}
