package core

import (
	"fmt"
	"slices"
	"time"
)

// Some days a place where people live is attacked. The heroes may stand in front of the
// gate, and the people help them from the wall. Time decides when the boss comes, not the
// number of foes that fell, and every raidStep the player takes one of three helpers.
//
// The people do most of the damage. What the player does for it is to keep them on their
// feet: a big move that gets through knocks one of them over, one that is parried or
// interrupted lets all of them strike at once. See docs/konzept.md, "Ambush Survival".

// Raid is one such attack: who comes, where and why.
type Raid struct {
	Key  string // saved: never rename it
	Name string
	Area Area // its place, its foes and what the boss says before the fight

	First []string   // what is said when it happens for the first time
	Again [][]string // and afterwards, one after the other
	Won   []string   // after the first victory
	Folk  []*Folk    // who may help
}

// Folk is somebody who helps from the wall.
type Folk struct {
	Key    string // names the picture
	Name   string
	Guards bool // protects the heroes, the others only strike

	Hit    int           // with every step
	Every  time.Duration // between two strikes
	Shield int           // with every step, for the heroes
	Heal   int
	Hurry  int // percent less time for everybody, with every step
}

// Hand is a helper on the wall.
type Hand struct {
	*Folk
	Steps int
	Wait  time.Duration // until the next strike
	Since time.Duration // the last one
	Down  time.Duration // time left until they are up again
	Dealt int           // damage

	extra bool          // the next one comes on top, because the heroes stopped a big move
	kept  time.Duration // what was left until the usual one
}

// Aims reports whether the hand is about to strike, and for how long.
func (h *Hand) Aims() (time.Duration, bool) { return h.Wait, h.Down == 0 && h.Wait < RaidAim }

// RaidPhase is what a siege shows, besides the fight.
type RaidPhase int

const (
	Alarm RaidPhase = iota // defend or not
	Dusk                   // how it went
)

// Siege is a raid while it is played: the screen before and after it, and in between the
// venture that the fight belongs to.
type Siege struct {
	ButtonList
	Talk
	plain
	Raid    *Raid
	Phase   RaidPhase
	Team    []*Hand // in the order in which they came
	Offer   []*Folk
	Picks   int
	Clock   time.Duration // since the first foe
	Mine    int           // damage of the heroes
	Outcome Outcome
	Fell    int  // foes
	First   bool // it was the first victory
	Gold    int
	XP      int
	RankUp  string
	Tip     Advice        // after a defeat
	Rally   time.Duration // since all struck at once
	Trial   bool          // among the prototypes, nothing of it is kept
	Age     time.Duration // of the phase

	chooses bool // the fight waits for a choice
	run     *Run
	foeHP   int // of the foe in front, as it was last
	hurt    int // what the heroes had lost
	stopped int // big moves
	parried bool
	back    func()
	game    *Game
}

// Raided is what the saved game knows about raids.
type Raided struct {
	Quiet int      `json:"quiet,omitempty"` // days since the last one
	Seen  int      `json:"seen,omitempty"`  // so many there were
	Won   []string `json:"won,omitempty"`   // the keys of those that were won
}

// raided lets a day pass and says who attacks at its end, nil most of the time. It takes
// both heroes, on good terms, and never follows a lost run. A locked village has no attack.
func (g *Game) raided() *Raid {
	p := &g.Profile
	if !p.Together() || p.shake().Averse || p.LostInARow > 0 || p.Aboard() || p.Locked() {
		return nil
	}
	p.Raids.Quiet++
	switch q := p.Raids.Quiet; {
	case p.Raids.Seen == 0 && q >= raidFirst, q >= raidSurely:
	case p.Raids.Seen > 0 && q > raidRest && g.rng.IntN(raidOdds) == 0:
	default:
		return nil
	}
	p.Raids.Quiet = 0
	return &Raids[p.Raids.Seen%len(Raids)]
}

// showRaid sounds the alarm and goes on with back when all is over.
func (g *Game) showRaid(raid *Raid, trial bool, back func()) {
	p := &g.Profile
	s := &Siege{Raid: raid, Trial: trial, back: back, game: g}
	lines := raid.First
	if p.Raids.Seen > 0 && !trial {
		lines = raid.Again[(p.Raids.Seen-1)%len(raid.Again)]
	}
	if !trial {
		p.Raids.Seen++
		if home := WorldOf(Areas[0]); p.Here() != home { // the ship is somewhere else
			lines = append([]string{textBellRings}, lines...)
		}
		g.save()
	}
	s.turn(Alarm)
	g.Screen = s
	s.say(lines, s.layout)
	s.layout()
}

// turn goes on to another phase.
func (s *Siege) turn(p RaidPhase) {
	s.Phase, s.Age, s.Selected = p, 0, 0
	s.layout()
}

