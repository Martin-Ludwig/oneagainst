package core

import (
	"fmt"
	"slices"
	"strings"
	"time"
)

// Village is a town with people to go to. Nobody fights here: one trades, one
// knows what others ask for, one works on the equipment.
type Village struct {
	ButtonList
	Spot *Spot
	Line string // what one hears on the way in, or how it began
	Talk Talk
	back func()
	game *Game
}

// The people of a village, in the order of its first buttons.
const (
	theTrader = iota
	theBoard
	theSmith
)

// village is the first spot of any world with a market. There is only one so far.
func village() *Spot {
	for i := range Worlds {
		if k := slices.IndexFunc(Worlds[i].Spots, func(s Spot) bool { return s.Market }); k >= 0 {
			return &Worlds[i].Spots[k]
		}
	}
	return nil
}

// InVillage reports whether the player can go to the village.
func (p *Profile) InVillage() bool { return p.Spot(village()) != SpotShut }

// villageKey is how it is saved that the player was in the village.
const villageKey = "village"

// NewVillage reports whether the village has opened and nobody was there yet.
func (p *Profile) NewVillage() bool {
	return p.Paced && p.InVillage() && !slices.Contains(p.Heard, villageKey)
}

// allParts is what happened once every part of the ship in a world is found.
func allParts(world string) string { return world + "/parts" }

// happened lists what the people have heard of, the latest first.
func (p *Profile) happened() []string {
	var all []string
	for _, key := range slices.Backward(p.Challenges) { // they stand in the order they were reached
		area, boss := strings.CutSuffix(key, "/"+bossKey)
		if !boss {
			continue
		}
		if part := PartOf(area); part != nil {
			w := WorldOf(part.Place())
			whole := !slices.ContainsFunc(p.parts(w), func(part *Part) bool { return !p.Has(part) })
			if what := allParts(w.ID); whole && !slices.Contains(all, what) { // this one was the last
				all = append(all, what)
			}
		}
		all = append(all, area)
	}
	return all
}

// saying is what one hears in a town: about the latest that anybody there has
// something to say about. If it is more than one thing, it changes with every foe. The key
// tells the conversations apart.
func (g *Game) saying(s *Spot) (key string, lines []string) {
	if g.Profile.Locked() && s.Market {
		return s.Key + "/locked", inTheBox
	}
	if p := &g.Profile; p.Gone() && !p.beaten(depotAreas[0].ID) && s != depotDoor() {
		return s.Key + "/gone", []string{textGone}
	}
	for _, what := range g.Profile.happened() {
		var talks [][]string
		for _, n := range s.News {
			if n.After == what {
				talks = append(talks, n.Lines)
			}
		}
		if len(talks) > 0 {
			foes := 0
			for _, t := range g.Profile.Tallies {
				foes += t.Foes
			}
			i := foes % len(talks)
			return fmt.Sprintf("%s/%s/%d", s.Key, what, i), talks[i]
		}
	}
	return s.Key + "/first", s.Lines
}

// showVillage opens a village with one of its people selected and goes on with
// back.
func (g *Game) showVillage(s *Spot, who int, back func()) {
	if g.Profile.NewVillage() {
		g.Profile.Heard = append(g.Profile.Heard, villageKey)
		g.save()
	}
	v := &Village{Spot: s, back: back, game: g}
	said := g.hears(s)
	if v.Line = said[0]; len(said) > 1 {
		v.Talk.say(said, func() {})
	}
	if g.Profile.ForSale() != nil {
		v.Line = textStoneForSale
	}
	again := func(who int) func() { return func() { g.showVillage(s, who, back) } }
	for i, b := range [...]Button{
		theTrader: {Label: TextTrader, Do: func() { g.showShop(again(theTrader)) }},
		theBoard:  {Label: TextQuests, Do: func() { g.showQuests(again(theBoard)) }},
		theSmith:  {Label: TextSmith, Do: func() { g.showSmith(max(g.Profile.RoomForGem(), 0), again(theSmith)) }},
	} {
		b.Area = Rect{4 + 212*int32(i), 84, 208, 392}
		v.Buttons = append(v.Buttons, b)
	}
	v.Buttons = append(v.Buttons, Button{Label: textBack, Area: Corner, Do: back}, g.purseButton())
	v.Selected = who
	g.Screen = v
}

// Update handles one frame of input.
func (v *Village) Update(in Input, dt time.Duration) {
	if v.Talk.Speaking() {
		v.Talk.listen(in, dt)
		return
	}
	if in.Back {
		v.back()
		return
	}
	v.press(in)
}

// Good is something the trader sells.
type Good struct {
	Name  string
	Gem   *Gem // it is a shard of this one, nil for everything else
	Cut   bool // not a shard but the stone itself, for favours
	Scrap bool
	Price int // in gold, or in favours for a stone
	Text  string
}

// goods are what the trader has: supplies, scrap and the shards of the gems that the
// player can make. All other shards come only out of lunch tins and quests.
func (p *Profile) goods() []Good {
	scrap := textScrapOnly
	if p.HasGems() {
		scrap = textScrapFor
	}
	all := []Good{
		{Name: TextSupply, Price: SupplyPrice, Text: textSupplyFor},
		{Name: TextScrap, Scrap: true, Price: ScrapPrice, Text: scrap},
	}
	if gem := p.ForSale(); gem != nil {
		all = append(all, Good{Name: gem.Stone, Gem: gem, Cut: true, Price: gem.Price, Text: textFirstGem})
	}
	for i := range Areas {
		a := &Areas[i]
		if gem := GemOf(a.ID); gem != nil && p.Unlocked(gem) {
			all = append(all, Good{Name: gem.Stone, Gem: gem, Price: a.Gold * shardPriceFactor, Text: fmt.Sprintf(textShardFor, CutPrice)})
		}
	}
	return all
}

