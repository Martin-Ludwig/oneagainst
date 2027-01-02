package main

import (
	"cmp"
	"fmt"
	"math"
	"slices"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// skillX is the middle of each of the four buttons, a little towards the thumbs.
var skillX = [...]float32{70, 207, 433, 570}

func drawRun(g *core.Game, r *core.Run, view *scene, h *hud) {
	hero, foe := &r.Hero, &r.Enemy.Fighter
	view.visit(r.Area.Set)
	view.siege = r.Siege()
	view.beside, view.crate, view.slosh = r.Ring, r.Lid, r.Enemy.Slosh
	view.drifted = r.Road != nil && r.Road.Drifted
	view.waiting, view.leaves = r.Waiting(), r.Leaves && !slices.ContainsFunc(signsOf(r), func(s display) bool { return s.stays })
	view.still, view.nap = r.Paused, r.Enemy.Asleep > 0 || r.Enemy.Dozes > 0 || r.Hall != nil && r.Hall.Tired
	view.freed = g.Profile.Beaten(r.Area.Set)
	if later := view.here.frees; later != "" {
		view.freed = g.Profile.Passed(later)
	}
	view.form, view.pose = formOf(r), poseOf(r)
	view.boss, view.fight = r.Enemy.Boss, r.Depth()
	view.nodder, view.voting = r.Enemy.Nodder, r.Enemy.Voting()
	view.flows(r)
	view.soured(r.Enemy.Temper)
	view.slant(r.Enemy.House)
	view.sand, view.again = r.Enemy.Sand, g.Profile.Trips[r.Area.ID] > 0
	if t := r.Enemy.Trail; t != nil && t.Closed {
		view.fallen = min(float32(t.Since)/float32(500*time.Millisecond), 0.99)
	}
	h.catches = r.Enemy.House.Falling()
	h.closed, h.named = r.Enemy.Trail != nil && r.Enemy.Trail.Closed, 0
	if a := r.Enemy.Asking; a != nil {
		view.fallen = min(float32(a.Age)/float32(stumbles/3), 0.99)
	}
	if view.greeting = r.Greeting(); view.moment.Gesture != core.Relief && r.Moment.Gesture == core.Relief {
		view.breathe()
	}
	view.moment = r.Moment
	view.follow(hero, foe, r.Stage*10+r.Turn) // every enemy steps up anew
	progress := float32(1)                    // the boss comes at dusk
	if r.Area.Stages > 1 {
		progress = float32(r.Depth()-1) / float32(r.Area.Stages-1)
	}
	if s := view.siege; s != nil { // night falls until the boss comes
		progress = 1 - float32(s.Left())/float32(core.RaidLasts)
	}
	if r.Hall != nil { // the lamps go on for everybody who wakes
		view.morning = approach(view.morning, float32(r.Hall.Awake())/core.HallSeats, 2.5, rl.GetFrameTime())
		progress = view.morning
	} else if view.here.crowd == "buckets" { // and here for every bucket
		view.morning = approach(view.morning, float32(r.Buckets())/core.TubBuckets, 2.5, rl.GetFrameTime())
		progress = view.morning
	} else if r.Area.Duel { // it is always the same hour, but the sky shows what the foe has sold of it
		view.morning = approach(view.morning, r.Enemy.Morning(), 2.5, rl.GetFrameTime())
		progress = view.morning
	}
	h.peace = slices.ContainsFunc(signsOf(r), func(s display) bool { return s.peace })
	h.dress = ""
	view.far, view.keeps, view.bare, view.clothes = "", [2]string{}, false, [2]string{}
	view.away, view.firm, view.down = false, false, ""
	h.dark, h.push, h.clocked = false, 0, false
	view.unsaid = r.Hush() >= core.NoHealth
	if r.ShipDone() {
		view.far = strconv.Itoa(core.PartsOfShip)
	}
	for _, s := range signsOf(r) {
		if s.far != "" {
			view.far = s.far
		}
		view.clothes = [2]string{cmp.Or(s.his, view.clothes[0]), cmp.Or(s.hers, view.clothes[1])}
		view.away, view.firm = view.away || s.away, view.firm || s.firm
		view.down = cmp.Or(s.down, view.down)
		h.dark, h.push = h.dark || s.dark, h.push+s.push
		if s.push != 0 {
			view.foe.home = foeX + s.push
		}
		view.bare, h.dress = view.bare || s.bare, cmp.Or(s.costume, h.dress)
		view.keeps = [2]string{cmp.Or(s.him, view.keeps[0]), cmp.Or(s.her, view.keeps[1])}
	}
	view.floor = func() {
		h.stamped(r.Stamps)
		towel(r.Enemy.Whistle)
		h.mailed(r)
		h.under(r)
	}
	view.gladly(r)
	view.draw(hero, foe, progress)
	view.floor = nil
	h.flood(r.Enemy.Sand)
	h.shade()

	if r.Outcome != core.Fighting && r.Leaves { // nobody has won yet
		h.text(r.Twist.Text, 320, 60, 4*pop(r.Ended), 0.5, rl.White)
		return
	}
	if r.Outcome != core.Fighting && r.Passes() {
		text, z := core.TextVictory, float32(7)
		if r.Outcome == core.Lost {
			text = core.TextDefeated
		}
		h.text(text, 320, 60, z*pop(r.Ended), 0.5, rl.White)
		return
	}
	if r.Outcome != core.Fighting {
		h.result(g, r)
		return
	}
	if r.Speaking() {
		h.words(r)
		return
	}
	if r.Forking() {
		h.fork(r)
		return
	}
	if s := view.siege; s != nil && r.Asking() {
		h.volunteers(s, r, view)
		return
	}
	if r.Shake.On() && r.Shake.Firm { // nothing else counts now
		return
	}
	h.greeting, h.gallery = r.Intro > 0, r.Hall != nil
	if r.Hall != nil {
		view.audience(r.Hall, h)
	}
	switch view.here.crowd {
	case "buckets":
		view.buckets(r)
	case "bigstamp":
		view.approved(foe)
	}
	h.hidden, h.hush = r.Enemy.Hides(), r.Hush()
	wide := float32(290)
	if r.Ring != nil {
		wide = 232
	}
	h.crowded = r.Twist.Shown() && textWidth(r.Twist.Text, 2) > wide
	h.low = r.AtOnce() != nil
	h.duel(view, hero, foe, r.Enemy.Overtime, g.Profile.Rank == 1)
	if r.Hall != nil {
		h.quiet(r.Hall)
	}
	if r.Drills() && !r.Paused {
		h.drill()
	}
	h.ringside(r)
	h.twoOfThem(view, &r.Enemy)
	h.tricks(r, view)
	h.mood(r)
	if r.Paused {
		h.paused(r)
		return
	}
	h.pause(0.6)
	h.before(r)

	// The way to the boss and the names show only while nothing else happens.
	show := smooth(float32(r.Intro) / float32(400*time.Millisecond))
	if r.Between() {
		show = 1
	}
	if r.Fleeing() {
		h.confirm(r.Buttons[len(r.Buttons)-1])
	} else {
		h.leave(0.6)
		if view.siege != nil {
			h.besieged(view.siege, show)
		} else if show > 0 && r.Hall == nil {
			stages, stage := r.Way()
			h.trail(stages, stage, 320, 28, 22, show)
			if n := r.Floor(); n > 0 {
				h.text(fmt.Sprintf(core.TextFloor, n), 200, 21, 2, 1, with(ivory, show)) // before the way to the boss
			}
			if r.Area.Counts && !r.Passes() {
				h.text(core.PlaceInLine(stages-r.Depth()+1), 200, 21, 2, 1, with(ivory, show))
			}
			if r.Time > 0 { // for the challenges against the clock
				h.text(core.Clock(r.Time), 578, 18, 3, 1, with(ivory, show))
			}
			if !r.Between() {
				if r.Stage == 1 && !r.Twist.Shown() {
					h.text(r.Area.Place, heroX, 52, 3, 0.5, with(ivory, show)) // the foe has its name on the other side
					if r.Night != nil {
						h.text(r.Night.Name, heroX, 78, 2, 0.5, with(gold, show))
					}
				}
				top := view.dial().top - 46
				moves := calls(foe) && foe.Last.Age <= calloutShown || top < 43 && foe.LoadsBig()
				if !moves { // its first move is named in the same place
					h.text(foe.Name, foeX, max(top, 43), 3, 0.5, with(ivory, show))
				}
			}
		}
	}
	under, edge := float32(58), float32(12) // of what is said above the hero
	if r.Hall != nil {
		under = 68
	}
	if r.Ring != nil { // its sign is there
		edge = 70
	}
	if r.LevelUp > 0 {
		y := float32(84)
		if r.Twist.Shown() && textWidth(r.Twist.Text, 2) > 302-edge { // that has two lines
			y = 108
		}
		h.text("Level "+strconv.Itoa(r.Level), heroX, y, 3, 0.5, with(rl.White, float32(r.LevelUp)/float32(400*time.Millisecond)))
	}
	if e := &r.Enemy; e.Late && e.Since < morningShown && !r.Fleeing() {
		h.text(core.TextMorning, heroX, 54, 3*pop(e.Since), 0.5, with(gold, 4*(1-float32(e.Since)/float32(morningShown))))
	} else if t := r.Twist; t.Shown() && !r.Fleeing() {
		show := 4 * (1 - float32(t.Age)/float32(core.TwistShown))
		z, c, wide := 2*pop(t.Age), with(gold, show), 302-edge
		if textWidth(t.Text, 2) > wide { // the right half belongs to the calls of the foe
			x := max(heroX, edge+wide/2)
			h.backing(lines(t.Text, 2, wide), x, under, show)
			h.paragraph(t.Text, x, under, 2, 0.5, wide, c)
		} else {
			x := max(onLeft(t.Text, 2), textWidth(t.Text, 2)/2+edge)
			h.backing([]string{t.Text}, x, under, show)
			h.text(t.Text, x, under, z, 0.5, c)
		}
	} else if r.Enemy.Asleep > 0 && !r.Fleeing() {
		hint := fmt.Sprintf(core.TextAsleep, core.NapHit)
		h.text(hint, onLeft(hint, 2), 58, 2, 0.5, gold)
	} else if !r.Fleeing() {
		h.headline(r)
	}
	if r.Skills == 0 { // in a fight every button has its key
		h.frame(r.ButtonList)
	}
}

// confirm asks once more before a run is given up.
func (h *hud) confirm(b core.Button) {
	a := b.Area
	box(float32(a.X), 4, float32(a.W), float32(a.H)-8, with(ink, 0.88))
	h.corners(core.Rect{X: a.X - 4, Y: 0, W: a.W + 8, H: a.H})
	h.text(b.Label, 320, 24, 4, 0.5, ivory)
	if h.keys {
		h.key("B", float32(a.X+a.W), 14)
	}
}

// words are said before the fight.
func (h *hud) words(r *core.Run) {
	if r.Words.Button() != "" {
		h.deed(r.Buttons[0])
		return
	}
	h.say(r.Words)
	h.skip(1)
}

// backing is a dark plate behind lines of size 2 around x, where the sky may be bright.
func (h *hud) backing(lines []string, x, y, alpha float32) {
	var width float32
	for _, line := range lines {
		width = max(width, textWidth(line, 2))
	}
	box(x-width/2-8, y-5, width+16, float32(20*len(lines))+10, with(ink, min(alpha, 1)*0.72))
}

// deed is the only button there is when the story waits for the player.
func (h *hud) deed(b core.Button) {
	a := b.Area
	x, y, w, height := float32(a.X), float32(a.Y), float32(a.W), float32(a.H)
	if !b.Disabled {
		h.shine(x+w/2, y+height/2, w*1.3, height*2, with(gold, 0.25+0.2*pulse(1)))
	}
	h.action(b.Label, a, true)
	if h.keys {
		h.key("A", x+w, y+8)
	}
}

// onLeft is the middle of a line above the hero that does not leave the screen.
func onLeft(line string, z float32) float32 { return max(heroX, textWidth(line, z)/2+12) }

// pause is the way to stop a fight, in the top right corner.
func (h *hud) pause(alpha float32) {
	for _, x := range [...]float32{595, 609} {
		box(x-2, 20, 12, 24, with(ink, alpha))
		box(x, 22, 8, 20, with(ivory, alpha))
	}
	if h.keys {
		h.key(pauseKey, 602, 60)
	}
}

// paused lies over a fight that stands still. How far it is stays visible.
func (h *hud) paused(r *core.Run) {
	box(0, 0, screenWidth, screenHeight, with(ink, 0.78))
	if stages, stage := r.Way(); stages > 1 {
		h.trail(stages, stage, 320, 28, 22, 1)
	}
	h.text(core.Clock(r.Time), 620, 18, 3, 1, ivory)
	h.text(core.TextPaused, 320, 88, 7, 0.5, rl.White)
	goOn, giveUp := r.Buttons[0], r.Buttons[1]
	h.action(goOn.Label, goOn.Area, true)
	h.plate(giveUp.Area)
	h.text(giveUp.Label, 320, float32(giveUp.Area.Y+giveUp.Area.H/2)-10, 3, 0.5, ivory)
	h.selection(r.ButtonList)
}

// morningShown is how long it is said that the morning is for sale.
const morningShown = 2400 * time.Millisecond

// lotX is where the price tag hangs on a button, beside the HP above it.
var lotX = [...]float32{0, 32, -34, -30}

// drawArrival is shown while the pictures of an area are on their way.
func drawArrival(r *core.Run, view *scene, h *hud) {
	view.drawMenu(0.35, nil)
	h.text(r.Area.Place, 320, 190, 4, 0.5, ivory)
	view.dots(320, 240, 1)
}

// shade darkens the foreground, so that the buttons need no frames.
func (h *hud) shade() {
	dark := rl.Color{R: 14, G: 11, B: 22, A: 235}
	rl.DrawRectangleGradientV(0, 318, screenWidth, 60, with(dark, 0), dark)
	rl.DrawRectangle(0, 378, screenWidth, screenHeight-378, dark)
}

// duel draws everything the player needs to know in a fight. overtime is how
// often the foe grew stronger, names shows what the buttons do.
func (h *hud) duel(view *scene, hero, foe *core.Fighter, overtime int, names bool) {
	if low(hero) && hero.Alive() {
		h.danger()
	}
	if foe.Alive() && !view.leaves {
		d := view.dial()
		if hero.Drift > 0 {
			h.slack(d, hero)
		} else if !h.closed && hero.Duet != nil {
			h.bothBars(d, hero, foe)
		} else if !h.closed && ringed(hero, foe) {
			h.ring(d, hero)
			h.parry(d, hero, foe)
		}
		h.tide(hero)
		h.ruling(hero.Stamps)
		h.counter(d, hero)
		h.applause(d, hero, foe)
		h.queued(d, foe)
		h.intent(d, foe, hero)
		h.health(foe, foeX)
		h.clothed(foe.Hem)
		h.statuses(&h.foe, foe, foeX+max(122, d.r+16), 1)
		if overtime > 0 {
			h.status(core.Rage, foeX+66, 300, 32*(1+0.12*pulse(2)), rl.White)
			h.text("+"+strconv.Itoa(overtime), foeX+84, 306, 2, 0, ivory)
		}
	}
	h.chained(hero.Pull, hero)
	h.health(hero, heroX)
	h.statuses(&h.hero, hero, heroX-122, -1)
	h.hits(hero, foe, heroX, -1)
	beside := foeX + view.dial().r - 88 // a large body, too
	if foe.Oven != nil {                // and beside its thermometer
		beside -= 44
	}
	h.hits(foe, hero, beside, 1)
	h.verdict(hero, foe, foeX+84)
	h.verdict(foe, hero, heroX-84)
	if l := hero.Last; l.Move != nil && (l.Move.Skill.Slot != core.Auto || l.Followed != nil || l.Early) {
		h.callout(hero, heroX, 132, 4)
	}
	if foe.Alive() && !foe.LoadsBig() && calls(foe) {
		if y := view.dial().top - 62; h.greeting { // instead of its name, below the way to the boss
			h.callout(foe, foeX, max(y+26, 54), 3)
		} else if h.gallery {
			h.callout(foe, foeX, 66, 3)
		} else if y >= 32 {
			h.callout(foe, h.beside(foe.Last.Move.Name, foeX, 4), y, 4)
		} else { // small, because the next move of a tall one is shown right below
			h.callout(foe, h.beside(foe.Last.Move.Name, foeX, 3), 16, 3)
		}
	}
	if h.closed { // there is nothing left to do but to ring
		return
	}
	h.clock(hero, foe)
	for i := 1; i < len(hero.Chains); i++ {
		h.costume = h.dress
		h.skill(hero, foe, i, names && h.dress == "")
		h.costume = ""
	}
}

// calls reports whether the last move of a foe is worth its name.
func calls(foe *core.Fighter) bool {
	m := foe.Last.Move
	return foe.Current() != nil && m != nil && (m.Big || m.Skill.Slot != core.Auto)
}

func low(f *core.Fighter) bool { return f.HP*10 < f.MaxHP*3 }

// danger closes in from the edges when the hero is about to fall.
func (h *hud) danger() {
	c := rl.Color{R: 150, G: 0, B: 24, A: uint8(110 + 40*pulse(1.5))}
	none := with(c, 0)
	rl.DrawRectangleGradientH(0, 0, 110, screenHeight, c, none)
	rl.DrawRectangleGradientH(screenWidth-110, 0, 110, screenHeight, none, c)
}

// health shows the HP between the flowers.
func (h *hud) health(f *core.Fighter, x float32) {
	if !f.Alive() || f.Safe || h.peace || h.hush >= core.NoHealth && x == foeX { // nobody can lose any more
		return
	}
	if f.Ends != nil {
		h.twoEnds(f)
		return
	}
	if x == foeX {
		x += h.push
		if h.dark {
			shroud(x, 312, 24, 12)
			return
		}
	}
	z, y, c := float32(3), float32(311), ivory
	if low(f) {
		z, y = 4, 307
	}
	if n := len(f.Hits); n > 0 && f.Hits[n-1].Age < 200*time.Millisecond { // it feels the hit
		c = rl.Color{R: 255, G: 90, B: 72, A: 255}
		if f.Hits[n-1].HP > 0 {
			c = good
		}
	}
	h.text(strconv.Itoa(f.HP), x, y, z, 0.5, c)
}

// pop makes something new jump into view: it starts large and settles.
func pop(age time.Duration) float32 {
	return 1 + 0.9*(1-smooth(float32(age)/float32(140*time.Millisecond)))
}

// hits lets the latest changes of HP jump out of a figure. The numbers of a
// move that hits several times come one after the other.
func (h *hud) hits(f, by *core.Fighter, x, side float32) {
	if h.hush >= core.NoNumbers {
		return
	}
	for _, hit := range f.Hits {
		if hit.Age < 0 || h.peace && hit.HP <= 0 {
			continue
		}
		age := float32(hit.Age) / float32(core.HitShown)
		n := max(hit.HP, -hit.HP)
		text, c := strconv.Itoa(n), rl.White
		z, y, away := min(4+float32(n)/8, 9), float32(186), float32(84)
		if hit.HP > 0 {
			text, c = "+"+text, good
		}
		if hit.Tick {
			z, y, away = 3, 246, 62
			if color, ok := statusColors[hit.By]; ok {
				c = color
			}
		} else {
			if by.Last.Heavy && hit.HP < 0 && hit.Age <= by.Last.Age { // with the weight of the low tide
				z, c = z*1.3, lowWater
			}
			z *= pop(hit.Age)
		}
		away += 34 * float32(hit.Nth%3)
		y -= 26 * float32(hit.Nth%3)
		half := textWidth(text, z)/2 + 6
		// It stays solid until it goes: a pale number is lost in front of a bright sky.
		mid := min(max(x+side*away, half), screenWidth-half)
		top := y - 30*smooth(age*2) - z*3.5
		h.text(text, mid, top, z, 0.5, with(c, 5*(1-age)))
		if hit.Mail && age < 0.8 { // it was delivered
			sender := hisPost
			if (side > 0) != (hit.HP > 0) { // what hurts one comes from the other
				sender = oursPost
			}
			sketch(envelope[:], min(mid+half, screenWidth-22), top+z*3.5-6, sender)
		}
	}
}

// verdict says in words why the last move of a fighter did not do what it
// should: next to the one it was aimed at.
func (h *hud) verdict(f, foe *core.Fighter, x float32) {
	const shown = 900 * time.Millisecond
	say := func(word string, age time.Duration, y, z float32, c rl.Color) {
		z *= pop(age)
		half := textWidth(word, z)/2 + 6
		at := min(max(x, half), screenWidth-half)
		h.text(word, at, y-z*3.5, z, 0.5, with(c, 4*(1-float32(age)/float32(shown))))
	}
	if l := f.Last; l.Move != nil && l.Age < shown {
		blue := rl.Color{R: 160, G: 208, B: 255, A: 255}
		switch {
		case l.Bounced:
			say(core.TextBounced, l.Age, 178, 4, blue)
		case l.Missed:
			say(core.TextMissed, l.Age, 178, 5, rl.White)
		case l.Resisted:
			say(core.TextResisted, l.Age, 122, 3, blue)
		case h.peace:
		case l.Blocked > 0 && l.Blocked >= l.Damage:
			say(core.TextBlocked, l.Age, 178, 4, blue)
		case l.Blocked > 0:
			say(core.TextBlocked, l.Age, 214, 2, blue)
		}
	}
	if l := foe.Lost; l.Broken && l.Age < shown {
		say(core.TextInterrupted, l.Age, 146, 4, gold)
	} else if l.Kept && l.Age < shown {
		say(core.TextNoSale, l.Age, 146, 5, gold)
	}
}

// calloutShown is how long the name of a move stays after it took effect.
const calloutShown = 750 * time.Millisecond

// callout names the move that just took effect, so that nobody has to guess
// whether it did. Great moves are as large as most.
func (h *hud) callout(f *core.Fighter, x, y, most float32) {
	if h.hush >= core.NoNames {
		return
	}
	if l := f.Last; l.Move != nil && l.Age < calloutShown && (f.Lost.Move == nil || l.Age <= f.Lost.Age) {
		out := with(rl.White, 4*(1-float32(l.Age)/float32(calloutShown)))
		z := float32(3)
		if l.Move.Big || l.Move.Interrupts() {
			z = most
		}
		z *= pop(l.Age)
		half := textWidth(l.Move.Name, z)/2 + 8
		x = min(max(x, half), screenWidth-half)
		c := rl.ColorLerp(lightOf(l.Move), rl.White, 0.25)
		c.A = out.A
		h.text(l.Move.Name, x, y-z*3.5, z, 0.5, c)
		if from := l.Followed; from != nil { // it got help from the move before
			c := rl.ColorLerp(lightOf(from), rl.White, 0.25)
			c.A = out.A
			h.text(fmt.Sprintf(core.TextFollowed, from.Name), x-44, y+20, 3, 0, c) // beside the numbers
		} else if l.Linked != 0 {
			c := rl.ColorLerp(colorOf(l.Linked), rl.White, 0.25)
			c.A = out.A
			h.text(fmt.Sprintf(core.TextFollowed, l.Linked.Name()), x-44, y+20, 3, 0, c)
		} else if l.TurnedOn {
			h.text(fmt.Sprintf(core.TextTurnedOn, core.LastingSeconds), x, y+20, 2, 0.5, with(rl.White, float32(c.A)/255))
		}
	}
}

// timing judges when the player pressed. It stands above the name of the
// move at the hero, because the chain of the foe takes the place at the ring.
func (h *hud) timing(text string, age time.Duration, c rl.Color) {
	foot := float32(108)
	if h.crowded { // two lines are said above
		foot = 130
		if h.gallery {
			foot = 140
		}
	}
	z := 3 * pop(age)
	h.text(text, heroX, foot-z*7, z, 0.5, c)
}

// dial is the place of the ring around the foe.
type dial struct{ x, y, r, top float32 }

// arc draws a part of the ring. Shares run clockwise from the top.
func (d dial) arc(r, from, to, width float32, c rl.Color) {
	if to <= from {
		return
	}
	rl.DrawRing(rl.Vector2{X: d.x, Y: d.y}, r-width/2, r+width/2, from*360-90, to*360-90, int32(8+88*(to-from)), c)
}

func (d dial) at(share, r float32) (x, y float32) {
	a := (share*2 - 0.5) * math.Pi
	return d.x + r*cos(a), d.y + r*sin(a)
}

// ring is the charge bar of the hero, bent around the foe. The gate at its
// end is where the next press finishes early; two beats lead up to it.
func (h *hud) ring(d dial, f *core.Fighter) {
	gate, hot := float32(max(f.Bar.Threshold(), 0))/100, f.Bar.InZone()
	m := f.Bar.Move
	if m != nil {
		d.arc(d.r, 0, 1, 7, with(ink, 0.45))
		d.arc(d.r, 0, 1, 2, with(ivory, 0.5))
	}

	alpha, fill := float32(1), hollow
	if m == nil {
		alpha = 0.6
	}
	d.arc(d.r, gate-0.004, 1.004, 20, with(ink, alpha))
	d.arc(d.r, gate, 1, 14, with(ivory, alpha))
	if hot {
		d.arc(d.r, gate, 1, 14, rl.White)
	} else {
		d.arc(d.r, gate+0.009, 0.991, 8, with(fill, alpha))
	}

	if m != nil {
		p, c := f.Bar.Progress(), lightOf(m)
		d.arc(d.r, 0, p, 9, ink)
		d.arc(d.r, 0, p, 5, c)
		for _, beat := range [...]float32{gate / 3, gate * 2 / 3} {
			if gate == 0 {
				break
			}
			x, y := d.at(beat, d.r)
			r, tint := float32(6), ivory
			if p >= beat {
				r, tint = 8.5, rl.White
			}
			diamond(x, y, r+3, ink)
			diamond(x, y, r, tint)
		}
		x, y := d.at(p, d.r)
		if hot {
			h.shine(x, y, 90, 90, rl.White)
			c = rl.White
		}
		size, edge := float32(32), float32(2)
		if m.Big {
			size, edge = 48, 3
		}
		h.turn(d, f)
		h.framed(m.Skill, m.Stage, x, y, size, edge, c, rl.White)
	}

	h.ending(d, f, gate)
}

// ending shows how the last move ended: an early finish bursts outwards, a move thrown away
// crumbles.
func (h *hud) ending(d dial, f *core.Fighter, gate float32) {
	if l := f.Last; l.Move != nil && l.Early && l.Age < 350*time.Millisecond {
		e := float32(l.Age) / float32(350*time.Millisecond)
		out := smooth(e)
		d.arc(d.r+44*out, gate-0.04, 1.04, 10*(1-e)+2, with(rl.White, 1-e))
		d.arc(d.r+22*out, 0, 1, 3, with(lightOf(l.Move), 1-e))
	}
	if l := f.Last; l.Move != nil && l.Early && l.Age < calloutShown && (f.Lost.Move == nil || l.Age <= f.Lost.Age) {
		text, c := core.TextEarly, rl.White
		if l.Parries {
			text, c = core.TextParried, gold
		}
		h.timing(text, l.Age, with(c, 4*(1-float32(l.Age)/float32(calloutShown))))
	}
	if l := f.Lost; l.Move != nil && !l.Broken && l.Age < calloutShown && (f.Last.Move == nil || l.Age < f.Last.Age) {
		h.timing(core.TextTooEarly, l.Age, with(bad, 4*(1-float32(l.Age)/float32(calloutShown))))
	}
	if l := f.Lost; l.Move != nil && l.Age < 450*time.Millisecond {
		e := float32(l.Age) / float32(450*time.Millisecond)
		for i := range 9 {
			x, y := d.at(max(l.Progress-float32(i)*0.025*(0.4+l.Progress), 0), d.r+float32(i%3-1)*14*e)
			c := lightOf(l.Move)
			if i%2 == 1 {
				c = locked
			}
			box(x-4, y-4+e*e*70, 8, 8, with(c, 1-e))
		}
	}
}

// The colours of high and low tide. One is much lighter than the other, and their signs
// have different shapes, so nobody has to tell them apart by color.
var (
	highWater = rl.Color{R: 150, G: 224, B: 255, A: 255}
	lowWater  = rl.Color{R: 255, G: 158, B: 64, A: 255}
)

func water(low bool) (sign string, c rl.Color) {
	if low {
		return "anchor", lowWater
	}
	return "wave", highWater
}

// tide is the clock of the tides between the fighters. It empties until the tide turns,
// and in the last second it shows in turns what comes next. Above it stands what it does.
func (h *hud) tide(f *core.Fighter) {
	const x, y, r = 320, 236, 21
	t := f.Tide
	if t == nil {
		return
	}
	low := t.Low
	if t.Turns() && pulse(3) > 0.5 {
		low = !low
	}
	sign, c := water(low)
	z := pop(t.Age)
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, (r+7)*z, with(ink, 0.85))
	rl.DrawRing(at, r*z, (r+4)*z, -90, 270, 40, with(locked, 0.6))
	_, now := water(t.Low)
	rl.DrawRing(at, r*z, (r+4)*z, -90, -90+360*t.Share(), 40, now)
	h.mark(sign, x, y+marks[sign].h, 2, solid, c)
	// What the tide does stands there all the time, since nobody can guess it from the name.
	name, does := t.Says()
	wide := max(textWidth(name, 2), textWidth(does, 2)) + 12
	box(x-wide/2, y-79, wide, 46, with(ink, 0.45))
	h.text(name, x, y-76, 2, 0.5, now)
	h.text(does, x, y-54, 2, 0.5, ivory)
}