func (s *Siege) layout() {
	s.Buttons = nil
	if s.Speaking() {
		return
	}
	switch s.Phase {
	case Alarm:
		s.Buttons = []Button{
			{Label: textDefend, Area: Rect{328, 384, 296, 88}, Do: s.start},
			{Label: textEquipment, Area: Rect{16, 384, 296, 88}, Key: KeyX, Do: func() {
				s.game.showEquipment(0, func() { s.game.Screen = s })
			}},
			{Label: textNotToday, Area: Rect{16, 288, 296, 84}, Key: KeyY, Do: s.decline},
		}
	case Dusk:
		s.Buttons = []Button{{Label: textContinue, Area: Rect{328, 388, 296, 84}, Disabled: s.Age < continueAfter, Do: s.leave}}
		if s.Outcome != Won || s.Trial {
			s.Buttons = append(s.Buttons, Button{Label: textAgain, Area: Rect{16, 388, 296, 84}, Key: KeyX, Disabled: s.Age < continueAfter, Do: s.start})
		}
	}
}

// CardArea is where the i-th of the three helpers stands who want to come.
func CardArea(i int) Rect { return Rect{14 + 206*int32(i), 92, 200, 330} }

// Update handles one frame.
func (s *Siege) Update(in Input, dt time.Duration) {
	s.Age += dt
	if s.Speaking() {
		s.listen(in, dt)
		return
	}
	if in.Back {
		switch s.Phase {
		case Alarm:
			s.decline()
			return
		case Dusk:
			in = Input{Confirm: true}
			s.Selected = 0
		}
	}
	s.press(in)
	if s.game.Screen == Screen(s) {
		selected := s.Selected
		s.layout()
		s.Selected = min(selected, max(len(s.Buttons)-1, 0))
	}
}

// decline lets the people manage by themselves, and they do.
func (s *Siege) decline() {
	if !s.Trial {
		s.game.tell(textGateHeld)
	}
	s.back()
}

// start begins from the first foe.
func (s *Siege) start() {
	s.Team, s.Picks, s.Clock, s.Mine, s.Fell = nil, 0, 0, 0, 0
	s.Outcome, s.Rally = Fighting, time.Hour
	hero := s.game.Profile.hero(s.game.Profile.Loadout)
	hero.MaxHP += (raidLevel - 1) * heroHPPerLevel
	hero.Power += (raidLevel - 1) * heroPowerPerLevel
	hero.HP = hero.MaxHP
	s.run = &Run{Area: s.Raid.Area, Stage: raidStage - 1, Level: raidLevel, Hero: hero, game: s.game, venture: s}
	s.hurt, s.stopped = 0, 0
	s.run.open()
}

// Hand is the helper of a kind in the team, nil if they are not there.
func (s *Siege) Hand(f *Folk) *Hand {
	if i := slices.IndexFunc(s.Team, func(h *Hand) bool { return h.Folk == f }); i >= 0 {
		return s.Team[i]
	}
	return nil
}

// choose offers three helpers: one who strikes and one who protects as long as there are
// any, and nobody who protects the first time, because somebody has to begin.
func (s *Siege) choose() {
	rng := s.game.rng
	var hit, guard []*Folk
	for _, f := range s.Raid.Folk {
		switch h := s.Hand(f); {
		case h == nil && len(s.Team) == raidTeam, h != nil && h.Steps == RaidSteps, s.Picks == 0 && f.Guards:
		case f.Guards:
			guard = append(guard, f)
		default:
			hit = append(hit, f)
		}
	}
	rng.Shuffle(len(hit), func(i, j int) { hit[i], hit[j] = hit[j], hit[i] })
	rng.Shuffle(len(guard), func(i, j int) { guard[i], guard[j] = guard[j], guard[i] })
	first := append(slices.Clone(hit[:min(len(hit), 1)]), guard[:min(len(guard), 1)]...)
	rest := append(slices.Clone(hit[min(len(hit), 1):]), guard[min(len(guard), 1):]...)
	rng.Shuffle(len(rest), func(i, j int) { rest[i], rest[j] = rest[j], rest[i] })
	s.Offer = append(first, rest[:min(len(rest), raidOffer-len(first))]...)
	rng.Shuffle(len(s.Offer), func(i, j int) { s.Offer[i], s.Offer[j] = s.Offer[j], s.Offer[i] })
	s.chooses, s.Age, s.run.Selected = true, 0, 1
}

// asks are the three who want to come.
func (s *Siege) asks(*Run) []Button {
	if !s.chooses {
		return nil
	}
	var cards []Button
	for i, f := range s.Offer {
		cards = append(cards, Button{Label: f.Name, Area: CardArea(i), Do: func() { s.pick(f) }})
	}
	return cards
}

