package core

import "time"

// Hat stands between the two sides: every costly move that lands throws a coin into it. From
// two coins on the heroes win it with a stolen move, with the move that they make together and
// with a perfect finish, the foe with a big move. The fifth coin tips it over whoever threw it.
// It is the rule of a whole place and stays for a run. Its numbers are in content_ball.go.
type Hat struct {
	noTrick
	Coins   int           // in it now, HatTips-1 make it wobble
	Emptied HatEnd        // how it was emptied the last time
	Since   time.Duration // since then
	foeWon  bool          // the foe has had it, so not the next time
	struck  []Blow        // of the foe, they wait until the heroes had their say
	reply   Pause         // until the second line about the first coin
}

// HatEnd is how the hat was emptied.
type HatEnd int

const (
	HatFull         HatEnd = iota // nobody has emptied it yet
	HatWon                        // the heroes have won it
	HatTaken                      // the foe has won it
	HatTippedFoe                  // it fell on the foe
	HatTippedHeroes               // it fell on the heroes
)

const (
	hatFullCoins = HatTips - 1 // for fullKey, and it wobbles
	hatWobbles   = "hat_wobbles"
)

func newHat() Trick { return &Hat{Since: time.Hour} }

// thrower is a boss that throws more than one coin.
type thrower interface{ throws() int }

// coinWatcher is a boss that looks at the coins. keeps is how many it puts back when it has won.
type coinWatcher interface {
	fell()
	keeps() int
}

// Wobbles reports whether the next coin tips the hat.
func (h *Hat) Wobbles() bool { return h.Coins == HatTips-1 }

func (h *Hat) Begin(*Bout) { h.struck, h.foeWon = nil, false }

func (h *Hat) Pass(b *Bout) bool {
	h.Since += b.Dt
	if h.reply > 0 && !h.reply.Pass(b.Dt) {
		b.Say(textWinTheHat)
	}
	h.tipOnHeroes(b) // nobody has won it in the same moment
	for _, m := range h.struck {
		h.answer(b, m)
	}
	h.struck = nil
	return false
}

func (h *Hat) Feel(b *Bout, m Blow) {
	if !m.Pressed || !m.Costly() {
		return
	}
	h.throw(b, 1)
	if m.Early || !b.Foe.Alive() && wonAnyway(b, m) {
		h.win(b)
	}
}

// wonAnyway reports whether the blow that beat the foe was a stolen move or one of both. Knot
// and Pinch do not tell anybody about those any more, and a fifth coin would fall on the heroes.
func wonAnyway(b *Bout, m Blow) bool {
	for _, t := range b.Foe.Tricks {
		switch t := t.(type) {
		case *Knot:
			if t.shares(m) {
				return true
			}
		case *Pinch:
			if t.Gold && !t.taken && m.Damage > 0 {
				return true
			}
		}
	}
	return false
}

func (h *Hat) Struck(_ *Bout, m Blow) { h.struck = append(h.struck, m) }

// Won settles what the last move of the heroes has left behind.
func (h *Hat) Won(b *Bout) {
	h.struck = nil
	h.tipOnHeroes(b)
}

func (h *Hat) robbed(b *Bout, _ *Move) { h.win(b) }
func (h *Hat) pulled(b *Bout)          { h.win(b) }

func (h *Hat) throw(b *Bout, n int) {
	h.Coins += n
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(coinWatcher); ok {
			t.fell()
		}
	}
	if b.Once(hatSeen, textCoinInTheHat) {
		h.reply = Pause(TwistShown)
	}
	if h.Wobbles() {
		b.Once(hatWobbles, textItWobbles)
	}
}

func (h *Hat) empty(how HatEnd) (coins int) {
	coins, h.Coins, h.Emptied, h.Since = h.Coins, 0, how, 0
	return coins
}

// win gives the hat to the heroes. It is empty afterwards, so a move wins it only once.
func (h *Hat) win(b *Bout) {
	if h.Coins < HatNeeds {
		return
	}
	n := h.empty(HatWon)
	h.foeWon = false
	b.Count(hatKey)
	if n >= hatFullCoins {
		b.Count(fullKey)
	}
	b.Harm(n * coinHits)
}

// hurtHeroes never knocks them out.
func hurtHeroes(b *Bout, hp int) {
	if hp = min(hp, b.Heroes.HP-1); hp > 0 {
		b.Heroes.hurt(hp, 1)
	}
}

func (h *Hat) tipOnHeroes(b *Bout) {
	if h.Coins < HatTips {
		return
	}
	h.empty(HatTippedHeroes)
	h.foeWon = false
	hurtHeroes(b, tipCosts)
}

// answer is what a move of the foe does with the hat.
func (h *Hat) answer(b *Bout, m Blow) {
	if m.Costly() {
		n := 1
		for _, t := range b.Foe.Tricks {
			if t, ok := t.(thrower); ok {
				n = t.throws()
			}
		}
		h.throw(b, n)
		if h.Coins >= HatTips {
			h.foeWon = false
			b.Harm(h.empty(HatTippedFoe) * coinHits)
			return
		}
	}
	if !m.Move.Big || m.Damage <= 0 || h.foeWon || h.Coins < HatNeeds {
		return
	}
	h.foeWon = true
	hurtHeroes(b, h.empty(HatTaken)*coinCosts)
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(coinWatcher); ok {
			if n := t.keeps(); n > 0 {
				h.Coins = n
				t.fell()
			}
		}
	}
}