// turn marks in the ring where the tide will change before a big move lands, and that
// the move will be heavy.
func (h *hud) turn(d dial, f *core.Fighter) {
	if f.Tide == nil || !f.Bar.Move.Big {
		return
	}
	if at, ok := f.TurnsAt(); ok {
		_, c := water(!f.Tide.Low)
		d.arc(d.r, at-0.008, at+0.008, 26, ink)
		d.arc(d.r, at-0.004, at+0.004, 22, c)
	}
	if f.LandsLow() {
		x, y := d.at(f.Bar.Progress(), d.r+40)
		h.mark("anchor", x, y+16, 2, solid, lowWater)
	}
}

// counter counts moves in a row, next to the gate. It falls when they end.
func (h *hud) counter(d dial, f *core.Fighter) {
	x, foot := d.x-0.78*d.r, d.y-0.75*d.r
	if h.clocked && foot < 130 { // a clock hangs there
		x, foot = d.x-d.r-14, d.y-0.1*d.r
	}
	if n := f.Bar.Counter; n > 1 {
		z, c, up := float32(4), ivory, float32(0)
		if n >= 10 {
			z = 5
		}
		if l := f.Last; l.Move != nil && !l.Move.Skill.Instant() && l.Age < 160*time.Millisecond {
			c, up = rl.White, 6*(1-float32(l.Age)/float32(160*time.Millisecond))
		}
		h.text(strconv.Itoa(n), x, foot-z*7-up, z, 1, c)
	}
	if l := f.Lost; l.Counter > 1 && l.Age < 600*time.Millisecond {
		e := float32(l.Age) / float32(600*time.Millisecond)
		h.text(strconv.Itoa(l.Counter), x, foot-28+e*e*80, 4, 1, with(locked, 1-e))
	}
}