// pick lets a helper come, or grow, and the fight goes on.
func (s *Siege) pick(f *Folk) {
	h := s.Hand(f)
	if h == nil {
		h = &Hand{Folk: f, Wait: f.Every / 2, Since: time.Hour}
		s.Team = append(s.Team, h)
	}
	if h.Steps++; s.Picks > 0 {
		s.run.Hero.heal(raidHeals, true, &s.run.Enemy.Fighter)
	}
	s.Picks++
	s.chooses, s.run.Selected = false, 0
}

// due reports whether it is time for another helper, as long as there are any.
func (s *Siege) due() bool {
	return s.Clock >= time.Duration(s.Picks)*raidStep && s.Clock < RaidLasts &&
		(len(s.Team) < raidTeam || slices.ContainsFunc(s.Team, func(h *Hand) bool { return h.Steps < RaidSteps }))
}

// foe is the next one from the crowd, or the boss once it is time. A choice comes first.
func (s *Siege) foe(r *Run) (string, Enemy) {
	k, boss, picks := r.Area.Boss, s.Clock >= RaidLasts, s.Picks-1
	if s.due() {
		picks++
		s.choose()
	}
	if !boss {
		k = r.another(r.Area.Foes())
	}
	r.Stage, r.Turn = raidStage, r.Turn+1
	e := newEnemy(k, raidStage, boss)
	if boss {
		e.HP = raidBossHP
		e.fighting = -raidCalm
	} else {
		e.HP = e.HP * (100 + raidHP*picks) / 100
		e.Power = e.Power * (100 + raidPower*picks) / 100
	}
	if s.game.Profile.Difficulty == Easy { // four minutes with one health bar are long
		e.Power = e.Power * raidEasy / 100
	}
	e.MaxHP, s.foeHP, s.parried = e.HP, e.HP, false
	return k.ID, e
}

// Siege is the raid that the fight belongs to, nil most of the time.
func (r *Run) Siege() *Siege {
	s, _ := r.venture.(*Siege)
	return s
}

// Boss reports whether the boss is there.
func (s *Siege) Boss() bool { return s.run != nil && s.run.Enemy.Boss }

// Crowd is how many foes are to be seen behind the one in front, more and more of them.
func (s *Siege) Crowd() int {
	if s.Boss() {
		return 0
	}
	return crowdLeast + int(s.Clock*(CrowdMost-crowdLeast)/RaidLasts)
}

// Left is the time until the boss comes.
func (s *Siege) Left() time.Duration { return max(RaidLasts-s.Clock, 0) }

// act lets the people on the wall help, after both fighters have moved.
func (s *Siege) act(r *Run, dt time.Duration) {
	hero, foe := &r.Hero, &r.Enemy
	s.Clock += dt
	s.Rally += dt
	s.Mine += max(s.foeHP-foe.HP, 0)
	if hero.Deeds.Stopped > s.stopped || foe.Parried && !s.parried {
		s.rally()
	}
	if last := foe.Last; last.Reached() && last.Move.Big && last.Age < dt && !foe.Parried && hero.Deeds.Hurt > s.hurt {
		s.knock()
	}
	s.stopped, s.parried, s.hurt = hero.Deeds.Stopped, foe.Parried, hero.Deeds.Hurt
	for _, h := range s.Team {
		h.Since += dt
		if h.Down > 0 {
			h.Down = max(h.Down-dt, 0)
			continue
		}
		if !hero.Alive() || !foe.Alive() || r.Intro > introShown/2 {
			continue
		}
		if h.Wait -= dt; h.Wait <= 0 {
			s.strike(h)
		}
	}
	s.foeHP = foe.HP
}

// pace is how long a helper takes from one strike to the next.
func (s *Siege) pace(h *Hand) time.Duration {
	share := 100
	for _, o := range s.Team {
		if o.Down == 0 {
			share -= o.Hurry * o.Steps
		}
	}
	return h.Every * time.Duration(share) / 100
}

// strike does what a helper is good at.
func (s *Siege) strike(h *Hand) {
	hero, foe := &s.run.Hero, &s.run.Enemy
	before := foe.HP
	foe.hurt(h.Hit*h.Steps, 1)
	h.Dealt += max(before-foe.HP, 0)
	h.Since = 0
	if h.Wait = s.pace(h); h.extra {
		h.Wait, h.extra = max(h.kept, RaidAim), false
		return
	}
	if h.Shield > 0 {
		hero.states[Shield].n = max(hero.states[Shield].n, h.Shield*h.Steps)
		hero.states[Shield].left = max(hero.states[Shield].left, h.Every+time.Second)
	}
	if h.Heal > 0 && hero.HP < hero.MaxHP {
		hero.heal(h.Heal*h.Steps, true, &foe.Fighter)
	}
}

