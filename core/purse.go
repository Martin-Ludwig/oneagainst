package core

import (
	"fmt"
	"strconv"
	"time"
)

// Purse is the screen that says what everything is for that the player collects.
type Purse struct {
	ButtonList
	Holdings []Holding
	back     func()
}

// Holding is one kind of what the player collects, with how much of it there is now. The
// Key is that of its entry in the guide.
type Holding struct{ Key, Name, Text, Amount string }

// Keys of the holdings.
const (
	HoldsGold     = "gold"
	HoldsSupplies = "supplies"
	HoldsRank     = "rank"
	HoldsFavours  = "favours"
	HoldsScrap    = "scrap"
	HoldsShards   = "shards"
	HoldsCrumbs   = "rarity"
)

// purseArea is where the button lies that opens it, opposite the way back.
var purseArea = Rect{568, 0, 72, 72}

// purseButton explains what the player has and comes back to the screen it is on.
func (g *Game) purseButton() Button {
	return Button{Label: textInfo, Area: purseArea, Key: KeyY, Do: func() {
		from := g.Screen
		back := func() { g.Screen = from }
		m := &Purse{Holdings: g.Profile.holdings(), back: back}
		m.Buttons = []Button{{Label: textBack, Area: Corner, Do: back}}
		g.Screen = m
	}}
}

// holdings is everything that the player knows so far.
func (p *Profile) holdings() []Holding {
	shards := 0
	for _, n := range p.Raw {
		shards += n
	}
	all := []Holding{
		{HoldsGold, "Gold", textGoldFor, strconv.Itoa(p.Gold)},
		{HoldsSupplies, "Supplies", textSuppliesFor, strconv.Itoa(p.Supplies)},
		{HoldsRank, "Experience", textRankFor, fmt.Sprintf("%d/%d", p.XP, p.NextRankXP())},
	}
	if p.Favoured() {
		all = append(all, Holding{HoldsFavours, "Favours", textFavoursFor, strconv.Itoa(p.Favours)})
	}
	shardsFor := textShardsFor
	if p.HasGems() {
		shardsFor = textShardsForGems
	}
	all = append(all,
		Holding{HoldsScrap, "Scrap", textScrapUse, strconv.Itoa(p.Scrap)},
		Holding{HoldsShards, "Shards", shardsFor, strconv.Itoa(shards)})
	if p.Rarity() {
		all = append(all, Holding{HoldsCrumbs, "Star Crumbs", textCrumbsFor, strconv.Itoa(p.Crumbs)})
	}
	return all
}

// textShardsForGems is for a player who knows gems.
var textShardsForGems = fmt.Sprintf("Every area has its own kind. %d of a kind make a gem, and the strongest skills take one.", CutPrice)

// Update handles one frame of input.
func (m *Purse) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
}

// HoldingTexts are all explanations, for the test that they fit.
func HoldingTexts() []string {
	return []string{textGoldFor, textSuppliesFor, textRankFor, textFavoursFor, textScrapUse, textShardsFor, textShardsForGems, textCrumbsFor}
}
