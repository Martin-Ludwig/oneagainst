package core

import "time"

// PriceTags let the foe hang "+1" on a skill that costs energy, in every fight of the place
// anew. The skill costs more until the tag is gone, and gives energy back if it lands. A boss
// may switch them off. Their numbers are in content_bill.go.
type PriceTags struct {
	noTrick
	Tag   int           // the button that wears it, 0 if none does
	Left  time.Duration // until it falls off, at 0 it waits for the skill that is loading
	Off   bool          // no new ones are hung
	Every time.Duration // between two of them if a boss hurries, else 0

	wait time.Duration // until the next one
}

func newPriceTags() Trick { return &PriceTags{wait: tagFirst} }

// tagger is a rule of a boss that stops the tags of the place.
type tagger interface{ stopTags() }

func (p *PriceTags) stopTags() { p.Off = true }

// hurrier is a rule of the place whose tags a boss may hang faster.
type hurrier interface{ hurry(every time.Duration) }

// hurry is asked in every frame, the first tag comes after one whole period.
func (p *PriceTags) hurry(every time.Duration) {
	if p.Every != every {
		p.Every, p.wait = every, every
	}
}

// redeemer is a boss that looks at the tags that the heroes have used.
type redeemer interface{ redeemed() }

func (p *PriceTags) Begin(b *Bout) {
	p.drop(b)
	p.Off, p.Every, p.wait = false, 0, tagFirst
}

func (p *PriceTags) Pass(b *Bout) bool {
	if p.Tag > 0 {
		if p.Left = max(p.Left-b.Dt, 0); p.Left == 0 && !inBar(b, p.Tag) {
			p.drop(b)
		}
	}
	if p.wait -= b.Dt; p.wait <= 0 {
		if p.Every > 0 {
			p.wait += p.Every
		} else {
			p.wait += tagEvery
		}
		p.hang(b)
	}
	return false
}

// inBar reports whether the skill of a button is in the bar of the heroes.
func inBar(b *Bout, i int) bool {
	m := b.Heroes.Bar.Move
	return m != nil && m.Skill == b.Skill(i).Skill
}

func (p *PriceTags) hang(b *Bout) {
	if p.Off || p.Tag > 0 {
		return
	}
	var free []int
	for i := 1; i < len(b.Heroes.Chains) && i <= 4; i++ {
		if c := b.Skill(i); c.Next().Energy < 0 && !inBar(b, i) {
			free = append(free, i)
		}
	}
	if len(free) == 0 {
		return
	}
	p.Tag, p.Left = free[b.Rng.IntN(len(free))], TagStays
	b.Skill(p.Tag).Extra = TagCosts
	b.Once(tagSeen, textPriceOnIt)
}

func (p *PriceTags) drop(b *Bout) {
	if p.Tag > 0 && p.Tag < len(b.Heroes.Chains) {
		b.Skill(p.Tag).Extra = 0
	}
	p.Tag, p.Left = 0, 0
}

func (p *PriceTags) Feel(b *Bout, m Blow) {
	if p.Tag == 0 || m.Index != p.Tag || !m.Pressed {
		return
	}
	b.Heroes.Energy = min(b.Heroes.Energy+tagGives, MaxEnergy)
	b.Count(taggedKey)
	p.drop(b)
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(redeemer); ok {
			t.redeemed()
		}
	}
}
