package core

import (
	"fmt"
	"math/rand/v2"
	"slices"
	"sync"
	"testing"
	"time"
)

// acresGame is a game after the first act, in front of the map.
func acresGame(t *testing.T, store Store) *Game {
	t.Helper()
	g := NewGame(Options{Store: store})
	g.Profile.Seen = append(g.Profile.Seen, ending.Key)
	for _, a := range Worlds[0].places() {
		g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
	}
	g.showTown()
	tap(t, g, textOptions)
	tap(t, g, textPrototypes)
	tap(t, g, textRoam)
	return g
}

// roaming is a trip over the free map.
func roaming(t *testing.T) (*Game, *Roam) {
	t.Helper()
	g := acresGame(t, nil)
	tap(t, g, textSetOut)
	r := g.Screen.(*Roam)
	r.listen(g)
	return g, r
}

// listen hears everybody out.
func (r *Roam) listen(g *Game) {
	for r.Speaking() {
		g.Update(Input{Confirm: true}, frame)
	}
}

// plead gives the trip these chapters. Whoever nobody asked for steps aside for them, as
// at the start of a real trip.
func (r *Roam) plead(jobs ...Job) {
	r.Jobs = jobs
	r.scatter(rand.New(rand.NewPCG(rand.Uint64(), 0)))
	r.arrange()
}

// send lets the hero go to a tile and wins every fight on the way at once.
func send(t *testing.T, g *Game, r *Roam, to Point) {
	t.Helper()
	for range 60 * 240 {
		if run, ok := g.Screen.(*Run); ok {
			run.Enemy.HP = 0
		} else if !r.Moving() && r.Burst == 0 {
			if r.path = r.route(to); len(r.path) == 0 {
				return
			}
		}
		g.Update(Input{}, frame)
	}
	t.Fatalf("the hero does not get to %v", to)
}

// act presses what the spot beside the hero offers and wins what comes of it.
func act(t *testing.T, g *Game, r *Roam, label string) {
	t.Helper()
	g.Update(Input{}, frame)
	if !r.Offers() || r.Buttons[0].Label != label {
		t.Fatalf("at %v there is no %q", r.At, label)
	}
	g.Update(Input{Confirm: true}, frame)
	r.listen(g)
	for range 60 * 30 {
		if run, ok := g.Screen.(*Run); ok {
			run.Enemy.HP = 0
		} else if r.Burst == 0 {
			r.listen(g)
			return
		}
		g.Update(Input{}, frame)
	}
	t.Fatal("the fight does not end")
}

func TestAcres(t *testing.T) {
	if len(acres) != 2*RoamH {
		t.Fatalf("%d rows", len(acres))
	}
	for y, row := range acres {
		if len(row) != RoamW {
			t.Fatalf("row %d has %d tiles", y, len(row))
		}
	}
	_, r := roaming(t)
	reaches := func(to Point) bool {
		path := r.route(to)
		return len(path) > 0 && away(path[len(path)-1], to) <= 2
	}
	for _, s := range r.Spots {
		if acres[s.At.Y][s.At.X] == '#' {
			t.Errorf("the place at %v is shut", s.At)
		}
		inside := s.At == roamFires[2] || s.Kind == Fort
		if reaches(s.At) == inside {
			t.Errorf("with the gates shut, reaching %v is %v", s.At, inside)
		}
	}
	r.Phase = OnQuests
	for _, s := range roamGuards {
		r.Done = append(r.Done, s.At)
	}
	for c := range 3 { // everybody and everything at once
		var jobs []Job
		for z := range roamZones {
			jobs = append(jobs, Job{Zone: z, Chapter: c, Step: JobOpen}, Job{Zone: z, Chapter: c, Step: JobDone})
		}
		r.plead(jobs...)
		for _, s := range r.Spots {
			if acres[s.At.Y][s.At.X] == '#' || !reaches(s.At) {
				t.Errorf("chapter %d: nobody gets to what is at %v", c, s.At)
			}
		}
		for y := range int32(RoamH) {
			for x := range int32(RoamW) {
				if p := (Point{x, y}); r.free(p) && p != r.At && !reaches(p) {
					t.Errorf("nobody gets to %v", p)
				}
			}
		}
	}
}