// beside is the middle of the name of a foe's move that would stand at x, moved to the left
// if something of the foe stands there.
func (h *hud) beside(name string, x, z float32) float32 {
	if h.named > 0 {
		x = min(x, h.named-textWidth(name, z)/2)
	}
	return x
}

// flight is the way of a big move from the shoulder of the foe to where it lands.
func flight(d dial, hero *core.Fighter) func(p float32) (x, y float32) {
	toX, toY := float32(heroX+18), float32(176)
	for i, c := range hero.Chains {
		if c.Called {
			at := hero.Place(i)
			toX, toY = skillX[at]+lotX[at], skillY-skillSize/2-30
		}
	}
	return func(p float32) (x, y float32) {
		top := d.top - 14
		return d.x + (toX-d.x)*p, top + (toY-top)*p*p*p - sin(p*math.Pi)*24
	}
}

// intent shows over the shoulder of the foe what it is loading and how far it is
// in its combo. A big move comes flying at the hero: that is the moment to
// interrupt it or to guard. An auction flies at the skill that is for sale.
func (h *hud) intent(d dial, f, hero *core.Fighter) {
	c := f.Current()
	if c == nil {
		return
	}
	if h.dark { // where its next move would be shown
		shroud(min(d.x+0.95*d.r, 546), max(d.top-16, 44), 32, 22)
		return
	}
	flight := flight(d, hero)
	m := f.Bar.Move
	switch {
	case f.LoadsBig():
		p, color := f.Bar.Progress(), lightOf(m)
		for i := 1; i < 10; i++ {
			if at := float32(i) / 9.5; at > p {
				x, y := flight(at)
				box(x-4, y-4, 8, 8, ink)
				box(x-2, y-2, 4, 4, rl.White)
			}
		}
		x, y := flight(p)
		h.shine(x, y, 170, 170, with(color, 0.6+0.3*pulse(4)))
		if pulse(4) > 0.5 {
			color = rl.White
		}
		if h.hidden {
			h.unknown(x, y, 56, color)
		} else {
			size, edge := heavy(f, color)
			h.framed(m.Skill, m.Stage, x, y, size, 4, edge, rl.White)
		}
		if f.LandsLow() { // it will hit harder
			h.mark("anchor", x+30, y+38, 2, solid, lowWater)
		}
		name := m.Name
		if m.Sells() {
			if name = core.TextOnce; p >= 0.5 {
				name = core.TextTwice
			}
		}
		if h.hidden {
			name = core.TextHidden
		}
		if h.hush >= core.NoNames {
			name = ""
		}
		h.text(name, h.beside(name, d.x, 3), max(d.top-80, 18), 3, 0.5, rl.ColorLerp(lightOf(m), rl.White, 0.4))
	case h.greeting: // its name is there
	case m != nil && m.Skill.Slot != core.Auto || c.Stage > 0:
		next, alpha := c.Next(), float32(1)
		if m == nil {
			alpha = 0.35 + 0.65*min(c.Remaining()*2, 1)
		}
		x, y := d.x+0.95*d.r, d.top-16
		if h.hidden {
			h.unknown(x, y, 32, with(ivory, alpha))
			break
		}
		h.framed(next.Skill, next.Stage, x, y, 32, 2, with(lightOf(next), alpha), with(rl.White, alpha))
		h.pips(c.Skill, c.Stage, x, y+24, alpha)
	}
	if from := f.Waiting; from != nil && !h.greeting { // its next move gets help
		h.framed(from.Skill, from.Stage, d.x+0.95*d.r+38, d.top-16, 22, 2, rl.White, rl.White)
	}

	if l := f.Lost; l.Move != nil && l.Age < 600*time.Millisecond { // it bursts
		x, y := d.x, d.top-10
		if l.Move.Big {
			x, y = flight(l.Progress)
		}
		e := float32(l.Age) / float32(600*time.Millisecond)
		for i := range 14 {
			a, r := float32(i)*2.4, 8+70*smooth(e)*(0.5+float32(i%4)/4)
			box(x+cos(a)*r-5, y+sin(a)*r-5+e*e*60, 10, 10, with(lightOf(l.Move), 1-e))
		}
	}
}

