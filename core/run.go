package core

import (
	"slices"
	"time"
)

// Outcome says whether a run is still going.
type Outcome int

const (
	Fighting Outcome = iota
	Won
	Lost
)

// Run is one trip into an area, from the first stage to the boss.
type Run struct {
	ButtonList
	Area    Area
	Night   *Night // what is going on there, nil on a plain trip
	Hero    Fighter
	Enemy   Enemy
	Stage   int  // 1 to Area.Stages
	Behind  bool // it came in through the back door, see Depth
	Level   int
	Outcome Outcome
	Paused  bool   // time stands still until the player goes on
	Tip     Advice // after a defeat
	meal    *Meal  // that the heroes have eaten before, nil without one

	// Only for display.
	Intro   time.Duration // time left to introduce the enemy
	LevelUp time.Duration // time left to show a new level
	Ended   time.Duration // since the outcome is known
	Gold    int           // won
	Pays    int           // what the last foe paid
	XP      int           // won
	Crumbs  int           // Star Crumbs that the boss had
	RankUp  string        // what the new rank brings, empty if there is none
	Scouted int           // steps done of the task of the scouts, 0 if it has none
	Scrap   int           // from the parcels
	News    []News        // goals reached in this run

	Tide   *Tide   // nil anywhere but on the world that has them
	Stamps *Stamps // nil anywhere but where rules are stamped
	Ring   *Ring   // the helpers beside it, nil anywhere but in the last world of the first saga
	Lid    *Lid    // on the crate, nil anywhere but in the finale on the market
	Hall   *Hall   // the audience, nil anywhere but in the opera at night

	Leaves bool // the foe walks away and comes back later, see feud

	Pull *Pull // the current, nil anywhere but on the sea floor

	theirs *Post // what the foes have sent, nil anywhere but where everything lands twice

	Turn  int   // grows whenever another enemy steps up within a stage
	Twist Twist // the surprise of the boss
	Words Words // before the fight with the boss

	Fork *Fork // the player chooses a road, nil most of the time
	Road *Road // the one that this fight stands on, nil without a fork before it

	Guard  bool // this foe is a guard who was called, see caller
	Guards int  // who came in this run
	called bool // one comes next

	Shake    Shake  // before the first fight
	Returned bool   // she is back, in the finale of the first saga
	Moment   Moment // what the heroes do for each other in this fight

	Time time.Duration // spent fighting

	xp       int // towards the next level
	gold     int // paid out only on victory
	health   int // sum of HP percent after each stage, becomes rank XP
	pause    time.Duration
	fleeAsks time.Duration // time left to confirm
	chosen   int           // the button that was selected before the pause
	game     *Game
	first    bool          // the boss was never beaten before
	aside    *Enemy        // the boss, while its little ones fight
	little   []EnemyKind   // those that still come
	part     *Part         // of the ship, if this run brought it back
	whole    bool          // all its foes are one fight: what works on the hero stays from one to the next
	asked    time.Duration // since the venture asks something
	venture  venture       // what this fight is a part of, nil for a trip into an area

	// What the forks need, see next.
	held    int      // the skill that was selected before
	parcels []Parcel // in the order of the forks
	carried []Parcel // those that wait for the victory
	drifts  int      // drifted roads taken
	walked  int      // points for the quests, see Road.points

	// For the challenges and achievements.
	taught    bool           // how to parry
	quiet     int            // foes so far who never attack
	parting   bool           // the player has just left one in peace
	usual     bool           // the boss was left in peace again, which pays little
	flawless  int            // fights won without losing HP
	hurt      int            // HP lost before this fight
	perfects  int            // already counted
	stopped   int            // the same for big moves
	loud      int            // and for all that was loud
	knocks    int            // and for the hits at low tide
	broken    int            // and for all interruptions
	cooled    int            // and for the oven
	holds     int            // and for the pulls
	points    int            // and for all moves that landed
	switched  int            // and for the changes after enough nods
	sleeves   int            // and for the broken ones
	noes      int            // and for the votes against
	pushed    int            // and for whoever went first
	bossStops int            // big moves of the boss that were interrupted
	hints     bool           // the tides still have to be explained
	merry     int            // and for the cheerful foes
	costly    int            // and for the costly moves
	counts    map[string]int // and for what the tricks count
	place     []Trick        // the rules of the place, which stay for the whole run
	mood      Mood           // in which the last foe left
	narrow    bool           // the last fight was a close one
	told      int            // so many news were shown
	newsAge   time.Duration
}