// help does everything for one job.
func (r *Roam) solve(t *testing.T, g *Game, i int) {
	t.Helper()
	job := &r.Jobs[i]
	z, c := job.zone(), job.chapter()
	send(t, g, r, z.Home)
	act(t, g, r, textTalk)
	for range 200 {
		at, ok := r.aim(job)
		if !ok || job.Step != JobOpen {
			break
		}
		if c.Kind == Hunt {
			at = r.meadowed(at)
		}
		send(t, g, r, at)
		if c.Kind == Beat || c.Kind == Halt {
			act(t, g, r, TextFightFoe)
		}
		r.listen(g)
	}
	if job.Step == JobBack {
		send(t, g, r, z.Home)
		act(t, g, r, textTalk)
	}
	if job.Step != JobDone {
		t.Fatalf("%s is not done: %+v", c.Goal, job)
	}
}

func TestRoamFromStartToChest(t *testing.T) {
	for chapter := range 3 {
		g, r := roaming(t)
		p := &g.Profile
		gold, scrap, rank := p.Gold, p.Scrap, p.Rank*1000+p.XP
		first := chapter % 2
		r.plead(Job{Zone: first, Chapter: chapter}, Job{Zone: first + 1, Chapter: chapter}, Job{Zone: first + 2, Chapter: chapter})
		send(t, g, r, Point{28, 28})
		act(t, g, r, TextFightFoe)
		send(t, g, r, roamFort)
		act(t, g, r, textRead)
		g.Update(Input{Back: true}, frame) // the map
		for i := range r.Jobs {
			r.solve(t, g, i)
		}
		send(t, g, r, roamFort)
		act(t, g, r, TextFightFoe)
		act(t, g, r, textOpen)
		wait(g, ChestOpens)
		if r.Outcome != Won {
			t.Error("the trip does not end")
		}
		if want := 1 + r.Beaten/foesPerLevel + tasksPerTrip; r.Level != want {
			t.Errorf("level %d, want %d", r.Level, want)
		}
		if got := p.Gold - gold; got != 5*stepGold+chestGold {
			t.Errorf("%d gold", got)
		}
		if got := p.Scrap - scrap; got != 5*stepScrap+chestScrap {
			t.Errorf("%d scrap", got)
		}
		if p.Rank*1000+p.XP <= rank || p.Acres.Trip != nil || p.Acres.Chests != 1 {
			t.Errorf("rank %d with %d, %+v", p.Rank, p.XP, p.Acres)
		}
		g.Update(Input{}, frame)
		tap(t, g, textContinue)
		for range chestTins {
			pack, ok := g.Screen.(*Pack)
			if !ok {
				t.Fatalf("instead of a lunch tin there is %T", g.Screen)
			}
			pack.open()
			pack.back()
		}
		if m, ok := g.Screen.(*AcresGate); !ok || m.Trip != nil {
			t.Error("the way back leads somewhere else")
		}
	}
}

// A chapter comes once, then the next one, and the areas take turns.
func TestAcresStory(t *testing.T) {
	g := acresGame(t, nil)
	told := g.Profile.Acres.Told
	for trip := range 12 {
		tr := g.newTrip(&Weathers[0], false)
		for _, j := range tr.Jobs {
			set := j.zone().Set
			if told[set] < 3 && j.Chapter != told[set] {
				t.Errorf("trip %d tells chapter %d of %s after %d", trip, j.Chapter, set, told[set])
			}
			told[set] = min(told[set]+1, 3)
		}
	}
	for _, z := range roamZones {
		if told[z.Set] != 3 {
			t.Errorf("%s: %d chapters after twelve trips", z.Set, told[z.Set])
		}
	}
}

