package core

import (
	"cmp"
	"fmt"
	"slices"
)

// After a defeat the player reads what would make the heroes stronger: only what is still
// missing, can be done right now, and is unlocked, and always where.

// Advice is one such piece of advice.
type Advice struct {
	Sign string // the mark in front of it
	Text string
}

// On reports whether there is a tip at all.
func (t Advice) On() bool { return t.Text != "" }

// tips are all that fit at the moment, one of a kind. What takes no gold comes first. If
// nothing can be done yet, the only tip is what to save for.
func (p *Profile) tips() []Advice {
	var all []Advice
	for _, tip := range []func() Advice{p.skillTip, p.gemTip, p.smithTip, p.stoneTip, p.mouldTip} {
		if t := tip(); t.On() {
			all = append(all, t)
		}
	}
	if len(all) == 0 {
		if t := p.savingTip(); t.On() {
			all = append(all, t)
		}
	}
	for i := range all {
		all[i].Text = p.Where(all[i].Text)
	}
	return all
}

// skillTip is about a found skill that the player has not looked at.
func (p *Profile) skillTip() Advice {
	for _, i := range tipOrder {
		if p.NewSkill(i) {
			return Advice{"tunic", fmt.Sprintf(textTipSkill, Pieces[i].Name)}
		}
	}
	return Advice{}
}

// gemTip is about a piece without a gem, if the player has one for it or can buy what it takes.
func (p *Profile) gemTip() Advice {
	if !p.InVillage() {
		return Advice{}
	}
	shop := Advice{}
	for _, i := range tipOrder {
		if p.GemIn(i) != nil {
			continue
		}
		for _, gem := range p.gems() {
			scrap, raw := p.GemPrice(gem, i)
			if p.Scrap >= scrap && p.Raw[gem.ID] >= raw {
				return Advice{"star", fmt.Sprintf(textTipGem, Pieces[i].Name)}
			}
			if !shop.On() && p.Gold >= p.shopPrice(gem, scrap, raw) {
				shop = Advice{"star", fmt.Sprintf(textTipShards, Pieces[i].Name)}
			}
		}
	}
	return shop
}

// shopPrice is the gold that the trader takes for the scrap and the shards still missing.
func (p *Profile) shopPrice(gem *Gem, scrap, raw int) int {
	gold := max(scrap-p.Scrap, 0) * ScrapPrice
	if short := raw - p.Raw[gem.ID]; short > 0 {
		for _, good := range p.goods() {
			if good.Gem == gem && !good.Cut {
				return gold + short*good.Price
			}
		}
	}
	return gold
}

// smiths are the pieces that the smith can still work on, the one with the least work first.
func (p *Profile) smiths() []int {
	if !p.InVillage() {
		return nil
	}
	open := slices.DeleteFunc(slices.Clone(tipOrder[:]), func(i int) bool {
		_, ok := p.ImprovePrice(i)
		return !ok
	})
	slices.SortStableFunc(open, func(a, b int) int {
		return cmp.Or(cmp.Compare(p.Tier(a), p.Tier(b)), cmp.Compare(p.Level(a), p.Level(b)))
	})
	return open
}

// smithTip is about a piece that the player can pay for.
func (p *Profile) smithTip() Advice {
	for _, i := range p.smiths() {
		price, _ := p.ImprovePrice(i)
		switch {
		case p.Gold < price.Gold || p.Scrap < price.Scrap || p.Crumbs < price.Crumbs:
		case p.Raises(i):
			return Advice{"anvil", fmt.Sprintf(textTipRaise, Pieces[i].Name, tiers[p.Tier(i)+1].Name)}
		default:
			return Advice{"anvil", fmt.Sprintf(textTipSmith, Pieces[i].Name, price.Gold, price.Scrap)}
		}
	}
	return Advice{}
}

// stoneTip is about the cut gem of the trader.
func (p *Profile) stoneTip() Advice {
	if gem := p.ForSale(); gem != nil && p.InVillage() && p.Favours >= gem.Price {
		return Advice{"star", fmt.Sprintf(textTipStone, gem.Price)}
	}
	return Advice{}
}

func (p *Profile) mouldTip() Advice {
	if p.Pours() && p.Mould.From == "" {
		return Advice{"onward", textTipMould}
	}
	return Advice{}
}

// savingTip is what the smith could do soon. A tier costs far too much for that.
func (p *Profile) savingTip() Advice {
	for _, i := range p.smiths() {
		if price, _ := p.ImprovePrice(i); !p.Raises(i) && p.Gold < price.Gold {
			return Advice{"coin", fmt.Sprintf(textTipSave, price.Gold-p.Gold, Pieces[i].Name)}
		}
	}
	return Advice{}
}

// advise is the tip after a defeat. Every defeat brings another one, as long as there are any.
func (g *Game) advise() Advice {
	all := g.Profile.tips()
	if len(all) == 0 {
		return Advice{}
	}
	g.advised++
	return all[(g.advised-1)%len(all)]
}

// still is t as long as nobody has followed it, and else the next one.
func (g *Game) still(t Advice) Advice {
	all := g.Profile.tips()
	switch {
	case !t.On() || slices.Contains(all, t):
		return t
	case len(all) == 0:
		return Advice{}
	}
	return all[0]
}