func (g *Game) startRun(a Area) {
	g.Profile.Supplies -= a.Supplies
	g.Profile.Day.Spent += a.Supplies
	if !a.Told {
		g.Profile.Trips[a.ID]++
	}
	night := g.Profile.tonight(a)
	g.save()
	r := &Run{Area: a, Night: night, Level: 1, Hero: g.Profile.hero(g.Profile.Loadout), game: g}
	r.Shake = g.Profile.shake()
	if r.Shake.Button {
		g.Profile.Counts[buttonsKey]++
		g.save()
	}
	if g.Profile.Astray() && !a.Pulls { // there is nobody to greet
		r.Shake = Shake{}
	}
	if p := &g.Profile; a.Search && r.Shake.Alone && !p.has(bumpKey) {
		r.Shake.Helped = true
		p.Seen = append(p.Seen, bumpKey)
		g.save()
	}
	r.eat()
	r.open()
}

// open begins the first fight, with the rules of the place.
func (r *Run) open() {
	g, a := r.game, r.Area
	if w := WorldOf(a); w != nil && w.Tides && !a.Pulls {
		r.Tide = newTide()
		r.Hero.Tide = r.Tide
		r.hints = !g.Profile.beaten(w.Areas[0].ID)
	}
	if w := WorldOf(a); w != nil && w.Twice {
		r.Hero.Post, r.theirs = &Post{Since: time.Hour}, &Post{Since: time.Hour}
	}
	if Agree(a.Set) {
		r.Hero.Applause = &Applause{Since: time.Hour}
	}
	if a.Pulls {
		r.Pull = &Pull{Next: pullFirst, Since: time.Hour}
		r.Hero.Pull = r.Pull
		r.Hero.Strange = g.Profile.Astray()
	}
	r.Hero.Duo = r.Hero.Duo && !g.Profile.Astray()
	r.Hero.Watched = r.Hero.Duo && a.Alone
	r.Hero.Duo = r.Hero.Duo && !a.Alone && !a.Rescue
	r.Ring = g.Profile.newRing(a)
	if r.Ring != nil && a.Rescue {
		r.Shake = Shake{}
	}
	if a.Told {
		r.Hero.floor = 1
	}
	r.nextStage()
	if a.Hall {
		r.Hall = &Hall{}
		r.Hero.PartnerSleeps, r.Shake = true, Shake{}
		r.Enemy.floor = r.Enemy.MaxHP * tiredAt / 100
		r.say(textBeLoud)
	}
	if a.Lid {
		r.Lid = &Lid{}
		r.Enemy.floor = r.Enemy.MaxHP / 3
	}
	if a.Rescue {
		r.Enemy.floor = r.Enemy.MaxHP * endsAt / 100
	}
	if r.Enemy.Trail != nil {
		r.Enemy.floor = r.Enemy.MaxHP / 3
	}
	r.layout()
	g.Screen = r
}

func (r *Run) nextStage() {
	r.Stage++
	last := r.Enemy
	var id string
	if r.venture != nil {
		id, r.Enemy = r.venture.foe(r)
	} else {
		k := r.opponent()
		id, r.Enemy = k.ID, newEnemy(k, r.Depth(), r.Depth() == r.Area.Stages)
	}
	if r.game.Profile.addFoe(id) {
		r.game.save()
	}
	r.greet(id)
	if r.Hush() > 0 {
		r.sayOnce(quietSeen, textWatchHands)
	}
	r.Enemy.Fought = r.game.Profile.fights() + 1
	r.meet()
	if r.Leaves = false; !r.whole || r.Stage == 1 {
		r.Hero.begin(&r.Enemy.Fighter)
	}
	r.Enemy.begin(&r.Hero)
	if r.game.Profile.AtOnce() && (!r.whole || r.Stage == 1) {
		r.Hero.Energy = addEnergy(r.Hero.Energy, onceEnergy)
	}
	if r.meal.is(Sour) {
		r.Hero.Energy = addEnergy(r.Hero.Energy, r.meal.Good)
	}
	r.passOn(&last)
	r.Intro, r.Moment = introShown, Moment{}
	r.speak()
	r.chat()
}

