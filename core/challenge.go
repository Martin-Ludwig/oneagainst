package core

import (
	"fmt"
	"slices"
	"strings"
	"time"
)

// Challenge is an optional goal of an area. It counts the moment it is reached,
// even if the run is lost later, and it pays only once.
type Challenge struct {
	Key  string // unique within the area, saved: change numbers, not keys
	Goal Goal
}

// Goal is what a challenge asks for.
type Goal struct {
	Text    string
	Hard    bool                 // one has to prepare for it, see hard
	reached func(r *Run) bool    // asked after every frame of a run
	needs   Status               // an effect it is about, maybe none
	tally   func(p *Profile) int // for what adds up over many trips, nil for all that is done within one
	need    int                  // of what is tallied
}

// hard marks the one challenge of an area that asks for the right equipment. It pays more,
// and all others have to be possible for casual.
func hard(g Goal) Goal {
	g.Hard = true
	return g
}

// Progress is how far the player is with a goal that adds up over many trips. need is 0 for
// all others, and for what has to be done only once.
func (g Goal) Progress(p *Profile) (have, need int) {
	if g.tally == nil || g.need < 2 {
		return 0, 0
	}
	return min(g.tally(p), g.need), g.need
}

// Pays is the gold for a challenge of the area.
func (a Area) Pays(g Goal) int {
	if g.Hard {
		return a.Reward() * hardPays
	}
	return a.Reward()
}

// Deeds counts what a fighter did that challenges ask for.
type Deeds struct {
	Perfects   int // moves finished early
	Streak     int // of them in a row
	Stopped    int // big moves of the foe that were interrupted
	Hardest    int // damage of the hardest move
	Heals      int // healing moves used
	Hurt       int // HP lost
	Kept       int // skills used while they were up for sale
	Big        int // big moves that landed
	Light      int // moves finished early at high tide
	Heavy      int // big moves that hurt the foe at low tide
	Knocks     int // hits at low tide, a big move counts as bigKnock of them
	Cold       int // slowed foes beaten by a big move
	Objections int // rules lifted by finishing a costly move early
	Broken     int // moves of the foe that were interrupted
	Bounced    int // moves that did nothing to a foe who knew them
	Landed     int // moves that did not miss
	Clean      int // of them finished early
	Torn       int // layers of paper
	Trampled   int // times the herd ran over the fighter
	Aloft      int // hits on a foe who was off its seat
	Bites      int // carrots that were knocked out of a paw
	Cued       int // moves that landed right after the whistle
	Cooled     int // times the oven was cooled down well
	Rubbed     int // moves that landed on wet paint
	Lowered    int // times the flag came down
	Waves      int // that healed the fighter
	Baskets    int // that came down on the king who carried them
	Answers    int // that the Straight Man got
	Cheered    int // foes beaten in a good mood
	Merry      int // the same in a row
	Caught     int // times the falling house was caught
	Spilled    int // and times it was not
	Derailed   int // times Night Mail was thrown off the rails
	Ends       int // of the string at which a move was stopped, one bit each
	Costly     int // moves that landed and cost energy
	Naps       int // of the Night Mayor when he was small
	Towers     int // of sand that a wave took
	Glasses    int // times the tablecloth was pulled off without a crash
	Dried      int // times the trail was dried
	Rang       bool
	Held       int // pulls that did not get the heroes, because they held on
	Switched   int // times the heroes changed to another skill after enough nods
	Sleeves    int // of the Twins that were broken
	Noes       int // that Madam Speaker heard
	Pushed     int // times the heroes went in front of the Doorman
	Refused    bool
	Loud       int // perfects, interruptions, big moves that landed and follow-ups used

	Counts map[string]int // what the tricks count, see Bout.Count
}

// count adds one to what a trick counts.
func (d *Deeds) count(key string) {
	if d.Counts == nil {
		d.Counts = map[string]int{}
	}
	d.Counts[key]++
}

// The goals a challenge can have. The text is made from the same number that
// is checked, so the two cannot differ.

