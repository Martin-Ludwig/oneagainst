package core

import (
	"cmp"
	"flag"
	"fmt"
	"maps"
	"math/rand/v2"
	"runtime"
	"slices"
	"strings"
	"sync"
	"testing"
	"time"
)

var (
	buildsIn    = flag.String("in", "", "only the areas with this in their id, for -run Builds")
	buildsCount = flag.Int("builds", 4000, "how many builds each area is tried with, for -run Builds")
	buildsBot   = flag.Int("bot", 1, "who plays them: 0 slow, 1 average, 2 good")
)

// tally sums up how builds did.
type tally struct {
	tries, wins int
	fights      int
	fighting    time.Duration
	uses        int // of the skill in question
}

func (t *tally) add(o tally) {
	t.tries += o.tries
	t.wins += o.wins
	t.fights += o.fights
	t.fighting += o.fighting
	t.uses += o.uses
}

func (t *tally) rate() float64 { return 100 * float64(t.wins) / float64(max(t.tries, 1)) }

func (t *tally) perFight() float64 { return t.fighting.Seconds() / float64(max(t.fights, 1)) }

// tried is a build with what came of it.
type tried struct {
	l Loadout
	tally
	uses [len(Loadout{})]int
}

// playBuild lets b play the area with the loadout some times and counts how often each
// skill is used.
func (b *bot) playBuild(a Area, l Loadout, seeds int) tried {
	out := tried{l: l}
	for seed := range uint64(seeds) {
		var last *Move
		age := time.Duration(-1)
		f := fights{}
		r := b.run(a, l, seed, func(r *Run) {
			f.fighting += frame
			if m := r.Hero.Last.Move; m != nil && (m != last || r.Hero.Last.Age < age) {
				if i := slices.Index(l[:], m.Skill.ID); i >= 0 {
					out.uses[i]++
				}
			}
			last, age = r.Hero.Last.Move, r.Hero.Last.Age
		})
		out.tries++
		out.fights += r.Stage
		out.fighting += f.fighting
		if r.Outcome == Won {
			out.wins++
		}
	}
	return out
}

// playAll plays every build on all cores.
func (b *bot) playAll(a Area, builds []Loadout, seeds int) []tried {
	out := make([]tried, len(builds))
	var wg sync.WaitGroup
	next := make(chan int)
	for range runtime.NumCPU() {
		wg.Go(func() {
			for i := range next {
				c := *b
				out[i] = c.playBuild(a, builds[i], seeds)
			}
		})
	}
	for i := range builds {
		next <- i
	}
	close(next)
	wg.Wait()
	return out
}

// choices are the skills that can be found before the boss of a is beaten, by kind.
func choices(a Area) map[string][]string {
	known := before(a)
	l := knowing(teachers, func(id string) bool { return slices.ContainsFunc(known, func(k Area) bool { return k.ID == id }) })
	out := map[string][]string{}
	for _, s := range Skills {
		found := s.Set == a.ID || slices.ContainsFunc(known, func(k Area) bool { return k.ID == s.Set })
		if found && s.ready(l) {
			out[s.Kind()] = append(out[s.Kind()], s.ID)
		}
	}
	return out
}

// gives reports whether anything about s puts the status on someone.
func (s *Skill) gives(st Status) bool {
	fits := func(e Effect) bool { return e.Do == doApply && e.Status == st }
	for _, p := range []*Passive{s.Passive, s.Lasting} {
		if p != nil && slices.ContainsFunc(p.Effects, fits) {
			return true
		}
	}
	return slices.ContainsFunc(s.Stages, func(m Move) bool {
		return m.Gives(st) || m.Follow != nil && slices.ContainsFunc(m.Follow.Effects, fits)
	})
}

// someBuilds are up to count different builds: all there are, or a random choice of them.
func someBuilds(of map[string][]string, kinds [len(Loadout{})]string, count int) []Loadout {
	rng := rand.New(rand.NewPCG(5, 5))
	all := 1
	for _, kind := range kinds {
		all *= len(of[kind])
	}
	if all > 50*count { // too many to list them
		builds := make([]Loadout, count)
		for i := range builds {
			for k, kind := range kinds {
				builds[i][k] = of[kind][rng.IntN(len(of[kind]))]
			}
		}
		return builds
	}
	builds := []Loadout{{}}
	for k, kind := range kinds {
		var more []Loadout
		for _, l := range builds {
			for _, id := range of[kind] {
				l[k] = id
				more = append(more, l)
			}
		}
		builds = more
	}
	rng.Shuffle(len(builds), func(i, j int) { builds[i], builds[j] = builds[j], builds[i] })
	return builds[:min(count, len(builds))]
}

// hardness is the power of the foes, in percent, at which about half of all builds win.
func (b *bot) hardness(a Area, builds []Loadout) int {
	low, high := 60, 600
	for high-low > 6 {
		mid := (low + high) / 2
		wins := 0
		for _, p := range b.playAll(tougher(a, mid), builds, 1) {
			wins += p.wins
		}
		if wins*2 > len(builds) {
			low = mid
		} else {
			high = mid
		}
	}
	return (low + high) / 2
}