// meet leaves a new enemy only what is known here.
func (r *Run) meet() {
	r.Hero.Whistle = r.Enemy.Whistle
	r.Hero.Inside = Nobody // the last one may have left without a defeat, see feud
	r.Enemy.Post = r.theirs
	r.Enemy.Tide, r.Enemy.Weather = r.Tide, r.Hero.Weather
	r.lay()
	l := r.game.Profile.lore()
	if !l[Burn] {
		r.Enemy.Power += r.Enemy.Power * r.Area.Cold / 100
	}
	if !r.Area.Unspoiled {
		l[r.Area.Teaches] = true
	}
	r.weigh()
	r.Enemy.know(l)
	r.soothe()
	if r.Hero.Applause != nil { // everybody there can do it, and nobody chooses it
		r.Enemy.Chains = append(r.Enemy.Chains, Chain{Skill: ovation, Empty: true})
	}
	r.slant()
	if r.place == nil {
		r.place = r.Area.tricks()
		if r.canPinch() {
			r.place = append(r.place, newPinch())
		}
		if who := r.game.Profile.Riding(); who != nil {
			r.place = append(r.place, newPocket(who))
		}
		if p := &r.game.Profile; p.AtOnce() {
			r.place = append(r.place, newAtOnce(p))
		}
		if r.meal != nil {
			r.place = append(r.place, r.meal)
		}
	}
	r.Enemy.Tricks = append(r.Enemy.Tricks, r.place...)
	r.Enemy.tells = func(key, line string) bool {
		seen := r.game.Profile.has(key)
		r.sayOnce(key, line)
		return !seen
	}
	r.Enemy.asEnemy, r.Hero.against = &r.Enemy, r.Enemy.Tricks
	for _, t := range r.Enemy.Tricks {
		t.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero, Rng: r.game.rng})
	}
}

// Between reports whether the run pauses between two enemies.
func (r *Run) Between() bool {
	return r.pause > 0
}

// Fleeing reports whether the run asks if the player wants to give up.
func (r *Run) Fleeing() bool {
	return r.fleeAsks > 0
}

// layout rebuilds the buttons to match the state of the run.
func (r *Run) layout() {
	if r.Outcome != Fighting && r.Passes() {
		r.ButtonList = ButtonList{}
		return
	}
	if r.Outcome != Fighting {
		r.ButtonList = ButtonList{Buttons: []Button{{
			Label: textContinue, Area: Rect{170, 376, 300, 104},
			Disabled: r.Ended < continueAfter, Do: r.leave,
		}}}
		return
	}
	if r.Paused {
		r.Buttons = []Button{
			{Label: textContinue, Area: Rect{170, 176, 300, 100}, Do: r.togglePause},
			{Label: textGiveUp, Area: Rect{170, 288, 300, 84}, Do: r.leave},
		}
		r.Skills = 0
		return
	}
	if r.Speaking() {
		r.Skills = 0
		if label := r.Words.Button(); label != "" {
			r.Buttons = []Button{{Label: label, Area: deedArea, Disabled: r.Words.Age < slideAfter, Do: r.hear}}
			return
		}
		r.Buttons = []Button{
			{Label: textContinue, Area: Rect{0, 72, 640, 408}, Disabled: r.Words.Age < slideAfter, Do: r.hear},
			{Label: TextSkip, Area: Rect{528, 0, 112, 72}, Disabled: r.Words.Age < slideAfter, Do: r.skip},
		}
		return
	}
	if r.Asking() {
		r.Buttons, r.Skills = r.venture.asks(r), 0
		for i := range r.Buttons {
			r.Buttons[i].Disabled = r.Buttons[i].Disabled || r.asked < askedAfter
		}
		return
	}
	switch t := r.Enemy.Trail; {
	case r.Forking():
		r.forkButtons()
	case t != nil && t.Closed:
		r.Buttons, r.Skills = []Button{{Label: textRing, Area: BellArea, Disabled: !t.Opens(), Do: r.ring}}, 0
	default:
		if r.Buttons, r.Skills = r.offers(), 0; len(r.Buttons) == 0 {
			r.setSkills(&r.Hero, &r.Enemy.Fighter)
		}
	}
	if h := r.Hall; h != nil {
		for i := range r.Buttons {
			press, piece := r.Buttons[i].Do, &Pieces[i+1]
			r.Buttons[i].Do = func() {
				switch {
				case h.Tired:
					r.disturb()
					return
				case r.Hero.PartnerSleeps && piece.Hers:
					r.say(textRivaAsleep)
				}
				press()
			}
		}
	}
	if r.fights() {
		r.Buttons = append(r.Buttons, Button{Label: TextAuto, Area: r.clockArea(), Key: KeyA, Do: func() {
			if r.Hall != nil && r.Hall.Tired {
				r.disturb()
				return
			}
			r.Hero.strike(&r.Enemy.Fighter)
		}})
		r.offerAtOnce()
	}
	r.offerPeace()
	flee := Button{Label: textFlee, Area: Corner, Do: r.flee}
	if r.Fleeing() { // somewhere else, so that a double tap does not flee
		flee.Label, flee.Area = textConfirm, Rect{210, 0, 220, 76}
	}
	r.Buttons = append(r.Buttons, Button{Label: textPause, Area: PauseCorner, Do: r.togglePause}, flee)
}