// beatBoss is for a boss with a title. The names in the list are from before beatNamed.
func beatBoss(name string) Goal {
	named := func(prefix string) bool { return strings.HasPrefix(name, prefix) }
	if !slices.ContainsFunc([]string{"King Ant", "Miss ", "Madam ", "Sir ", "Number ", "Night Mail", "Old Clinker", "Foundry Mother", "Actually", "Agreeable"}, named) {
		name = "the " + strings.TrimPrefix(name, "The ")
	}
	return beatNamed(name)
}

// beatNamed is for a boss who has a name, so that nobody says "the" before it.
func beatNamed(name string) Goal {
	name, _, _ = strings.Cut(name, ",") // nobody has to say how old he is
	return Goal{Text: "Beat " + name, reached: (*Run).won}
}

// wonAs is for a boss whom nobody beats, with the words for it.
func wonAs(text string) Goal { return Goal{Text: text, reached: (*Run).won} }

func perfectsInARow(n int) Goal {
	return Goal{Text: fmt.Sprintf("Finish %d moves perfectly in a row", n), reached: func(r *Run) bool { return r.Hero.Deeds.Streak >= n }}
}

func movesInARow(n int) Goal {
	return Goal{Text: fmt.Sprintf("Raise the move counter to %d", n), reached: func(r *Run) bool { return r.Hero.Bar.Counter >= n }}
}

func stopBigMoves(n int) Goal {
	return Goal{Text: fmt.Sprintf("Interrupt %d big moves in one trip", n), reached: func(r *Run) bool { return r.Hero.Deeds.Stopped >= n }}
}

func hitFor(n int) Goal {
	return Goal{Text: fmt.Sprintf("Hit for %d with one move", n), reached: func(r *Run) bool { return r.Hero.Deeds.Hardest >= n }}
}

func foeHas(n int, s Status, name string) Goal {
	return Goal{Text: fmt.Sprintf("Have %d %s on one foe at once", n, name), reached: func(r *Run) bool { return r.Enemy.Has(s) >= n }, needs: s}
}

func heroHas(n int, s Status, name string) Goal {
	return Goal{Text: fmt.Sprintf("Have %d %s at once", n, name), reached: func(r *Run) bool { return r.Hero.Has(s) >= n }, needs: s}
}

func unhurtFight() Goal {
	return Goal{Text: "Beat one foe without losing HP", reached: func(r *Run) bool { return r.flawless > 0 }}
}

func unhurtFights(n int) Goal {
	return Goal{Text: fmt.Sprintf("Beat %d foes without losing HP", n), reached: func(r *Run) bool { return r.flawless >= n }}
}

func winHealthy(percent int) Goal {
	return Goal{Text: fmt.Sprintf("Beat the boss with %d%% HP left", percent), reached: func(r *Run) bool {
		return r.won() && r.Hero.HP*100 >= r.Hero.MaxHP*percent
	}}
}

func winWithin(d time.Duration) Goal {
	text := "Win the whole trip in " + Clock(d) + " minutes"
	if d < time.Minute { // only a finale is so short, and that is a single fight
		text = fmt.Sprintf("Win within %.0f seconds", d.Seconds())
	}
	return Goal{Text: text, reached: func(r *Run) bool { return r.won() && r.Time <= d }}
}

// winWithHeals leaves some healing, because hardly anybody wins without any on Normal.
func winWithHeals(n int) Goal {
	text := fmt.Sprintf("Win and heal at most %d times", n)
	switch n {
	case 1:
		text = "Win and heal only once"
	case 2:
		text = "Win and heal at most twice"
	}
	return Goal{Text: text, reached: func(r *Run) bool { return r.won() && r.Hero.Deeds.Heals <= n }}
}

func winWithSet(id string) Goal {
	return Goal{Text: "Win with 4 skills from this area", reached: func(r *Run) bool {
		here := 0
		for _, c := range r.Hero.Chains {
			here += one(c.Skill.Set == id)
		}
		return r.won() && here >= 4 // not every place has a skill for all five pieces
	}}
}

func perfectsAtHighTide(n int) Goal {
	return Goal{Text: fmt.Sprintf("Finish %d moves perfectly at high tide", n), reached: func(r *Run) bool { return r.Hero.Deeds.Light >= n }}
}