// pips count the stages of a combo: full ones are done, the large one is a big
// move. A skill with one stage has none.
func (h *hud) pips(s *core.Skill, stage int, x, y, alpha float32) {
	n := len(s.Stages)
	if n < 2 {
		return
	}
	left := x - float32(n-1)*8
	for i := range n {
		w, c := float32(8), with(locked, alpha)
		if s.Stages[i].Big {
			w = 11
		}
		switch {
		case i < stage:
			c = with(hue(s.Color), alpha)
		case i == stage:
			c = with(rl.White, alpha)
		}
		at := left + float32(i)*16
		box(at-w/2-2, y-w/2-2, w+4, w+4, with(ink, alpha))
		box(at-w/2, y-w/2, w, w, c)
		if i > stage { // hollow
			box(at-w/2+2, y-w/2+2, w-4, w-4, with(ink, alpha))
		}
	}
}

// refusal shakes something that could not be used.
func refusal(left time.Duration) float32 {
	return 6 * sin(float32(left.Seconds())*90)
}

// buttonFlash is how long a button answers after its move took effect.
const buttonFlash = 260 * time.Millisecond

// skillSize is how large the picture on a button is, skillY its center.
const (
	skillSize = 96
	skillY    = 388
)

// skill draws a button: the picture of the move that comes next. It is dim
// while it cannot be used. Its crystal is empty if the energy is missing, on
// cooldown the picture fills up from below and counts the seconds. A big move
// that is ready glows, and so does everything that helps against a big move of
// the foe.
func (h *hud) skill(f, foe *core.Fighter, i int, names bool) {
	place := f.Place(i)
	x := skillX[place]
	energy, c := f.Ahead(i)
	next, now := c.Next(), f.Chains[i]
	bar := barFor(f, i)
	charging := f.Charging(i) && !bar.InZone()
	vain := f.InVain(i, foe)
	can := f.CanPress(i) && !vain
	color := hue(c.Skill.Color)
	calls := can && !charging && foe.Alive() && (h.catches && core.Pieces[i].Hers || f.Answers(i, foe) || next.Big)
	at, y := x+refusal(now.Refused), float32(skillY)

	if calls {
		h.shine(x, 484, 180, 360, with(color, 0.6+0.3*pulse(2)))
		y -= 3 * pulse(2)
	}
	edge, line := float32(3), color
	switch {
	case now.Refused > 0:
		line = bad
	case charging:
		line = rl.White
	case calls:
		edge = 4
		if pulse(3) > 0.5 {
			line = rl.White
		}
	case !can:
		line = veiled
	}
	dim := rl.Color{R: 104, G: 98, B: 118, A: 255}
	tint := rl.White
	if !can && !charging {
		tint = dim
	}
	h.framed(c.Skill, c.Stage, at, y, skillSize, edge, line, tint)
	left, top := at-skillSize/2, y-skillSize/2

	cools := now.Sold == 0 && c.Cooldown > 0
	if cools {
		share := 1 - float32(c.Cooldown)/float32(c.Rest())
		h.pictureShare(c.Skill, c.Stage, at, y, skillSize, share, rl.Color{R: 190, G: 184, B: 200, A: 255})
	}
	if now.Rests {
		h.mark("lock", at, y+20, 2, solid, ivory)
	} else if now.Sold > 0 {
		h.lot(strconv.Itoa(int((now.Sold+time.Second-1)/time.Second)), at, y-18, 0, 1)
	} else if cools {
		h.text(strconv.Itoa(int((c.Cooldown+time.Second-1)/time.Second)), at, y-24, 7, 0.5, rl.White)
	} else if cost := -f.Price(next); cost > 0 {
		cx, cy := left+13, top+13
		diamond(cx, cy, 21, ink)
		if energy >= cost {
			diamond(cx, cy, 18, force)
			h.text(strconv.Itoa(cost), cx, cy-10, 3, 0.5, rl.White)
		} else {
			diamond(cx, cy, 18, locked)
			diamond(cx, cy, 14, ink)
			h.text(strconv.Itoa(cost), cx, cy-7, 2, 0.5, locked)
		}
	}

	if h.keys {
		h.key(keyNames[place+1], left+86, top+8)
	}

	for n, rule := range f.Rules(i) {
		h.seal(rule, at+float32(n)*30, top+4, 13, 1)
	}
	if from := f.Follows(i, foe); from != nil && can { // the move before waits for this one
		size := 30 + 4*pulse(2)
		h.shine(left+14, top+82, 90, 90, with(lightOf(from), 0.7))
		h.framed(from.Skill, from.Stage, left+14, top+82, size, 2, rl.White, rl.White)
	} else {
		h.pouredSign(f, next, left+14, top+82)
	}
	if s := f.Linked(i, foe); s != 0 && can { // an effect of another skill makes it stronger
		h.shine(left+14, top+48, 80, 80, with(colorOf(s), 0.5+0.2*pulse(2)))
		h.status(s, left+14, top+48, 28, rl.White)
	}
	if now.On() { // its power works
		h.shine(at, top+94, 130, 60, with(color, 0.6+0.2*pulse(1)))
		h.mark("star", at, top+102, 2, solid, rl.White)
	}
	h.nodded(f, foe, i, at, top)
	if gem := now.Gem; gem != nil {
		q := float32(now.Sparkled) / float32(400*time.Millisecond)
		low := top + 84
		if f.Duo { // above the head
			low = top + 62
		}
		if q > 0 {
			h.shine(left+84, low, 120, 120, with(hue(gem.Color), q))
		}
		h.stone(gem, left+84, low, 1+0.6*q, tint)
	}
	if f.Duo { // who does it sits on the corner of the frame
		h.head(core.Pieces[i].Hers, left+98, top+96, tint)
	}
	if now.Fired > 0 { // its passive worked
		q := float32(now.Fired) / float32(400*time.Millisecond)
		h.shine(at, y, 190, 190, with(hue(c.Skill.Spark), q))
		for _, edge := range [...]core.Rect{{X: 0, Y: 0, W: 96, H: 6}, {X: 0, Y: 90, W: 96, H: 6}, {X: 0, Y: 0, W: 6, H: 96}, {X: 90, Y: 0, W: 6, H: 96}} {
			box(left+float32(edge.X), top+float32(edge.Y), float32(edge.W), float32(edge.H), with(hue(c.Skill.Spark), q))
		}
	}
	if l := f.Last; l.Move != nil && l.Move.Skill == c.Skill && l.Age < buttonFlash {
		q := 1 - float32(l.Age)/float32(buttonFlash)
		box(left, top, skillSize, skillSize, with(rl.White, 0.55*q*q))
		h.shine(x, y, 260, 260, with(rl.ColorLerp(color, rl.White, 0.4), 0.6*q))
	}

	h.taped(&now, at, y)
	h.pips(c.Skill, c.Stage, x, 448, 1)
	h.charges(&now, x, 449)
	if c.Stage > 0 && !charging { // the time left to go on
		w := 104 * min(max(c.Remaining(), 0), 1)
		box(x-54, 472, 108, 8, ink)
		box(x-w/2, 474, w, 4, rl.White)
	}
	if now.Called { // it hangs over the edge and gets nervous
		p := foe.Bar.Progress()
		h.lot("", at+lotX[place], top-22, sin(float32(foe.Bar.Time.Seconds())*(7+4*float32(int(p*2))))*(5+5*p), 1)
	}
	if f.Strange && core.Pieces[i].Hers { // nobody knows yet whose move it is
		who := core.TextSomeoneHand
		if core.Pieces[i].Kind == core.Support {
			who = core.TextSomeoneArm
		}
		h.text(who, min(x, 636-textWidth(who, 2)/2), 456, 2, 0.5, chainRim)
	} else if vain {
		h.text(core.TextFoeSteady, min(max(x, 8+textWidth(core.TextFoeSteady, 2)/2), 632-textWidth(core.TextFoeSteady, 2)/2), 460, 2, 0.5, chainRim)
	} else if names {
		h.text(next.Name, x, 456, 2, 0.5, ivory)
	}
}