// What a neighbour does for the hero.
func TestAcresHelp(t *testing.T) {
	g, r := roaming(t)
	r.Phase = OnQuests
	count := func(kind SpotKind) (n int) {
		for _, s := range r.Spots {
			if s.Kind == kind {
				n++
			}
		}
		return n
	}
	r.plead(Job{Zone: 0}, Job{Zone: 1}, Job{Zone: 3})
	doors, fires := count(Door), count(Campfire)
	for i := range r.Jobs {
		r.finish(&r.Jobs[i])
		r.listen(g)
	}
	if doors != 0 || count(Door) != 2 || count(Campfire) != fires+1 {
		t.Errorf("%d doors and %d fires", count(Door), count(Campfire))
	}
	for f, set := range fieldSets {
		if set == "neon" && r.Groups[f] != 0 {
			t.Errorf("field %d still has foes", f)
		}
	}
	r.place(roamDoors[0])
	act(t, g, r, textGoThrough)
	if away(r.At, roamDoors[1]) > 2 {
		t.Errorf("the door leads to %v", r.At)
	}
	r.plead(Job{Zone: 2, Step: JobDone})
	r.Phase = AtLastFoe
	harder, _ := r.harder()
	r.last(&RoamSpot{Kind: Fort, At: roamFort, Foe: gavel})
	if hp := r.foes[0].HP; hp >= gavel.HP*harder/100*(100-ghostsTire+1)/100 {
		t.Errorf("the last foe has %d HP", hp)
	}
}

// Whoever wants a foe to be stopped is happy after so many interrupts.
func TestRoamHalt(t *testing.T) {
	g, r := roaming(t)
	r.Phase = OnQuests
	r.plead(Job{Zone: 1, Step: JobOpen})
	at := r.Jobs[0].chapter().At
	for _, s := range roamGuards {
		r.Done = append(r.Done, s.At)
	}
	r.arrange()
	r.place(at)
	g.Update(Input{}, frame)
	g.Update(Input{Confirm: true}, frame)
	wait(g, BurstShown+2*frame)
	run := g.Screen.(*Run)
	run.Hero.Deeds.Stopped = 2
	g.Update(Input{}, frame)
	if run.Outcome != Fighting || run.Twist.Text == "" {
		t.Error("two are enough, or nobody counts")
	}
	run.Hero.Deeds.Stopped = 3
	wait(g, backAfter+4*frame)
	if g.Screen != Screen(r) || r.Jobs[0].Step != JobDone || !r.Speaking() {
		t.Errorf("after three the job is %+v", r.Jobs[0])
	}
}

func TestWeather(t *testing.T) {
	for i := range Weathers {
		w := &Weathers[i]
		for _, s := range []Status{Poison, Burn, Shield, Ally, Rage} {
			alive := func(w *Weather) (d time.Duration) {
				f := Fighter{Weather: w, HP: 1000, MaxHP: 1000, Power: 100}
				for f.give(s, 1, &f); f.Has(s) > 0; d += frame {
					f.pass(s, frame)
				}
				return d
			}
			plain, now := alive(nil), alive(w)
			twice := slices.Contains(w.Longer, s)
			if long := now > plain*19/10; long != twice {
				t.Errorf("%s: %v lasts %v instead of %v", w.Name, s, now, plain)
			}
		}
	}
}

// The chest has a skill sooner or later, never one twice, and packs never have it.
func TestChestSkills(t *testing.T) {
	g := acresGame(t, nil)
	p := &g.Profile
	most, since := 0, 0
	for range 200 {
		w := &Weathers[0]
		before := p.ChestChance(w)
		h := g.openChest(g.newTrip(w, false))
		since++
		if h.Skill != nil {
			if before == 0 || !h.Skill.ChestSkill() {
				t.Errorf("%s with a chance of %d", h.Skill.ID, before)
			}
			most, since = max(most, since), 0
		}
	}
	for _, w := range Weathers {
		for _, id := range w.Skills {
			if n := len(slices.DeleteFunc(slices.Clone(p.Skills), func(s string) bool { return s != id })); n != 1 {
				t.Errorf("the player has %s %d times after 200 chests", id, n)
			}
			if p.lots(SkillByID(id), someday()) != 0 {
				t.Errorf("%s is in a pack", id)
			}
		}
	}
	if most > 20 {
		t.Errorf("%d chests until a skill", most)
	}
}