func bigHitsAtLowTide(n int) Goal {
	return Goal{Text: fmt.Sprintf("Land %d big moves at low tide", n), reached: func(r *Run) bool { return r.Hero.Deeds.Heavy >= n }}
}

// beatSlowed asks for a big move that beats a foe who is slowed.
func beatSlowed() Goal {
	return Goal{Text: "Finish off a slowed foe with a big move", reached: func(r *Run) bool { return r.Hero.Deeds.Cold > 0 }, needs: Slow}
}

// liftRules asks for objections, see Stamps.
func liftRules(n int) Goal {
	return Goal{Text: fmt.Sprintf("Lift %d rules with an objection", n), reached: func(r *Run) bool { return r.Hero.Deeds.Objections >= n }}
}

// winUnder asks to beat the boss while a rule holds.
func winUnder(rule Rule) Goal {
	return Goal{Text: fmt.Sprintf("Win while %q holds", ruleTexts[rule].name), reached: func(r *Run) bool { return r.won() && r.Hero.ruled(rule) }}
}

func withoutBounce(boss string) Goal {
	return Goal{Text: "No skill bounces off " + boss, reached: func(r *Run) bool { return r.won() && r.Hero.Deeds.Bounced == 0 }}
}

// stopBoss counts only the big moves of the boss.
func stopBoss(n int, text string) Goal {
	return Goal{Text: text, reached: func(r *Run) bool { return r.bossStops >= n }}
}

// Clock writes d as minutes and seconds.
func Clock(d time.Duration) string {
	s := int(d / time.Second)
	return fmt.Sprintf("%d:%02d", s/60, s%60)
}

// World is a group of areas with achievements of its own.
type World struct {
	ID           string
	Name         string
	Areas        []Area
	Spots        []Spot // on the map, in the order of the road
	Paths        []Path // besides the road
	Finale       Area   // opens when the ship is complete; without a set as long as the world is not finished
	Achievements []Achievement

	After   string // the end of the world before, see End, empty for the first one
	Rank    int    // it takes this rank as well
	Arrival Scene  // told on the first flight
	Meeting Scene  // before the first fight of the finale
	Ending  Scene  // after it is won
	Table   string // the picture of an evening on board, while it is the last world the ship flew to
	Blanket Slide  // instead of it after lostInARow lost runs
	Tides   bool   // all its fights have them, see Tide
	Agrees  bool   // everybody there nods at what is repeated, see Applause
	Twice   bool   // every costly move lands again there, see Post
	Helped  bool   // somebody stands at the ring in all its fights, see Ring
	Serving int    // the number on its board in the beginning, 0 if it has none
	Host    Tale   // the quests of one person that open the areas one after the other
	Aims    Aims
}

// Aims are what the player is after in a world.
type Aims struct {
	Fly   string   // until they were there
	Find  string   // as long as parts are missing
	Each  []string // instead of it, one for every area
	Last  string   // when only one of them is missing, maybe nothing else than before
	Fight string   // when only the finale is left
	Done  string
}

// places are the areas of the world and its finale.
func (w *World) places() []Area {
	if w.Finale.Set == nil {
		return slices.Clone(w.Areas)
	}
	return append(slices.Clone(w.Areas), w.Finale)
}

// won reports whether the finale of a world was won.
//
// A world without one is won when all its areas are done. That is saved, so that an area
// that is added later does not shut anything again. If it has an ending, that has to be told.
func (p *Profile) won(w *World) bool {
	if w.Finale.Set != nil {
		return p.beaten(w.Finale.ID)
	}
	return slices.Contains(p.Finished, w.ID) || (w.Ending.Key == "" || p.saw(w.Ending)) && !slices.ContainsFunc(w.first(), func(a Area) bool { return !p.through(a) })
}

// through reports whether nothing holds the player in an area any more: its boss was
// beaten, or what is as good as that was done.
func (p *Profile) through(a Area) bool {
	return p.beaten(a.ID) || a.Instead != "" && slices.Contains(p.Challenges, a.ID+"/"+a.Instead)
}