// fights reports whether the skills and the clock can be pressed.
func (r *Run) fights() bool {
	return r.Skills > 0 && r.Outcome == Fighting && !r.Paused && !r.Forking()
}

// togglePause stops the fight, or goes on with the same skill selected as before.
func (r *Run) togglePause() {
	r.Paused = !r.Paused
	if !r.Paused {
		r.Selected = r.chosen
		return
	}
	r.chosen = r.Selected
	if r.chosen >= r.Skills { // the button of the pause itself, which would only stop the fight again
		if r.chosen = 0; r.Forking() {
			r.chosen = roadless
		}
	}
	r.Selected, r.fleeAsks = 0, 0
}

// flee gives up the run. It asks once, so that a stray tap does no harm.
func (r *Run) flee() {
	if r.fleeAsks == 0 {
		r.fleeAsks = fleeConfirm
		return
	}
	r.leave()
}

// leave goes back to the area, where the next try is one press away. After the
// first victory over the boss it is the map, where the story goes on, and so it is once
// the run has opened the way to somewhere else. What the run brought is shown first.
func (r *Run) leave() {
	if r.venture != nil {
		r.venture.over(r)
		r.game.save()
		return
	}
	g := r.game
	g.save() // quests and challenges count what was done in a fight that was given up
	area := func() {
		if r.first || g.onward(r.Area) {
			g.showMap(r.Area.ID)
			if towns := g.Profile.opened(r.Area); towns != "" {
				g.tell(towns)
			}
			return
		}
		g.showBriefing(r.Area)
	}
	home := func() { g.openPack(area) } // after a scene the evening can wait
	switch {
	case r.part != nil:
		g.tellOnce([]Scene{r.part.Before}, func() {
			g.showFound(r.part, func() {
				g.tellOnce(append(g.Profile.afterwards(), g.Profile.visits()...), func() { g.showLessons(r.Area, home) })
			})
		})
	case r.won() && WorldOf(r.Area).ends(r.Area.ID) && !r.game.Profile.saw(WorldOf(r.Area).Ending): // the ship leaves, and in town one sees it
		g.tellOnce([]Scene{WorldOf(r.Area).Ending}, func() {
			g.tellOnce(g.Profile.runVisits(), func() {
				if step := g.Profile.home(); step != nil {
					g.showMap(step.Spot)
					return
				}
				if r.first {
					g.showLessons(r.Area, g.goHome)
					return
				}
				g.goHome()
			})
		})
	case r.Outcome != Fighting && len(g.Profile.untold(g.Profile.afterwards())) > 0:
		g.tellOnce(g.Profile.afterwards(), home)
	case r.Area.Told:
		home()
	default:
		g.openPack(func() { g.nightfall(area) })
	}
}