// rally lets everybody who stands strike at once, on top of their usual strikes.
func (s *Siege) rally() {
	s.Rally = 0
	for _, h := range s.Team {
		if h.Down == 0 && !h.extra {
			h.extra, h.kept, h.Wait = true, h.Wait, RaidAim
		}
	}
}

// knock lets one of those who stand fall over.
func (s *Siege) knock() {
	var up []*Hand
	for _, h := range s.Team {
		if h.Down == 0 {
			up = append(up, h)
		}
	}
	if len(up) > 0 {
		h := up[s.game.rng.IntN(len(up))]
		h.Down, h.extra, h.Wait = raidDown, false, max(h.Wait, RaidAim)
	}
}

// Down is somebody on the wall who was knocked over, nil if nobody was.
func (s *Siege) Down() *Hand {
	if i := slices.IndexFunc(s.Team, func(h *Hand) bool { return h.Down > 0 }); i >= 0 {
		return s.Team[i]
	}
	return nil
}

// Fresh reports whether a helper was knocked over just now.
func (s *Siege) Fresh(h *Hand) bool { return h.Down > raidDown-1500*time.Millisecond }

// fell lets the next one step up, unless it was the boss.
func (s *Siege) fell(r *Run) time.Duration {
	s.Fell++
	if r.Enemy.Boss {
		return 0
	}
	return raidPause
}

// way is not known to anybody: only the boss is the last one.
func (s *Siege) way(r *Run) (stages, stage int) { return 1, one(r.Enemy.Boss) }

// over shows how it went once the fight is over or was given up.
func (s *Siege) over(r *Run) {
	if s.Trial { // the next one tells everything again
		p := &s.game.Profile
		p.Seen = slices.DeleteFunc(p.Seen, func(key string) bool { return key == wordsKey(r.Area) })
	}
	if s.Outcome = r.Outcome; s.Outcome == Fighting { // given up
		s.back()
		return
	}
	s.Gold, s.XP, s.RankUp, s.First, s.Tip = 0, 0, "", false, Advice{}
	if !s.Trial {
		s.pay()
	}
	if s.Outcome == Lost {
		s.Tip = s.game.advise()
	}
	s.turn(Dusk)
	s.game.Screen = s
	if s.First || s.Trial && s.Outcome == Won {
		s.say(s.Raid.Won, func() { s.turn(Dusk) })
		s.layout()
	}
}

// pay gives what the people have: little for a try, more for the victory, and the first
// one brings a lunch tin.
func (s *Siege) pay() {
	p := &s.game.Profile
	gold := p.wage()
	if s.Outcome != Won {
		s.Gold = gold * s.Picks / 2
		p.Gold += s.Gold
		s.game.save()
		return
	}
	s.Gold, s.XP = gold*raidPays, raidXP
	p.Gold += s.Gold
	rank := p.Rank
	p.addXP(s.XP)
	s.RankUp = p.risen(rank)
	if s.First = !slices.Contains(p.Raids.Won, s.Raid.Key); s.First {
		p.Raids.Won = append(p.Raids.Won, s.Raid.Key)
		p.Tins = append(p.Tins, s.Raid.Area.Enemies[0].home())
	}
	s.game.save()
}

// home is the set that a foe comes from.
func (k EnemyKind) home() string {
	i := slices.IndexFunc(homeAreas, func(a Area) bool {
		return slices.ContainsFunc(a.Enemies, func(e EnemyKind) bool { return e.ID == k.ID })
	})
	return homeAreas[i].ID
}

// wage is what a foe pays in the best place that the heroes have won so far.
func (p *Profile) wage() int {
	most := Areas[0].Gold
	for _, a := range Areas {
		if p.beaten(a.ID) {
			most = max(most, a.Gold)
		}
	}
	return most
}

func (s *Siege) leave() { s.game.openPack(s.back) }

// Text says what a helper does on the given step.
func (f *Folk) Text(step int) string {
	seconds := func(d time.Duration) string {
		if d == time.Second {
			return "second"
		}
		return fmt.Sprintf("%v seconds", d.Seconds())
	}
	switch hit := f.Hit * step; {
	case f.Shield > 0:
		return fmt.Sprintf(textFolkShield, hit, f.Shield*step, seconds(f.Every))
	case f.Heal > 0:
		return fmt.Sprintf(textFolkHeal, hit, f.Heal*step, seconds(f.Every))
	case f.Hurry > 0:
		return fmt.Sprintf(textFolkHurry, hit, seconds(f.Every), f.Hurry*step)
	default:
		return fmt.Sprintf(textFolkHit, hit, seconds(f.Every))
	}
}

// Share is how much of all damage somebody did, in percent.
func (s *Siege) Share(damage int) int {
	all := s.Mine
	for _, h := range s.Team {
		all += h.Dealt
	}
	return (100*damage + all/2) / max(all, 1)
}