// TestBuilds plays every area with random builds out of all skills that can be found
// until then. The foes hit so hard that half of the builds lose. It shows what every skill
// adds, how often it is used, and which pairs do better or worse together than their two
// skills alone:
//
//	go test ./core -run Builds -search -v -timeout 60m -in neon
func TestBuilds(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	const seeds = 3
	kinds := [len(Loadout{})]string{Auto, Heal, Elite, Support, Attack}
	for _, a := range Areas {
		if !strings.Contains(a.ID, *buildsIn) {
			continue
		}
		b := bots[*buildsBot]
		b.level = *level
		b.beaten = before(a)
		of := choices(a)
		builds := someBuilds(of, kinds, *buildsCount)
		power := b.hardness(a, builds[:min(400, len(builds))])
		results := b.playAll(tougher(a, power), builds, seeds)

		var all tally
		one, two := map[string]*tally{}, map[[2]string]*tally{}
		for _, p := range results {
			all.add(p.tally)
			for i, id := range p.l {
				if one[id] == nil {
					one[id] = &tally{}
				}
				with := p.tally
				with.uses = p.uses[i]
				one[id].add(with)
				for _, other := range p.l[i+1:] {
					k := [2]string{id, other}
					if two[k] == nil {
						two[k] = &tally{}
					}
					two[k].add(p.tally)
				}
			}
		}
		t.Logf("%s: %s player, foes at %d%%, %.0f%% win, %.1f s per fight", a.Place, b.name, power, all.rate(), all.perFight())
		for _, kind := range kinds {
			ids := slices.Clone(of[kind])
			slices.SortFunc(ids, func(a, b string) int { return cmp.Compare(one[b].rate(), one[a].rate()) })
			for _, id := range ids {
				o := one[id]
				t.Logf("  %-8s %-17s %+4.0f  %4.1f s  used %4.1f", kind, id, o.rate()-all.rate(), o.perFight(), float64(o.uses)/float64(o.fights))
			}
		}
		// The best of them again, against foes that hit harder still. Different builds should
		// be left at the top, and no skill in nearly all of them.
		slices.SortStableFunc(results, func(a, b tried) int { return cmp.Or(b.wins-a.wins, cmp.Compare(a.perFight(), b.perFight())) })
		var good []Loadout
		for _, p := range results[:(len(results)+9)/10] {
			good = append(good, p.l)
		}
		top := b.playAll(tougher(a, power*5/4), good, 8)
		slices.SortStableFunc(top, func(a, b tried) int { return cmp.Or(b.wins-a.wins, cmp.Compare(a.perFight(), b.perFight())) })
		top = top[:(len(top)+3)/4]
		often := map[string]int{}
		for i, p := range top {
			if i < 8 {
				t.Logf("  best: %v %.0f%%, %.1f s per fight", p.l, p.rate(), p.perFight())
			}
			for _, id := range p.l {
				often[id]++
			}
		}
		for _, kind := range kinds {
			ids := slices.Clone(of[kind])
			slices.SortFunc(ids, func(a, b string) int { return often[b] - often[a] })
			line := ""
			for _, id := range ids {
				if often[id] > 0 {
					line += fmt.Sprintf(" %s %d%%", id, 100*often[id]/len(top))
				}
			}
			t.Logf("  in the best: %s", line)
		}
		// What a skill with a link is worth next to one that brings the status for it.
		l := knowing(teachers, func(id string) bool { return slices.ContainsFunc(b.beaten, func(k Area) bool { return k.ID == id }) })
		for _, id := range slices.Sorted(maps.Keys(one)) {
			s := SkillByID(id).under(l)
			for _, m := range s.Stages {
				if m.Link == nil {
					continue
				}
				var with tally
				var names []string
				for other := range one {
					o := two[[2]string{id, other}]
					if o == nil {
						o = two[[2]string{other, id}]
					}
					if o != nil && SkillByID(other).under(l).gives(m.Link.If.Status) {
						with.add(*o)
						names = append(names, other)
					}
				}
				slices.Sort(names)
				t.Logf("  link %-15s %+4.0f, %+4.0f with %v", id, one[id].rate()-all.rate(), with.rate()-all.rate(), names)
			}
		}
		// More than the sum of both. Few tries make noise, so they count less.
		type pair struct {
			ids  [2]string
			more float64
		}
		var pairs []pair
		for k, o := range two {
			if o.tries < 30 {
				continue
			}
			pairs = append(pairs, pair{k, o.rate() - one[k[0]].rate() - one[k[1]].rate() + all.rate()})
		}
		slices.SortFunc(pairs, func(a, b pair) int { return cmp.Compare(b.more, a.more) })
		for i, p := range pairs {
			if i < 12 || i >= len(pairs)-6 {
				t.Logf("  %-17s + %-17s %+4.0f", p.ids[0], p.ids[1], p.more)
			}
		}
	}
}