// Update handles one frame: input first, then time passes.
func (r *Run) Update(in Input, dt time.Duration) {
	if r.Speaking() {
		r.talk(in, dt)
		return
	}
	if r.Shake.On() {
		if r.Shake.Firm || !in.pressed() && !in.moved() && !in.Pause {
			r.Shake.Age += dt
			return
		}
		r.Shake.Age = r.Shake.Lasts // and the press counts
	}
	if r.Forking() && !r.Paused {
		r.choose(in, dt)
		return
	}
	if r.Asking() && !in.Pause {
		r.asked += dt
		r.press(in)
		if r.game.Screen == Screen(r) {
			r.layout()
		}
		return
	}
	r.asked = 0
	paused := r.Paused
	switch {
	case in.Pause && r.Outcome == Fighting, in.Back && r.Paused:
		r.togglePause()
	case in.Back && r.Outcome == Fighting:
		r.flee()
	default:
		if r.fights() { // nothing is selected there, every button has its key
			if in.Up && !in.Confirm && in.Key == NoKey {
				in.Key = KeyUp
			}
			in.Up, in.Down, in.Left, in.Right = false, false, false, false
			if in.Confirm && in.Key == NoKey { // a skill in the same moment counts more
				in.Key = KeyA
			}
			in.Confirm = false
		}
		r.press(in)
	}
	if r.game.Screen != Screen(r) {
		return
	}
	if paused || r.Paused {
		r.layout()
		return
	}
	r.LevelUp = max(r.LevelUp-dt, 0)
	if r.Twist.Age += dt; r.Twist.then != "" && !r.Twist.Shown() {
		r.say(r.Twist.then)
	}
	r.Moment.Age += dt
	r.tell(dt)
	if r.Outcome != Fighting {
		r.Ended += dt
		if r.Passes() && r.Ended >= backAfter {
			r.leave()
			return
		}
		r.Hero.recover(dt)
		r.Enemy.recover(dt)
		r.layout()
		return
	}
	r.fleeAsks = max(r.fleeAsks-dt, 0)
	r.advance(dt)
	r.layout()
}

func (r *Run) advance(dt time.Duration) {
	hero, enemy := &r.Hero, &r.Enemy
	if r.pause > 0 {
		hero.recover(dt)
		enemy.recover(dt)
		r.pause -= dt
		if r.pause <= 0 {
			if r.aside != nil {
				r.nextLittle()
			} else {
				r.next()
			}
		}
		return
	}

	if r.Hall != nil && r.Hall.Tired {
		r.settle(dt)
		return
	}
	r.Intro = max(r.Intro-dt, 0)
	if r.drill() {
		return
	}
	if r.Offered() == 0 { // nobody fights while there is something to answer
		r.Time += dt
	}
	r.stamp(dt)
	r.flow(dt)
	if r.Tide != nil {
		r.Tide.pass(dt)
		if r.hints && r.Intro == 0 {
			r.hints = false
			r.say(textTides)
		}
	}
	if r.Area.Moody && r.Stage == 1 && r.Intro == 0 && !r.game.Profile.has(moodsKey) {
		r.game.Profile.Seen = append(r.game.Profile.Seen, moodsKey)
		r.say(textMoods)
	}
	// A move that ends the fight explains nothing: the result is read there.
	if hero.Post != nil && len(hero.Post.Open) > 0 && r.Enemy.Alive() && r.Intro == 0 && !r.game.Profile.has(twiceKey) {
		r.game.Profile.Seen = append(r.game.Profile.Seen, twiceKey)
		r.say(textTwice)
	}

	r.explain()
	r.teachParry()
	if r.Lid != nil && r.Lid.Open {
		r.shut(dt)
		return
	}
	if enemy.Trail != nil && enemy.Trail.Closed {
		r.close(dt)
		return
	}
	if len(r.offers()) > 0 {
		r.wait(dt)
		return
	}
	low := hero.HP*4 < hero.MaxHP
	// The hero acts first; whoever falls does not strike back.
	hero.goOn(&enemy.Fighter)
	if enemy.Alive() { // an early finish may have beaten it, then nothing hurts the hero any more
		hero.advance(dt, &enemy.Fighter)
	}
	if hero.Applause != nil {
		r.applaud(dt)
	}
	enemy.feel(hero)
	if enemy.Alive() && hero.Alive() {
		enemy.act(dt, hero, r.game.rng)
		if m := enemy.Bar.Move; m != nil && enemy.Bar.Charged == 0 {
			switch {
			case m.Rewinds():
				r.say(textMidnight)
			case m.Holds():
				r.say(textNote)
			}
		}
		enemy.advance(dt, hero)
		if line := enemy.line; line != "" {
			r.say(line)
			enemy.line = ""
		}
	}

	if r.Hall != nil && hero.Alive() {
		r.listen(dt)
	}
	if r.Lid != nil && hero.Alive() {
		r.blow(dt)
	}
	if r.Ring != nil {
		r.cheer(dt)
	}

	if r.venture != nil {
		r.venture.act(r, dt)
	}
	r.wake()
	r.react(low, dt)
	switch {
	case !hero.Alive():
		if r.Outcome = Lost; r.Passes() {
			break
		}
		r.game.lost++
		r.Tip = r.game.console()
		r.game.Profile.ended(false)
		r.aided()
		if r.Stage == r.Area.Stages && r.Area.Scoutable() { // whoever got to the boss has not come for nothing
			r.Scouted = r.game.scout(r.Area)
		}
		r.game.save()
	case !enemy.Alive() && r.aside != nil: // the fight goes on
		r.pause = littlePause
	case !enemy.Alive() || enemy.yields:
		r.fallen()
		if !r.whole {
			hero.rest()
		}
		r.cleared()
	case r.parting:
		r.leaveInPeace()
	case len(enemy.little) > 0 && enemy.halved():
		r.callLittle()
	case enemy.naps && enemy.halved():
		enemy.fallAsleep()
		r.say(textNap)
	case enemy.mirrors && enemy.halved():
		enemy.mirrors, hero.Mirrored = false, true
		r.say(textMirrored)
	}
	if r.venture != nil {
		r.venture.watch(r)
	}
	r.watch((!enemy.Alive() || enemy.yields) && r.aside == nil)
	if r.Outcome == Fighting {
		r.rescue()
	}
}