// finish remembers the worlds without a finale that are won.
func (p *Profile) finish() {
	for i := range Worlds {
		if w := &Worlds[i]; w.Finale.Set == nil && p.Arrived(w) && p.won(w) && !slices.Contains(p.Finished, w.ID) {
			p.Finished = append(p.Finished, w.ID)
		}
	}
}

// End is what the next world waits for, see World.After: the finale, or the world itself
// if it has none.
func (w *World) End() string {
	if w.Finale.Set != nil {
		return w.Finale.ID
	}
	return w.ID
}

// past reports whether the story has come to such an end.
func (p *Profile) past(end string) bool {
	if s := sequelTo(end); s != nil && s.last() != end { // the act goes on there
		return p.beaten(end)
	} else if s != nil { // whoever lives there has one more wish
		return p.beaten(end) && p.granted(end) && (s.Home.Key == "" || p.saw(s.Home))
	}
	return p.beaten(end) || slices.ContainsFunc(Worlds, func(w World) bool { return w.Finale.Set == nil && w.ID == end && p.won(&w) })
}

// Arrived reports whether the player has been in a world.
func (p *Profile) Arrived(w *World) bool { return w.After == "" || p.saw(w.Arrival) }

// worlds are those where the player has been.
func (p *Profile) worlds() []*World {
	var all []*World
	for i := range Worlds {
		if p.Arrived(&Worlds[i]) {
			all = append(all, &Worlds[i])
		}
	}
	return all
}

// Here is the world where the story goes on: the last one the player came to, or one that
// it leads back to.
func (p *Profile) Here() *World {
	if s := p.sequel(); s != nil && p.reached(s.area()) {
		return worldByID(s.World)
	}
	all := p.worlds()
	return all[len(all)-1]
}

// Ahead is the world that the ship can fly to for the first time, nil if there is none.
func (p *Profile) Ahead() *World {
	if p.home() != nil { // the story still goes on where the player is
		return nil
	}
	for i := range Worlds {
		if w := &Worlds[i]; !p.Arrived(w) && p.past(w.After) {
			return w
		}
	}
	return nil
}

// MayFly reports whether the rank is high enough for a world. Whoever was there once may
// always come back.
func (p *Profile) MayFly(w *World) bool { return p.Rank >= w.Rank || p.Arrived(w) }

// shutAhead is the world after w if only the rank is missing for it, else nil.
func (p *Profile) shutAhead(w *World) *World {
	if ahead := p.Ahead(); ahead != nil && p.won(w) && w.follows(ahead) && !p.MayFly(ahead) {
		return ahead
	}
	return nil
}

// catchUp lifts the rank of a game from before worlds had one, so that nothing closes
// that was open.
func (p *Profile) catchUp() {
	if p.Ranked {
		return
	}
	p.Ranked = true
	for i := range Worlds {
		if w := &Worlds[i]; p.Rank < w.Rank && (p.past(w.After) || p.Arrived(w)) {
			p.Rank, p.XP = w.Rank, 0
		}
	}
}

// Places are all that can be explored, in the order of the list.
func Places() []Area {
	var all []Area
	for i := range Worlds {
		all = append(all, Worlds[i].places()...)
	}
	return all
}

// Achievement is a long goal in a world, collected over many runs.
type Achievement struct {
	Key  string // unique within the world, saved
	Name string
	Text string
	Need int // 0 stands for everything there is
	// count returns what the player has, and what there is in all.
	count func(p *Profile, w *World) (have, all int)
}

// Tally is what the player did in one world over all runs.
type Tally struct {
	Foes     int `json:"foes"`
	Perfects int `json:"perfects"`
	Narrow   int `json:"narrow"` // fights won with hardly any HP
}

// What achievements can count.

func foesBeaten(p *Profile, w *World) (have, all int)   { return p.Tallies[w.ID].Foes, 0 }
func perfectsDone(p *Profile, w *World) (have, all int) { return p.Tallies[w.ID].Perfects, 0 }
func narrowWins(p *Profile, w *World) (have, all int)   { return p.Tallies[w.ID].Narrow, 0 }

func skillsFound(p *Profile, w *World) (have, all int) { return p.SkillsFound(w) }