// A trip goes on where the player left it, and the places of things stay.
func TestTripIsSaved(t *testing.T) {
	store := &memStore{}
	g := acresGame(t, store)
	tap(t, g, textSetOut)
	r := g.Screen.(*Roam)
	r.listen(g)
	r.Phase = OnQuests
	r.plead(Job{Zone: 0, Step: JobOpen}, Job{Zone: 1}, Job{Zone: 2, Chapter: 2, Step: JobOpen})
	things := r.things(&r.Jobs[0])
	r.Jobs[0].Got, r.Jobs[0].Have = slices.Clone(things[:2]), 2 // one more may lie on the way
	r.arrange()
	r.HP, r.Level = 33, 4
	send(t, g, r, Point{24, 41})
	g.Update(Input{Back: true}, frame)
	at := r.At

	g = NewGame(Options{Store: store})
	g.showAcres()
	tap(t, g, textContinue)
	r = g.Screen.(*Roam)
	if r.At != at || r.HP != 33 || r.Level != 4 || r.MaxHP != heroHP+3*heroHPPerLevel || !slices.Equal(r.things(&r.Jobs[0]), things) {
		t.Errorf("the trip goes on at %v with %d HP on level %d", r.At, r.HP, r.Level)
	}
	left := 0
	for _, s := range r.Spots {
		if s.Kind == Thing && s.task == 0 {
			left++
		}
	}
	if left != 5-len(r.Jobs[0].Got) || left > 3 {
		t.Errorf("%d stones are left", left)
	}
	g.Update(Input{Back: true}, frame)
	tap(t, g, textStartOver)
	if g.Profile.Acres.Trip == nil {
		t.Error("nobody asked")
	}
	tap(t, g, textConfirm)
	if g.Profile.Acres.Trip != nil {
		t.Error("the old trip is still there")
	}
	g.Profile.Acres.Trip = &Trip{Sky: "snow"}
	g.Profile.mend()
	if g.Profile.Acres.Trip != nil {
		t.Error("a broken trip goes on")
	}
}

func TestRoamDefeat(t *testing.T) {
	g, r := roaming(t)
	for fires := 2; fires >= -1; fires-- {
		send(t, g, r, Point{28, 28})
		g.Update(Input{}, frame)
		g.Update(Input{Confirm: true}, frame)
		wait(g, BurstShown+2*frame)
		g.Screen.(*Run).Hero.HP = 0
		wait(g, backAfter+4*frame)
		if g.Screen != Screen(r) {
			t.Fatal("the fight goes on")
		}
		if n, _ := r.Fires(); n != max(fires, 0) {
			t.Errorf("%d fires, want %d", n, fires)
		}
		if over := r.Outcome == Lost; over != (fires < 0) || over != (g.Profile.Acres.Trip == nil) || !over && r.HP != r.MaxHP {
			t.Errorf("with %d fires left: outcome %v, HP %d", fires, r.Outcome, r.HP)
		}
	}
	if g.Profile.Defeats != 1 {
		t.Errorf("%d runs lost", g.Profile.Defeats)
	}
}

// A stray foe runs away twice and keeps its wounds, then it stays.
func TestStray(t *testing.T) {
	for kind := range strays {
		g, r := roaming(t)
		r.Phase = OnQuests
		for _, s := range roamGuards {
			r.Done = append(r.Done, s.At)
		}
		r.Stray.Kind = kind
		r.arrange()
		level, chance := r.Level, g.Profile.chance(r.Trip)
		for met := range strayMeetings {
			at := r.Stray.At
			r.place(at)
			g.Update(Input{}, frame)
			g.Update(Input{Confirm: true}, frame)
			wait(g, BurstShown+2*frame)
			run := g.Screen.(*Run)
			if want := 100 - met*100/strayMeetings; r.Stray.HP > want || r.Stray.HP < want-2 {
				t.Errorf("meeting %d begins with %d%%", met, r.Stray.HP)
			}
			run.Enemy.change(Hit{HP: -10000})
			g.Update(Input{}, frame)
			last := met == strayMeetings-1
			if run.Outcome != Won || run.Leaves == last || run.Enemy.Alive() == last {
				t.Fatalf("meeting %d: outcome %v, leaves %v, %d HP", met, run.Outcome, run.Leaves, run.Enemy.HP)
			}
			wait(g, backAfter+4*frame)
			if g.Screen != Screen(r) {
				t.Fatal("the way back leads somewhere else")
			}
			if !last && (r.Stray == nil || away(r.Stray.At, at) < cornersApart*cornersApart) {
				t.Error("it does not get far")
			}
		}
		if r.Stray != nil || r.Level != level+1 || g.Profile.chance(r.Trip) != chance+strayLuck {
			t.Errorf("level %d, chance %d", r.Level, g.Profile.chance(r.Trip))
		}
	}
}