// cleared rewards a fallen enemy and moves on, or ends the run after the boss.
func (r *Run) cleared() {
	if r.venture != nil {
		if r.pause = r.venture.fell(r); r.pause == 0 {
			r.Outcome = Won
		}
		return
	}
	r.game.Profile.Aided = ""
	if r.Hero.Deeds.Hurt == r.hurt && !r.Enemy.Parted {
		r.flawless++
	}
	r.hurt = r.Hero.Deeds.Hurt
	r.narrow = r.Hero.HP <= narrowHP && !r.Enemy.Parted

	share := r.Hero.HP * 100 / r.Hero.MaxHP
	r.health += share
	if r.xp += share; r.Behind {
		r.xp = 0
		if !r.Guard && r.Stage < r.Area.Stages {
			r.levelDown()
		}
	}
	for r.xp >= runXPPerLevel {
		r.xp -= runXPPerLevel
		r.levelUp()
	}

	r.passed()

	if r.Pays = r.Area.Gold; r.cheered() {
		r.Pays *= gladPays
	}
	if r.retold() {
		r.Pays = 0
	}
	if r.Guard {
		r.Pays *= guardGold
		r.Hero.heal(guardHeals, false, &r.Enemy.Fighter)
	}
	if r.Stage < r.Area.Stages {
		r.called = r.guarded()
		r.gold += r.Pays
		r.pause = stagePause
		return
	}

	if r.Enemy.Nodder != nil {
		r.say(textThinkAbout)
	}

	if r.retold() {
		r.Outcome = Won
		return
	}
	r.gold += r.Area.Gold * r.bossPays()
	points := r.Level - 1
	if r.Behind { // as many as from the front
		points = r.Area.Stages - 1
	}
	xp := r.health / max(r.Area.Stages, fullRun)
	p := &r.game.Profile
	if !p.beaten(r.Area.ID) && p.waitsAfter(r.Area) {
		xp += finaleXP
	}
	if !r.Area.Told {
		r.game.lost = 0
		p.ended(true)
	}
	if r.Area.Scoutable() {
		r.Scouted = r.game.scout(r.Area)
		for r.Area.FirstTin() && !p.beaten(r.Area.ID) && r.Scouted < ScoutSteps {
			r.Scouted = r.game.scout(r.Area)
		}
	}
	r.deliver()
	p.Gold += r.gold
	p.Points += points
	r.Crumbs = p.boast(&r.Area)
	rank := p.Rank
	p.addXP(xp)
	r.RankUp = p.risen(rank)
	r.Outcome = Won
	if r.Behind {
		r.through()
	}
	r.digested()
	r.Gold, r.XP = r.gold, xp
}

// waitsAfter reports whether what follows a finale, a world or a return to one, asks for a
// higher rank.
func (p *Profile) waitsAfter(a Area) bool {
	return slices.ContainsFunc(Worlds, func(w World) bool { return w.After == a.ID && p.Rank < w.Rank }) ||
		a.Duel && slices.ContainsFunc(sequels, func(s Sequel) bool { return s.area().After == a.ID && p.Rank < s.area().Rank })
}

func (r *Run) levelUp() {
	r.Level++
	r.LevelUp = levelUpShown
	r.Hero.MaxHP += heroHPPerLevel
	r.Hero.HP = min(r.Hero.HP+heroHPPerLevel, r.Hero.MaxHP)
	r.Hero.Power += heroPowerPerLevel
}
