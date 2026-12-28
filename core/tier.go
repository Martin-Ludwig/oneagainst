package core

import (
	"fmt"
	"slices"
	"time"
)

// Tiers make a piece of the equipment stronger once the smith cannot improve it any more.
// They cost a lot of gold and Star Crumbs, and no gold can hurry those: the first ones are
// a gift, every boss finds a new one while others are fought, and the ants sell one every
// night. A tier belongs to the piece. What is in it stays.

// Tier is a step of a piece. The first one costs nothing, because every piece has it.
type Tier struct {
	Name  string
	Price Improvement
	Talks [len(Pieces)]string // what the smith says, by piece
}

// Rarity reports whether the player knows tiers.
func (p *Profile) Rarity() bool { return p.beaten(picnicAreas[0].ID) }

// Tier is how often the piece in a slot was raised.
func (p *Profile) Tier(slot int) int { return p.Tiers[Pieces[slot].ID] }

// TierName is what the tier of the piece in a slot is called.
func (p *Profile) TierName(slot int) string { return tiers[p.Tier(slot)].Name }

// Raises reports whether the next thing the smith can do for a piece is to raise it.
func (p *Profile) Raises(slot int) bool {
	return p.Rarity() && p.Level(slot) == len(Improvements) && p.Tier(slot) < len(tiers)-1
}

// Raising is the moment in which a piece gets its new frame.
type Raising struct {
	Slot     int
	From, To int // what its trait did before and does now, without a sign
	Age      time.Duration
}

// RaiseShown is how long that takes, and the hammer comes down at RaiseHits.
const (
	RaiseShown = 1700 * time.Millisecond
	RaiseHits  = 350 * time.Millisecond
	raiseGrows = 900 * time.Millisecond
)

// Share is how much of the frame there is.
func (r *Raising) Share() float32 {
	return min(max(float32(r.Age-RaiseHits)/float32(raiseGrows), 0), 1)
}

// Value is the number that counts up meanwhile.
func (r *Raising) Value() int { return r.From + int(float32(r.To-r.From)*r.Share()+0.5) }

// raise begins that moment. Everything is paid and saved already.
func (e *Equipment) raise() {
	p, piece := &e.game.Profile, &Pieces[e.Slot]
	from := piece.amount(p.Level(e.Slot), p.Tier(e.Slot))
	p.Tiers[piece.ID]++
	e.Raise = &Raising{Slot: e.Slot, From: from, To: piece.amount(p.Level(e.Slot), p.Tier(e.Slot))}
	e.game.noted = 0 // an old note would hang in front of the hammer
	e.game.save()
}

// raised says what the smith thinks of the work.
func (e *Equipment) raised() {
	slot := e.Raise.Slot
	e.Raise = nil
	e.game.tell(TextSmith + ": " + tiers[e.game.Profile.Tier(slot)].Talks[slot])
	e.layout()
}

// CrumbWaits reports whether the boss of an area has a Star Crumb for the player.
func (p *Profile) CrumbWaits(a *Area) bool {
	_, waits := p.Since[a.ID]
	return p.Rarity() && p.beaten(a.ID) && a.Stages > 1 && !waits
}

// boast counts a victory over the boss of an area and takes the Star Crumb that the boss
// has, if any. Somebody who is met without a way there has none, but counts for the others.
func (p *Profile) boast(a *Area) int {
	if a.ID == picnicAreas[0].ID && !slices.Contains(p.Heard, giftKey) { // from now on there are some
		p.Heard = append(p.Heard, giftKey)
		p.Crumbs += starCrumbsGift
		p.Since[a.ID] = 0
		return 0 // a scene tells of the pile that he gives away
	}
	if !p.Rarity() {
		return 0
	}
	found := one(a.Stages > 1 && !p.waitsFor(a.ID))
	for id := range p.Since {
		if id == a.ID {
			continue
		}
		if p.Since[id]++; p.Since[id] >= bossesBetween {
			delete(p.Since, id)
		}
	}
	if found > 0 {
		p.Crumbs += found
		p.Since[a.ID] = 0
	}
	return found
}

func (p *Profile) waitsFor(area string) bool {
	_, waits := p.Since[area]
	return waits
}