// Whoever loses against it meets it with the same wounds.
func TestStrayRemembers(t *testing.T) {
	g, r := roaming(t)
	r.Phase = OnQuests
	r.arrange()
	r.place(r.Stray.At)
	g.Update(Input{}, frame)
	g.Update(Input{Confirm: true}, frame)
	wait(g, BurstShown+2*frame)
	run := g.Screen.(*Run)
	run.Enemy.HP, run.Hero.HP = run.Enemy.MaxHP*80/100, 0
	wait(g, backAfter+4*frame)
	if r.Stray.HP < 78 || r.Stray.HP > 80 || r.Stray.Met != 0 {
		t.Errorf("%+v", r.Stray)
	}
}

func TestRoamCrowd(t *testing.T) {
	g, r := roaming(t)
	r.Phase = OnQuests
	r.arrange()
	level, at := r.Level, *r.Crowd
	r.place(at)
	g.Update(Input{}, frame)
	g.Update(Input{Confirm: true}, frame)
	wait(g, BurstShown+2*frame)
	run := g.Screen.(*Run)
	if len(run.Waiting()) != crowdSeen {
		t.Errorf("%d are waiting", len(run.Waiting()))
	}
	run.Enemy.change(Hit{HP: -run.Enemy.MaxHP * 5 / 2})
	for range 60 * 60 {
		if g.Screen == Screen(r) {
			break
		}
		g.Update(Input{}, frame)
		if run.Stage > 2 && !run.Between() {
			run.Enemy.change(Hit{HP: -10000})
		}
	}
	if r.most < 2 {
		t.Error("one blow does not go on to the next foe")
	}
	if r.Level < level+1 || !slices.Contains(r.Done, at) {
		t.Errorf("level %d after %d foes", r.Level, run.Stage)
	}
}

func TestFirewood(t *testing.T) {
	g, r := roaming(t)
	r.Phase = OnQuests
	r.arrange()
	at := *r.Seller
	r.place(at)
	g.Update(Input{}, frame)
	if !r.Buttons[0].Disabled {
		t.Error("the seller sells although all fires burn")
	}
	r.Done = append(r.Done, roamFires[0], roamFires[1])
	r.arrange()
	g.Profile.Gold = firewoodCosts
	burnt, _ := r.Fires()
	g.Update(Input{}, frame)
	g.Update(Input{Confirm: true}, frame)
	r.listen(g)
	if now, _ := r.Fires(); now != burnt+1 || g.Profile.Gold != 0 || !slices.Contains(r.Done, at) {
		t.Errorf("%d fires, %d gold", now, g.Profile.Gold)
	}
}

// What nobody asked for stands in the open, wherever a trip puts it.
func TestCorners(t *testing.T) {
	g := acresGame(t, nil)
	for i := range 300 {
		tr := g.newTrip(&Weathers[0], i%2 == 1)
		if len(tr.Jobs) != jobsOn(tr.Long) || !tr.sound() {
			t.Fatalf("%d jobs", len(tr.Jobs))
		}
		all := []Point{*tr.Crowd, *tr.Seller, tr.Stray.At}
		for i, p := range all {
			for _, o := range all[:i] {
				if away(p, o) < cornersApart*cornersApart {
					t.Errorf("%v and %v are too close", p, o)
				}
			}
			for k := range tr.Jobs {
				if tr.Jobs[k].chapter().Kind == Search && slices.Contains(tr.things(&tr.Jobs[k]), p) {
					t.Errorf("something lies under %v", p)
				}
			}
		}
	}
}

