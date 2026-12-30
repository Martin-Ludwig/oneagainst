package core

import (
	"flag"
	"fmt"
	"maps"
	"os"
	"slices"
	"strings"
	"testing"
	"time"
)

// What every act has to keep, whatever is in it. tools/act.py runs these.

var (
	tune   = flag.Bool("tune", false, "look for the numbers with which the areas chosen with -in are fair")
	update = flag.Bool("update", false, "write new keys into testdata/keys.txt")
)

// The aims of a fair area, wins of 60 on the usual road, on the hard one and on either.
const (
	fairRuns   = 60
	fairEasy   = 55 // every kind of player on Easy
	fairNormal = 54 // average and good players on Normal
	bossShort  = 18 // seconds for average players
	bossLong   = 40
	duelLong   = 50 // for a finale, which has no way before it
)

// measured is what the bots reached in an area.
type measured struct {
	easy, normal, hard int     // the worst count of wins, the last one on the hard road on Normal
	slow               int     // slow players on Normal, only to know
	short              float64 // seconds the boss has to last, less if it never attacks
	boss, long         float64 // seconds on Normal, and how many it may be
}

func (m measured) fair() bool {
	return m.easy >= fairEasy && m.normal >= fairNormal && m.hard >= fairNormal && m.boss >= m.short && m.boss <= m.long
}

func (m measured) String() string {
	return fmt.Sprintf("easy %d, normal %d, hard road %d of %d, boss %.0f s (slow players on normal: %d)", m.easy, m.normal, m.hard, fairRuns, m.boss, m.slow)
}

func gauge(a Area) measured {
	m := measured{easy: fairRuns, normal: fairRuns, hard: fairRuns, long: bossLong, short: bossShort}
	if a.Boss.peaceful {
		m.short = 0
	}
	if a.Duel {
		m.long = duelLong
	}
	for i, b := range bots {
		b.knows = true
		wins := func(level string, drifts bool) (n int, boss float64) {
			b.level, b.drifts = level, drifts
			var long time.Duration
			met := 0
			for seed := range uint64(fairRuns) {
				f := b.explore(a, defaultLoadout, seed)
				n += one(f.won)
				if f.stages == a.Stages {
					long, met = long+f.boss, met+1
				}
			}
			return n, long.Seconds() / float64(max(met, 1))
		}
		easy, _ := wins(Easy, false)
		normal, boss := wins(Normal, false)
		m.easy = min(m.easy, easy)
		if i == 0 {
			m.slow = normal
			continue
		}
		if i == 1 {
			m.boss = boss
		}
		m.normal = min(m.normal, normal)
		if len(a.Forks.Before) > 0 {
			hard, _ := wins(Normal, true)
			m.hard = min(m.hard, hard)
		}
	}
	return m
}

// scaled is the area with other numbers, in percent.
func scaled(a Area, power, bossPower, bossHP int) Area {
	set := *a.Set
	set.Enemies, a.Guests = slices.Clone(set.Enemies), slices.Clone(a.Guests)
	for _, all := range [][]EnemyKind{set.Enemies, a.Guests} {
		for i := range all {
			all[i].Power = all[i].Power * power / 100
		}
	}
	set.Boss.Power, set.Boss.HP = set.Boss.Power*bossPower/100, set.Boss.HP*bossHP/100
	a.Set = &set
	return a
}

// actOf is the act that brought an area, nil for the older ones.
func actOf(a Area) *Act {
	for i := range acts {
		if slices.ContainsFunc(acts[i].areas(), func(b Area) bool { return b.ID == a.ID }) {
			return &acts[i]
		}
	}
	return nil
}

func (a *Act) areas() []Area { return slices.Concat(a.World.places(), a.Areas) }

// chosen are the areas of -in, or those of the newest act.
func chosenAreas(t *testing.T) []Area {
	if *buildsIn == "" {
		return acts[len(acts)-1].areas()
	}
	var places []Area
	for _, id := range strings.Split(*buildsIn, ",") {
		if i := slices.IndexFunc(Worlds, func(w World) bool { return w.ID == id }); i >= 0 {
			places = append(places, Worlds[i].places()...)
			continue
		}
		places = append(places, slices.DeleteFunc(Places(), func(a Area) bool { return a.ID != id })...)
	}
	if len(places) == 0 {
		t.Fatalf("no area has the id %q", *buildsIn)
	}
	return places
}