// SkillsFound is how many skills of the world the player owns, and how many there are.
func (p *Profile) SkillsFound(w *World) (have, all int) {
	comes := w.lore()
	for _, a := range p.areas(w) {
		found, there := p.found(a.Set, comes)
		have, all = have+found, all+there
	}
	return have, all
}

func challengesDone(p *Profile, w *World) (have, all int) {
	for _, a := range p.all(w) {
		have, all = have+p.ChallengesDone(a), all+len(a.Challenges)
	}
	return have, all
}

func areasMastered(p *Profile, w *World) (have, all int) {
	there := p.all(w)
	for _, a := range there {
		if p.ChallengesDone(a) == len(a.Challenges) {
			have++
		}
	}
	return have, len(there)
}

// Progress returns how far the player is with an achievement of w.
func (a *Achievement) Progress(p *Profile, w *World) (have, need int) {
	have, need = a.count(p, w)
	if a.Need > 0 {
		need = a.Need
	}
	return min(have, need), need
}

// WorldOf returns the world that an area belongs to.
func WorldOf(a Area) *World {
	for i := range Worlds {
		w := &Worlds[i]
		if w.Finale.Set != nil && w.Finale.ID == a.ID || slices.ContainsFunc(w.Areas, func(b Area) bool { return b.ID == a.ID }) {
			return w
		}
	}
	return nil
}

// Done reports whether the player has reached a challenge of the area.
func (p *Profile) Done(a Area, c Challenge) bool {
	return slices.Contains(p.Challenges, a.ID+"/"+c.Key)
}

// ChallengesDone is how many challenges of the area the player has reached.
func (p *Profile) ChallengesDone(a Area) int {
	n := 0
	for _, c := range a.Challenges {
		if p.Done(a, c) {
			n++
		}
	}
	return n
}

// Earned reports whether the player has an achievement of the world.
func (p *Profile) Earned(w *World, a Achievement) bool {
	return slices.Contains(p.Achievements, w.ID+"/"+a.Key)
}

// AchievementsEarned is how many achievements of the world the player has.
func (p *Profile) AchievementsEarned(w *World) int {
	n := 0
	for _, a := range w.Achievements {
		if p.Earned(w, a) {
			n++
		}
	}
	return n
}

// Completion is how much of a world the player has done, in percent. The skills are
// one half and the achievements the other one, each as far as it has come. It
// is 0 until the finale is won and 100 only when nothing is left.
func (p *Profile) Completion(w *World) int {
	if !p.won(w) {
		return 0
	}
	const whole = 1000
	have, all := p.SkillsFound(w)
	skills, goals := have*whole/all, 0
	for _, a := range w.Achievements {
		if p.Earned(w, a) {
			goals += whole
			continue
		}
		have, need := a.Progress(p, w)
		goals += have * whole / need
	}
	n := len(w.Achievements)
	return (skills*n + goals) * 100 / (2 * n * whole)
}

// award hands out every achievement of w that is complete now, and returns
// the names of the new ones.
func (p *Profile) award(w *World) []string {
	var names []string
	for _, a := range w.Achievements {
		if have, need := a.Progress(p, w); have >= need && !p.Earned(w, a) {
			p.Achievements = append(p.Achievements, w.ID+"/"+a.Key)
			p.Supplies += AchievementReward
			names = append(names, a.Name)
		}
	}
	p.openRush(w)
	return names
}

// News is a goal that was reached during a run.
type News struct {
	Text  string
	World bool  // an achievement, not a challenge
	Quest bool  // one from the village
	Loot  bool  // the rare skill of the boss
	Dish  *Dish // that can be cooked with it, nil for everything else
}