// Called reports whether the smith wants to see the first Star Crumbs.
func (p *Profile) Called() bool { return p.Rarity() && !slices.Contains(p.Heard, crumbsKey) }

// Keys in Profile.Heard: the smith spoke of them, and the pile was given away.
const (
	crumbsKey = "starcrumbs"
	giftKey   = "stargift"
)

// neighbors are those who live in the area of a sequel and have something for the player.
var neighbors = map[string]string{"picnic": TextAnts, "house": TextLodger, "shelf": TextOldCobalt, "bakery": "Bitter Almond"}

// opens reports whether somebody there wants to see the player. The ants always do.
func (p *Profile) opens(area string) bool {
	return neighbors[area] != "" && (p.wishIn(area) != nil || area == picnicAreas[0].ID && p.beaten(area))
}

// Neighbors is the screen of those who live in such an area. They ask for something as long
// as nobody has done it, and the ants sell a few Star Crumbs every night.
type Neighbors struct {
	ButtonList
	Area   string
	Errand *Errand // nil if there is none any more
	Talk   Talk    // with whoever asks
	back   func()
	game   *Game
}

func (g *Game) showNeighbors(area string, back func()) {
	a := &Neighbors{Area: area, back: back, game: g}
	a.layout()
	if a.Errand != nil && !a.Errand.Done() {
		a.Selected = 1
	}
	g.Screen = a
}

func (a *Neighbors) layout() {
	p := &a.game.Profile
	sale := Button{Label: TextForSale, Area: Rect{8, 300, 624, 172}, Do: a.buy}
	a.Buttons, a.Errand = a.Buttons[:0], p.wishIn(a.Area)
	if a.Errand != nil {
		a.Buttons = append(a.Buttons, Button{Label: a.Errand.Quest().Text, Area: Rect{8, 122, 624, 170}, Do: a.answer})
	}
	if !a.Sells() {
		a.Buttons = append(a.Buttons, Button{Label: textBack, Area: Corner, Do: a.back})
		return
	}
	switch {
	case p.Day.Sold >= crumbsANight:
		sale.Disabled, sale.Why = true, textThreeANight
	case p.Gold < CrumbPrice:
		sale.Disabled, sale.Why = true, fmt.Sprintf(textNeedGold, CrumbPrice)
	}
	a.Buttons = append(a.Buttons, sale, Button{Label: textBack, Area: Corner, Do: a.back})
	a.Selected = min(a.Selected, len(a.Buttons)-1)
}

// Name is who lives there.
func (a *Neighbors) Name() string { return neighbors[a.Area] }

// Sells reports whether there are Star Crumbs for sale.
func (a *Neighbors) Sells() bool { return a.Area == picnicAreas[0].ID }

func (a *Neighbors) buy() {
	p := &a.game.Profile
	p.Gold -= CrumbPrice
	p.Crumbs++
	p.Day.Sold++
	a.game.save()
	a.game.tell(fmt.Sprintf(textBoughtOne, TextStarCrumb))
	a.layout()
}

// answer takes the reward for the wish, or lets whoever asks tell more about it. The story
// may go on after the thanks.
func (a *Neighbors) answer() {
	g, q := a.game, a.Errand.Quest()
	if !a.Errand.Done() {
		if len(q.Asks) > 0 {
			a.Talk.say(q.Asks, func() {})
			return
		}
		g.tell(fmt.Sprintf(textNotDone, a.Errand.Have, q.Need))
		return
	}
	rank := g.Profile.Rank
	g.Profile.pay(q)
	delete(g.Profile.Host, q.Key)
	g.save()
	g.tell(fmt.Sprintf(textThanks, q.Who, q.rewardText()))
	if up := g.Profile.risen(rank); up != "" {
		g.tell(up)
	}
	a.Talk.say(q.Thanks, func() {
		if a.Sells() {
			a.layout()
			return
		}
		g.tellOnce(g.Profile.visits(), a.back)
	})
}

// Update handles one frame of input.
func (a *Neighbors) Update(in Input, dt time.Duration) {
	if a.Talk.Speaking() {
		a.Talk.listen(in, dt)
		return
	}
	if in.Back {
		a.back()
		return
	}
	a.press(in)
}