func TestLongTrip(t *testing.T) {
	g := acresGame(t, nil)
	short := g.Screen.(*AcresGate).Chance
	tap(t, g, textMakeLong)
	if m := g.Screen.(*AcresGate); m.Chance != longLuck*short {
		t.Errorf("the chance is %d instead of %d", m.Chance, longLuck*short)
	}
	tap(t, g, textSetOut)
	if tr := g.Profile.Acres.Trip; !tr.Long || len(tr.Jobs) != tasksPerLong {
		t.Errorf("%+v", tr)
	}
}

func TestRoamInput(t *testing.T) {
	g, r := roaming(t)
	at := r.At
	for range 60 {
		g.Update(Input{Held: Pad{Left: true}}, frame)
	}
	if r.At.X >= at.X-3 {
		t.Errorf("one second to the left leads from %v to %v", at, r.At)
	}
	// The thumb may come down beside the picture. It pulls the hero along.
	thumb := &Point{-60, 300}
	at = r.At
	g.Update(Input{Tap: thumb, Touch: thumb}, frame)
	for range 60 {
		g.Update(Input{Touch: &Point{thumb.X + 90, thumb.Y + 10}}, frame)
	}
	if r.At.X <= at.X+3 {
		t.Errorf("pulling to the right leads from %v to %v", at, r.At)
	}
	g.Update(Input{Touch: &Point{thumb.X + 20, thumb.Y + 10}}, frame) // the stick came along
	if p := r.Thumb().pad(); p != (Pad{Left: true}) {
		t.Errorf("turning back is %+v", p)
	}
	wait(g, time.Second)
	at = r.At
	wait(g, time.Second)
	if r.At != at || r.Thumb() != nil {
		t.Error("the hero walks on without a thumb")
	}
	// A short tap names a place.
	x, y := r.Camera()
	hx, hy := r.Spot()
	place := &Point{int32(hx-x) - 4*TileSize, int32(hy - y)}
	g.Update(Input{Tap: place, Touch: place}, frame)
	wait(g, 2*time.Second)
	if r.At != (Point{at.X - 4, at.Y}) {
		t.Errorf("a tap leads from %v to %v", at, r.At)
	}
	g.Update(Input{Back: true}, frame)
	if _, ok := g.Screen.(*AcresGate); !ok {
		t.Error("back does not leave")
	}
}

func TestGrassKeepsCount(t *testing.T) {
	const field = 8 // the one beside the start
	g, r := roaming(t)
	fights, steps := 0, 0
	last, fighting := r.At, false
	for range 60 * 60 * 3 {
		run, ok := g.Screen.(*Run)
		if ok {
			run.Enemy.HP = 0
			if !fighting {
				fights++
				if steps < quietLeast || steps > quietMost {
					t.Errorf("foes after %d steps", steps)
				}
				steps = 0
			}
		} else if len(r.path) == 0 {
			r.path = r.route(Point{20 + rand.Int32N(4), 36 + rand.Int32N(3)})
		}
		fighting = ok
		was := r.Moving()
		g.Update(Input{}, frame)
		if (r.At != last || was && !r.Moving()) && FieldAt(last) == field {
			steps++ // it got there
		}
		last = r.At
		if !r.Moving() {
			last = Point{}
		}
	}
	if fights != groupsPerField || r.Groups[field] != 0 {
		t.Errorf("%d fights in one field, %d groups left", fights, r.Groups[field])
	}
}