// watch looks for goals that were reached in this frame. cleared is whether an
// enemy fell.
func (r *Run) watch(cleared bool) {
	if r.Passes() {
		return
	}
	p := &r.game.Profile
	if r.Area.Told {
		r.hearOut()
		return
	}
	world := WorldOf(r.Area)
	if world == nil {
		return
	}
	tally := p.Tallies[world.ID]
	p.Cooled += r.Hero.Deeds.Cooled - r.cooled
	r.cooled = r.Hero.Deeds.Cooled
	p.Holds += r.Hero.Deeds.Held - r.holds
	r.holds = r.Hero.Deeds.Held
	p.Switched += r.Hero.Deeds.Switched - r.switched
	p.Sleeves += r.Hero.Deeds.Sleeves - r.sleeves
	p.Noes += r.Hero.Deeds.Noes - r.noes
	p.Pushes += r.Hero.Deeds.Pushed - r.pushed
	r.switched, r.sleeves, r.noes, r.pushed = r.Hero.Deeds.Switched, r.Hero.Deeds.Sleeves, r.Hero.Deeds.Noes, r.Hero.Deeds.Pushed
	d := deed{foe: cleared, won: r.won(), perfects: r.Hero.Deeds.Perfects - r.perfects, stopped: r.Hero.Deeds.Stopped - r.stopped, loud: r.Hero.Deeds.Loud - r.loud, knocks: r.Hero.Deeds.Knocks - r.knocks, broken: r.Hero.Deeds.Broken - r.broken, points: r.Hero.Deeds.Landed + r.Hero.Deeds.Clean - r.points, forks: r.walked, cheered: r.Hero.Deeds.Cheered - r.merry, costly: r.Hero.Deeds.Costly - r.costly}
	d.counted = r.tally()
	if r.Enemy.Boss {
		r.bossStops += d.stopped
	}
	tally.Perfects += d.perfects
	r.points += d.points
	r.perfects, r.stopped, r.loud, r.knocks, r.broken, r.merry, r.costly, r.walked = r.Hero.Deeds.Perfects, r.Hero.Deeds.Stopped, r.Hero.Deeds.Loud, r.Hero.Deeds.Knocks, r.Hero.Deeds.Broken, r.Hero.Deeds.Cheered, r.Hero.Deeds.Costly, 0
	if cleared {
		tally.Foes++
		if r.narrow {
			tally.Narrow++
		}
	}
	p.Tallies[world.ID] = tally

	fresh := r.challenged()
	if r.won() && !r.usual {
		if s := r.game.bossLoot(r.Area); s != nil {
			r.News = append(r.News, News{Text: s.Name, Loot: true})
		}
	}
	if !fresh && d == (deed{}) && r.Outcome == Fighting { // nothing below counts anything else, and it is too much for every frame
		return
	}
	half := p.halves(r.Area.ID)
	for _, q := range p.advance(r.Area.ID, d) {
		if !p.InVillage() { // nobody has asked for it yet
			continue
		}
		r.News = append(r.News, News{Text: q.Text, Quest: true})
		fresh = true
	}
	if line := p.halves(r.Area.ID); line != half && line != "" && !r.Enemy.Boss {
		r.say(line)
	}
	for _, name := range p.award(world) {
		r.News = append(r.News, News{Text: name, World: true})
		fresh = true
	}
	if fresh || cleared || r.Outcome != Fighting {
		r.game.save()
	}
}

// challenged writes down the challenges that were done just now, and pays for them.
func (r *Run) challenged() (fresh bool) {
	if r.Behind {
		return false
	}
	p := &r.game.Profile
	for _, c := range r.Area.Challenges {
		if p.Done(r.Area, c) || !c.Goal.reached(r) {
			continue
		}
		p.Challenges = append(p.Challenges, r.Area.ID+"/"+c.Key)
		if c.Key == bossKey {
			r.first, r.part = true, PartOf(r.Area.ID)
			p.learn()
		}
		p.Gold += r.Area.Pays(c.Goal)
		r.News = append(r.News, News{Text: c.Goal.Text})
		fresh = true
	}
	return fresh
}

func (r *Run) won() bool { return r.Outcome == Won }

// Headline is the news to show now, nil if there is none. Several goals reached
// together are shown one after the other.
func (r *Run) Headline() (n *News, age time.Duration) {
	if r.told == len(r.News) {
		return nil, 0
	}
	return &r.News[r.told], r.newsAge
}

// tell lets the time of the headline pass.
func (r *Run) tell(dt time.Duration) {
	if r.told == len(r.News) {
		return
	}
	if r.newsAge += dt; r.newsAge >= NewsShown {
		r.told++
		r.newsAge = 0
	}
}