// result is what remains of a run.
func (h *hud) result(g *core.Game, r *core.Run) {
	in := smooth(float32(r.Ended) / float32(500*time.Millisecond))
	if r.Outcome == core.Won {
		if r.Area.Won != "" {
			h.text(r.Area.Won, 320, 52, 5, 0.5, with(rl.White, in))
		} else if r.Area.Hall {
			h.text(core.TextGoodNight, 320, 48, 7, 0.5, with(rl.White, in))
		} else if r.Area.Duel { // nobody has won
			h.text(fmt.Sprintf(core.TextGotAway, r.Area.Boss.Name), 320, 52, 5, 0.5, with(rl.White, in))
		} else {
			h.text(core.TextVictory, 320, 40, 9, 0.5, with(rl.White, in))
		}
		h.text(core.Clock(r.Time), 320, 118, 3, 0.5, with(ivory, in))
		for i, won := range [...]struct {
			mark  string
			n     int
			color rl.Color
		}{{"coin", r.Gold, gold}, {"badge", r.XP, amber}} {
			y := 196 + float32(i)*52
			h.mark(won.mark, 399, y, 3, solid, with(won.color, in))
			h.text(fmt.Sprintf("+%d", won.n), 427, y-31, 4, 0, with(ivory, in))
		}
		c := ivory
		if r.RankUp != "" {
			c = gold
		}
		h.rank(&g.Profile, 572, 205, 2, in, c)
		if r.Scouted > 0 {
			h.mark("scout", 399, 294, 2, solid, with(amber, in))
			h.steps(r.Scouted, 472, 272, 18, in, true)
		}
	} else {
		box(0, 0, screenWidth, screenHeight, with(rl.Color{R: 12, G: 8, B: 18, A: 170}, in))
		h.text(core.TextDefeated, 320, 40, 7, 0.5, with(rl.Color{R: 207, G: 198, B: 214, A: 255}, in))
		if r.Area.Stages > 1 {
			h.trail(r.Area.Stages, r.Stage, 320, 116, 22, in)
		}
		if r.Scouted > 0 {
			h.mark("scout", 266, 306, 2, solid, with(amber, in))
			h.steps(r.Scouted, 340, 284, 18, in, true)
		}
		last, z := core.TextRunLost, float32(3)
		if r.Area.Duel && !r.Area.Hall { // the one who won has the last word
			last, z = r.Area.Boss.Name+": "+core.TextMoreLots, 2
		}
		if r.Area.Lost != "" {
			last, z = r.Area.Lost, 2
		}
		y := float32(346)
		if r.Tip.On() { // that says more
			y = 258
			h.tip(r.Tip, 346, in)
		}
		if !r.Tip.On() || last != core.TextRunLost {
			h.text(last, 320, y, z, 0.5, with(rl.Color{R: 207, G: 198, B: 214, A: 255}, in))
		}
	}
	// Goals reached on the way, also in a run that was lost.
	first := float32(308)
	if r.Outcome != core.Won {
		first = 156
	}
	h.reached(r, first, in)
	if b := r.Buttons[0]; !b.Disabled {
		h.text(b.Label, 320, 416, 4, 0.5, rl.White)
		box(268, 474, 104, 4, ivory)
		h.selection(r.ButtonList)
	}
}