// How hard the trip is for a simulated player who takes the safe ways and rests.
func TestRoamBalance(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	for _, b := range bots {
		for _, level := range []string{Easy, Normal} {
			for _, long := range []bool{false, true} {
				t.Run(fmt.Sprintf("%s/%s/%v", b.name, level, long), func(t *testing.T) {
					const trips = 16
					var all [trips]*Roam
					var wait sync.WaitGroup
					for seed := range uint64(trips) {
						wait.Go(func() { all[seed] = tripOf(t, b.fresh(seed), seed, level, long) })
					}
					wait.Wait()
					won, took, fires, beaten, levels := 0, time.Duration(0), 0, 0, 0
					lost := map[RoamPhase]int{}
					for seed, r := range all {
						switch r.Outcome {
						case Won:
							won++
						case Lost:
							lost[r.Phase]++
						default:
							t.Errorf("trip %d does not end: at %v in phase %d on the way to %v with %d of %d HP beside %+v", seed, r.At, r.Phase, r.Aims(), r.HP, r.MaxHP, r.near())
						}
						took += r.Time
						beaten += r.Beaten
						levels += r.Level
						burn, all := r.Fires()
						fires += all - burn
					}
					t.Logf("wins %d of %d, %v, %d foes, level %d, %.1f fires, lost in %v", won, trips, (took / trips).Round(time.Second), beaten/trips, levels/trips, float64(fires)/trips, lost)
				})
			}
		}
	}
}

// tripOf plays a trip to its end.
func tripOf(t *testing.T, b *bot, seed uint64, level string, long bool) *Roam {
	g := acresGame(t, nil)
	g.rng = rand.New(rand.NewPCG(seed, 3))
	g.Profile.Seen = append(g.Profile.Seen, "acres", "words/gavel")
	for _, z := range roamZones {
		g.Profile.Acres.Told[z.Set] = int(seed) % 4
	}
	g.Profile.Difficulty = level
	g.Profile.Acres.Trip = g.newTrip(&Weathers[seed%3], long)
	g.play()
	r := g.Screen.(*Roam)
	for idle := 0; idle < 300; idle++ { // then the player does not know the way
		in := Input{}
		if run, ok := g.Screen.(*Run); ok {
			idle = 0
			if run.Outcome == Fighting && !run.Between() {
				in = b.play(&run.Hero, &run.Enemy.Fighter, frame)
			}
		} else if r.Outcome != Fighting || g.Screen != Screen(r) {
			break
		} else if r.Speaking() {
			in.Confirm = true
		} else if r.ShowsMap {
			in.Back = true
		} else if !r.Moving() && r.Burst == 0 && len(r.path) == 0 {
			in = r.next()
		} else {
			idle = 0
		}
		g.Update(in, frame)
	}
	return r
}

// meadowed is any tile in the field around a place.
func (r *Roam) meadowed(at Point) Point {
	for {
		if p := grass[r.game.rng.IntN(len(grass))]; FieldAt(p) == FieldAt(at) && p != r.At {
			return p
		}
	}
}

// next is what a simple player does on the map.
func (r *Roam) next() Input {
	to := roamFort
	switch {
	case r.Phase == AtGate:
		to = roamGuards[0].At
	case r.Phase == OnQuests:
		best := int32(1 << 30)
		for i := range r.Jobs {
			if p, ok := r.aim(&r.Jobs[i]); ok && away(p, r.At) < best {
				to, best = p, away(p, r.At)
			}
		}
		for _, s := range r.Spots {
			if (s.Kind == Crowd || s.Kind == Stray) && r.HP*10 > r.MaxHP*7 && away(s.At, r.At) < best {
				to, best = s.At, away(s.At, r.At)
			}
		}
	}
	if burn, _ := r.Fires(); r.HP*2 < r.MaxHP && burn > 1 && r.Phase != AtGate {
		best := int32(1 << 30)
		for _, s := range r.Spots {
			if s.Kind == Campfire && !s.Done && away(s.At, r.At) < best {
				to, best = s.At, away(s.At, r.At)
			}
		}
	}
	if s := r.near(); s != nil && s.At == to && r.Offers() {
		return Input{Confirm: true}
	}
	if FieldAt(to) > 0 && FieldAt(r.At) == FieldAt(to) {
		to = r.meadowed(to)
	}
	r.path = r.route(to)
	return Input{}
}