// Shop is the screen of the trader. Choosing something only describes it, a
// button of its own buys it.
type Shop struct {
	ButtonList
	Goods []Good // on this page, their buttons come first
	Focus int
	all   []Good
	page  int
	back  func()
	game  *Game
}

func (g *Game) showShop(back func()) {
	s := &Shop{all: g.Profile.goods(), back: back, game: g}
	s.turn(0)
	g.Screen = s
}

// turn leafs through the goods.
func (s *Shop) turn(by int) {
	pages := (len(s.all) + goodsPerPage - 1) / goodsPerPage
	s.page = (s.page + by + pages) % pages
	from := s.page * goodsPerPage
	s.Goods = s.all[from:min(from+goodsPerPage, len(s.all))]
	s.Focus, s.Selected = 0, 0
	s.layout()
}

// Have is how much of a good the player has.
func (s *Shop) Have(good *Good) int {
	p := &s.game.Profile
	switch {
	case good.Cut:
		return p.Gems[good.Gem.ID]
	case good.Gem != nil:
		return p.Raw[good.Gem.ID]
	case good.Scrap:
		return p.Scrap
	}
	return p.Supplies
}

// goodsPerPage is what fits next to each other so that a finger hits it.
const goodsPerPage = 14

// goodArea is the card of good i out of n: one row of high ones, or several of low
// ones if there are too many.
func goodArea(i, n int) Rect {
	inRow, h := min(n, 4), int32(204)
	if n > inRow {
		inRow, h = max(4, (n+1)/2), 100
	}
	w := 636 / int32(inRow)
	return Rect{4 + w*int32(i%inRow), 80 + (h+4)*int32(i/inRow), w - 4, h}
}

func (s *Shop) layout() {
	p := &s.game.Profile
	s.Buttons = s.Buttons[:0]
	for i := range s.Goods {
		s.Buttons = append(s.Buttons, Button{Label: s.Goods[i].Name, Area: goodArea(i, len(s.Goods)), Do: func() {
			s.Focus = i
			s.layout()
			s.next(s.game.Keys)
		}})
	}
	good := &s.Goods[s.Focus]
	buy := Button{
		Label: textBuyThis, Area: actionArea, Disabled: p.Gold < good.Price, Why: fmt.Sprintf(textNeedGold, good.Price), Do: func() { s.buy(good) },
	}
	if good.Cut {
		buy.Disabled, buy.Why = p.Favours < good.Price, fmt.Sprintf(textNeedFavours, good.Price)
		buy.Do = func() { s.trade(good.Gem) }
	}
	s.Buttons = append(s.Buttons, buy)
	if good.Scrap {
		s.Buttons = append(s.Buttons, Button{
			Label: TextSell, Area: Rect{454, 292, 180, 92}, Key: KeyX, Disabled: p.Scrap == 0, Why: textNoneLeft, Do: s.sell,
		})
	}
	if len(s.all) > goodsPerPage {
		s.Buttons = append(s.Buttons,
			Button{Label: textPrevious, Area: Rect{250, 0, 76, 76}, Key: KeyL, Do: func() { s.turn(-1) }},
			Button{Label: textNext, Area: Rect{330, 0, 76, 76}, Key: KeyR, Do: func() { s.turn(1) }})
	}
	s.Buttons = append(s.Buttons, Button{Label: textBack, Area: Corner, Do: s.back})
}

// sell gives one scrap away.
func (s *Shop) sell() {
	p := &s.game.Profile
	p.Scrap--
	p.Gold += ScrapSale
	s.game.save()
	s.game.tell(fmt.Sprintf(textSoldOne, TextScrap))
	s.layout()
}

// trade gives favours for the first stone of a kind and explains it.
func (s *Shop) trade(gem *Gem) {
	p := &s.game.Profile
	p.Favours -= gem.Price
	p.Bought = append(p.Bought, gem.ID)
	p.Gems[gem.ID]++
	s.game.save()
	s.game.tell(textStoneSold)
	s.game.showLesson(&Lesson{Gem: gem, Name: gem.Stone, Text: textFirstGem, Hint: textStoneHint}, func() { s.game.showShop(s.back) })
}

func (s *Shop) buy(good *Good) {
	p := &s.game.Profile
	p.Gold -= good.Price
	switch {
	case good.Gem != nil:
		p.Raw[good.Gem.ID]++
	case good.Scrap:
		p.Scrap++
	default:
		p.Supplies++
	}
	s.game.save()
	s.game.tell(fmt.Sprintf(textBoughtOne, good.Name))
	s.layout()
}

// Update handles one frame of input.
func (s *Shop) Update(in Input, _ time.Duration) {
	if in.Back {
		s.back()
		return
	}
	s.press(in)
	if in.moved() && s.Selected < len(s.Goods) && s.Focus != s.Selected {
		s.Focus = s.Selected
		s.layout()
	}
}

// Aboard reports whether the village is locked and its people live in the galley. Everything
// that one can do there goes on as ever.
func (p *Profile) Aboard() bool { return p.has(insideArrival.Key) && !p.has(openAgain) }

// Where puts the right place into a text that sends the player to the people of the village.
func (p *Profile) Where(text string) string {
	switch {
	case p.Aboard():
		return strings.ReplaceAll(text, "in Highbough", "on board")
	case p.Locked():
		return strings.ReplaceAll(text, "in Highbough", "in the fallen box")
	}
	return text
}

// openAgain is the scene after which they can go home.
const openAgain = "the_other_half"

// Village is the one whose people the player talks to.
func (g *Game) Village() *Spot { return village() }