// The newest act is fair, or the areas chosen with -in. With -tune it says which numbers would be.
// The bots have only the first skills, so what the foes add for better equipment is left out.
// Whether that fits is what TestPace looks at.
func TestActIsFair(t *testing.T) {
	was := maps.Clone(strengths)
	t.Cleanup(func() { strengths = was })
	for level, s := range strengths {
		s.later = 0
		strengths[level] = s
	}
	for _, a := range chosenAreas(t) {
		if a.Told { // nobody can lose there
			continue
		}
		t.Run(a.ID, func(t *testing.T) {
			t.Parallel()
			m := gauge(a)
			if t.Logf(a.ID+" as it is: %v", m); m.fair() {
				return
			}
			if !*tune {
				t.Errorf("not fair, want easy %d, normal and hard road %d, boss %.0f to %.0f s", fairEasy, fairNormal, m.short, m.long)
				return
			}
			hp := 100
			if m.boss < m.short || m.boss > m.long {
				hp = int(100 * 24 / max(m.boss, 1))
			}
			for _, power := range []int{115, 108, 100, 94, 88, 82, 76, 70} {
				b := scaled(a, power, power, hp)
				if m := gauge(b); m.fair() {
					t.Logf("fair with: boss HP %d, power %d; foes %s: %v", b.Boss.HP, b.Boss.Power, powers(b), m)
					return
				}
			}
			t.Error("no power makes it fair, the rule itself is too hard, too easy or too long")
		})
	}
}

// No challenge of an act comes by the way, and those that need only a good hand can be done.
// The others belong to the rule of the act and are tested with it.
func TestActChallenges(t *testing.T) {
	const runs = 40
	for _, a := range chosenAreas(t) {
		for _, c := range a.Challenges {
			if c.Key == bossKey {
				continue
			}
			t.Run(a.ID+"/"+c.Key, func(t *testing.T) {
				t.Parallel()
				done := func(b bot) (n int) {
					b.beaten, b.knows, b.level = Places(), true, Normal // the goals are made for it
					for seed := range uint64(runs) {
						n += one(b.run(a, defaultLoadout, seed).game.Profile.Done(a, c))
					}
					return n
				}
				average, good, usual := done(bots[1]), done(bots[2]), done(trying)
				t.Logf("%-40s average %2d, good %2d, casual %2d of %d, hard %v", c.Goal.Text, average, good, usual, runs, c.Goal.Hard)
				if usual < runs/4 && !c.Goal.Hard && slices.Contains([]string{"perfects", "healthy", "time"}, c.Key) {
					t.Errorf("%q is not marked as hard, but a casual player who goes for it did it in only %d of %d runs", c.Goal.Text, usual, runs)
				}
				if average > runs*9/10 {
					t.Errorf("%q happens by the way", c.Goal.Text)
				}
				if good < 4 && slices.Contains([]string{"perfects", "healthy", "time"}, c.Key) {
					t.Errorf("%q is hardly possible, good players did it in %d of %d runs", c.Goal.Text, good, runs)
				}
			})
		}
	}
}

func powers(a Area) string {
	var all []string
	for _, k := range slices.Concat(a.Enemies, a.Guests) {
		all = append(all, fmt.Sprintf("%s %d", k.ID, k.Power))
	}
	return strings.Join(all, ", ")
}

// Saved games know everything by its key. A key that was released stays for ever.
// New ones are written down with: go test ./core -run TestKeysStay -update
func TestKeysStay(t *testing.T) {
	const file = "testdata/keys.txt"
	var keys []string
	add := func(kind string, all ...string) {
		for _, k := range all {
			keys = append(keys, kind+" "+k)
		}
	}
	for _, s := range Sets {
		add("set", s.ID)
	}
	for _, s := range Skills {
		add("skill", s.ID)
	}
	for _, g := range Gems {
		add("gem", g.ID)
	}
	for _, f := range finds {
		add("find", f.Key)
	}
	for _, s := range everyScene() {
		add("scene", s.Key)
		for _, slide := range s.Slides {
			for _, c := range slices.Concat(slide.Choices, asked(slide)) {
				add("choice", slide.Asks+"/"+strings.ToLower(c))
			}
		}
	}
	for _, w := range Worlds {
		add("world", w.ID)
		for _, a := range w.Achievements {
			add("achievement", w.ID+"/"+a.Key)
		}
		for _, q := range w.Host {
			add("quest", q.Key)
		}
		for _, s := range w.Spots {
			add("spot", w.ID+"/"+s.Key)
		}
		for _, a := range w.places() {
			add("area", a.ID)
			for _, c := range a.Challenges {
				add("challenge", a.ID+"/"+c.Key)
			}
		}
	}
	slices.Sort(keys)
	keys = slices.Compact(keys)
	old, _ := os.ReadFile(file)
	known := strings.Fields(strings.ReplaceAll(string(old), " ", "\x00"))
	for i, k := range known {
		known[i] = strings.ReplaceAll(k, "\x00", " ")
		if !slices.Contains(keys, known[i]) {
			t.Errorf("%q is gone, but saved games have it", known[i])
		}
	}
	missing := slices.DeleteFunc(slices.Clone(keys), func(k string) bool { return slices.Contains(known, k) })
	if len(missing) == 0 {
		return
	}
	if !*update {
		t.Errorf("new keys, write them down with -update: %s", strings.Join(missing, ", "))
		return
	}
	all := append(known, missing...)
	slices.Sort(all)
	if err := os.WriteFile(file, []byte(strings.Join(all, "\n")+"\n"), 0o644); err != nil {
		t.Fatal(err)
	}
}

// asked are the two answers of a slide whose answer is kept.
func asked(s Slide) []string {
	if s.Asks == "" || s.Other == "" {
		return nil
	}
	return []string{s.Button, s.Other}
}

// TestScript writes down every word that is said in an act, in the order in which a player
// hears it: go test ./core -run TestScript -v -in <world or area>
func TestScript(t *testing.T) {
	if *buildsIn == "" {
		t.Skip("only with -in")
	}
	for _, a := range acts {
		if a.World.ID != *buildsIn && (a.Sequel == nil || a.Sequel.Area != *buildsIn) {
			continue
		}
		fmt.Print(script(&a))
	}
}

func script(a *Act) string {
	var out strings.Builder
	say := func(title string, lines ...string) {
		lines = slices.DeleteFunc(slices.Clone(lines), func(l string) bool { return l == "" })
		if len(lines) > 0 {
			fmt.Fprintf(&out, "\n## %s\n%s\n", title, strings.Join(lines, "\n"))
		}
	}
	scene := func(title string, s Scene) {
		var lines []string
		for _, slide := range s.Slides {
			lines = append(append(lines, "["+slide.Key+"]"), slide.Lines...)
			lines = append(lines, slide.Reply...)
			for _, l := range slices.Concat(slide.Again, slide.Looks) {
				lines = append(lines, "("+l.Label+") "+l.Line)
			}
			for _, b := range append(slices.Clone(slide.Choices), slide.Other, slide.Button) {
				if b != "" {
					lines = append(lines, "> "+b)
				}
			}
		}
		say(title, lines...)
	}
	w, areas, host, spots := &a.World, a.World.places(), a.World.Host, a.World.Spots
	if a.Sequel != nil {
		areas, host, spots = a.Areas, a.Host, a.Spots
		scene("Arrival", a.Sequel.Scene)
	} else {
		say("Aims", append(append([]string{w.Aims.Fly, w.Aims.Find, w.Aims.Last}, w.Aims.Each...), w.Aims.Fight, w.Aims.Done)...)
		scene("Arrival", w.Arrival)
	}
	for _, area := range areas {
		if w.ends(area.ID) {
			scene("Before the last fight", w.Meeting)
		}
		scene(area.Place+": opening", area.Opening)
		say(area.Place+": first foe", area.Hails...)
		if area.Forks.Line != "" {
			say(area.Place+": fork "+strings.Join(area.Forks.Names[:], " / "), area.Forks.Line)
		}
		scene(area.Place+": in the middle", area.Midway.Scene)
		say(area.Place+": before the boss", area.Words...)
		for _, c := range area.Challenges {
			say(area.Place+": challenge "+c.Key, c.Goal.Text)
		}
		for _, f := range a.Finds {
			if f.Area == area.ID {
				say("Find: "+f.Name, append([]string{f.Clue}, f.Lines...)...)
			}
		}
		for _, s := range a.Visits {
			if s.After == area.ID {
				scene("On board after "+area.Place, s)
			}
		}
	}
	for _, q := range host {
		say("Request of "+q.Who, append(append([]string{q.Line, q.Task.Text}, q.Asks...), append([]string{"-- done --"}, q.Thanks...)...)...)
	}
	for _, s := range spots {
		if s.Stop != nil {
			say("By the road: "+s.Name, append([]string{s.Stop.Hint, s.Stop.Text}, append(s.Stop.More, s.Stop.Later)...)...)
		}
		say("In "+s.Name, s.Lines...)
		for _, n := range s.News {
			say("In "+s.Name+" after "+n.After, n.Lines...)
		}
	}
	for _, n := range a.Gossip {
		say("In Highbough after "+n.After, n.Lines...)
	}
	for title, lines := range map[string][]lineOfDay{"Evening": a.Evenings, "Morning": a.Mornings} {
		for _, l := range lines {
			say(title, l.Lines...)
		}
	}
	for _, set := range slices.Sorted(maps.Keys(a.Tins)) {
		say("Tin", a.Tins[set])
	}
	for _, g := range a.Gems {
		say("Gem "+g.Stone, g.Talk)
	}
	for _, g := range w.Achievements {
		say("Achievement", g.Name+": "+g.Text)
	}
	for _, g := range a.Guide {
		say("Guide", g.Name+": "+g.Text)
	}
	if a.Sequel != nil {
		scene("The end", a.Sequel.Home)
		if d := a.Sequel.Detour; d.When != nil {
			scene("The end: only for some, behind "+d.Behind, d.scene(a.Sequel))
		}
	} else {
		scene("The end", w.Ending)
	}
	scene("After the end", a.Last.Scene)
	return out.String()
}
