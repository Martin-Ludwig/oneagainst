package core

import (
	"slices"
	"time"
)

// todo is an effect with everything read that it depends on.
type todo struct {
	Effect
	more    int  // from the stacks it counts
	passive bool // a small thing on the side
}

// aims reports whether e does something to the foe.
func (e Effect) aims() bool {
	switch e.Do {
	case doDamage, doInterrupt, doStrip, doDrainEnergy, doTake, doSell:
		return true
	}
	return e.To == byFoe || e.Who == byFoe
}

// holds answers c. early is whether the move in question was finished early.
func (f *Fighter) holds(c Condition, foe *Fighter, early bool) bool {
	who := f
	if c.Who == byFoe {
		who = foe
	}
	switch c.Is {
	case isHas:
		return who.Has(c.Status) >= c.Min
	case isHPBelow:
		return who.HP*100 < who.MaxHP*c.Percent
	case isFoeBigMove:
		return foe.Swings() // nobody is caught by a basic attack that goes on by itself
	case isEarly:
		return early
	case isEnergy:
		return f.Energy >= c.Min
	}
	return false
}

// read lists what m will do. All conditions and stacks are read before
// anything changes, so the order of the effects does not matter for them.
func (f *Fighter) read(m *Move, foe *Fighter, early bool) []todo {
	var list []todo
	add := func(effects []Effect) {
		for _, e := range effects {
			t := f.todo(e)
			if e.Per != nil {
				who := f
				if e.Per.Who == byFoe {
					who = foe
				}
				if t.more = e.Per.Amount * who.Has(e.Per.Status); e.Per.Status != Shield { // that has grown already
					t.more = f.might(t.more)
				}
			}
			list = append(list, t)
		}
	}
	add(m.Effects)
	for _, b := range m.Bonus {
		if f.holds(b.If, foe, early) {
			add(b.Effects)
		}
	}
	if f.linked(m, foe) {
		add(m.Link.Effects)
	}
	if f.follows(f.Waiting, m, foe, early) {
		n := len(list)
		add(f.Waiting.Follow.Effects)
		if more := f.edge(noEdge, func(e Edges) int { return e.Follow }); more != 0 {
			for i := range list[n:] {
				t := &list[n+i]
				t.Amount, t.more = t.Amount*(100+more)/100, t.more*(100+more)/100
			}
		}
	}
	if n := f.times(m); n > 1 {
		for i := range list {
			switch t := &list[i]; t.Do {
			case doDamage, doHeal, doApply:
				t.Amount, t.more = t.Amount*n, t.more*n
			}
		}
	}
	return list
}

// times is how many times over m does what it does, damage, healing and statuses alike. The
// most that there can be of a status holds all the same.
func (f *Fighter) times(m *Move) int {
	n := 1
	for _, t := range slices.Concat(f.Tricks, f.against) {
		if d, ok := t.(doubler); ok {
			n *= d.Times(f, m)
		}
	}
	return n
}

// damage is what the effect does, multiplied with factor.
func (t todo) damage(factor float64) int {
	return int(float64(t.Amount*max(t.Hits, 1)+t.more)*factor + 0.5)
}

// raw is the damage of a whole move before any trick.
func raw(list []todo, factor float64) (damage int) {
	for _, t := range list {
		if t.Do == doDamage {
			damage += t.damage(factor)
		}
	}
	return damage
}

// linked reports whether the status is there that m has a link with.
func (f *Fighter) linked(m *Move, foe *Fighter) bool {
	return m.Link != nil && f.holds(m.Link.If, foe, false)
}

// follows reports whether m would get the follow-up that from has left.
func (f *Fighter) follows(from, m *Move, foe *Fighter, early bool) bool {
	return from != nil && from.Skill != m.Skill && from.Follow.suits(m) &&
		(from.Follow.If == nil || f.holds(*from.Follow.If, foe, early))
}

// leave keeps the follow-up of m for the next skill. The one that was waiting is
// used up by now, or renewed. A miss changes nothing.
func (f *Fighter) leave(m *Move, missed bool) {
	switch {
	case missed:
	case f.leaves(m):
		f.Waiting, f.Poured = m, max(f.Poured, f.takes(m.Pours))
	case m.Pours > 0 && f.Waiting != nil && f.Waiting.Skill == m.Skill: // it still waits from the last time
	default:
		f.Waiting = nil
	}
}

// land makes the next move of skill i take effect.
func (f *Fighter) land(i int, foe *Fighter, early bool) {
	chain := &f.Chains[i]
	m := chain.Next()
	lent := f.lent
	f.lent, early = false, early && !lent
	skilled := !f.Tireless || i > 0
	gap := skilled && foe.gapes()
	chosen := !f.Tireless || i > 0 || early // and not only the basic attack that goes on by itself
	list, factor := f.read(m, foe, early), f.factor(foe)*f.force(m)
	low := f.low()
	if m.Big && low {
		factor = factor * (100 + tideHeavy) / 100
	}
	repeated, share := false, 100
	if skilled { // the rules on the floor are for what one chooses to do
		repeated = f.repeats(*chain)
		chain.repeated, f.before = repeated, m.Skill
		share = f.stamped(m, repeated)
	}
	factor = factor * float64(share) / 100
	praise := f.praised(m)
	factor = factor * float64(100+praise) / 100
	l := Landing{Move: m, Hers: f.Hers(m), Early: early, Heavy: m.Big && low, Share: share, Parries: early && !gap && !f.given && f.parry(foe)}
	if f.follows(f.Waiting, m, foe, early) {
		l.Followed = f.Waiting
	}
	if f.linked(m, foe) {
		l.Linked = m.Link.If.Status
	}

	blow := Blow{Index: i, Move: m, Pressed: !f.Tireless || i > 0, Early: early, Hers: l.Hers, Theirs: len(f.Tricks) > 0, Parried: m.Big && f.Weight > 0 && f.Parried, Lent: lent}
	aims, spared := false, false
	for _, t := range list {
		aims = aims || t.aims()
	}
	switch {
	case !aims:
	case f.Has(Blind) > 0:
		f.drop(Blind)
		l.Missed = true
	case foe.Has(Decoy) > 0:
		foe.use(Decoy)
		l.Missed = true
	case foe.Scarf:
		foe.Scarf = false
		l.Missed = true
	case foe.mimics && repeated && f.ruled(NoRepeats):
		l.Missed, l.Bounced = true, true
	case f.slips(blow, foe):
		l.Missed, spared = true, true
	}

	if !spared {
		f.Energy = addEnergy(f.Energy, f.Price(m))
	}
	healed, shielded := 0, 0
	hit, broke, slowed := false, false, foe.Has(Slow) > 0
	blow.Raw = raw(list, factor)
	left, weighed := blow.Raw, 0
	if blow.Raw > 0 && !l.Missed {
		blow.Damage = blow.Raw
		weighed = f.weighed(blow, foe)
	}
	foe.open = f.Inside != Nobody && blow.Of() == f.Inside
	defer func() { foe.open = false }()
	for _, t := range list {
		if t.aims() && l.Missed {
			continue
		}
		switch t.Do {
		case doDamage:
			hit = true
			damage := 0 // its share of what the tricks have left of the whole move
			if part := t.damage(factor); left > 0 {
				damage = weighed * part / left
				left, weighed = left-part, weighed-damage
			}
			l.Damage += damage
			whole := foe.layers()
			if foe.Sand != nil {
				foe.Sand.passed = !chosen
			}
			l.Blocked += foe.hurt(damage, max(t.Hits, 1))
			f.Deeds.Torn += whole - foe.layers()
		case doInterrupt:
			if foe.interrupted() {
				broke = true
			} else {
				l.Resisted = foe.Bar.Move != nil
			}
		case doSpeedCooldowns:
			f.speedUp(i, t.Seconds)
		default:
			if t.Do == doHeal || t.Do == doApply && t.Status == Shield {
				t.Amount, t.more = t.Amount*(100+praise)/100, t.more*(100+praise)/100
			}
			switch {
			case t.Do == doHeal:
				healed += t.Amount + t.more
			case t.Do == doApply && t.Status == Shield && t.To != byFoe:
				shielded += t.Amount
			}
			f.do(t, foe)
		}
	}
	if !l.Missed && !broke && f.tips(m, foe) {
		broke, l.Resisted = true, false
	}
	if hit {
		f.drop(Veil)
		if foe.mimics {
			foe.Coat = m.Skill.Color
		}
	}
	if l.Missed {
		l.Followed, l.Linked = nil, noStatus
	}
	if m.Skill.Slot != Auto || l.Followed != nil { // the basic attack wastes nothing that waits for a skill
		f.leave(m, l.Missed)
	}
	if !l.Missed {
		l.TurnedOn = !chain.On() && m.Skill.Lasting != nil
		chain.turnOn()
	}
	begun := f.begun && !f.atOnce(i)
	chain.uses++
	chain.step()
	if begun && chain.Free {
		chain.Cooldown = 0
	}
	chain.Free = chain.Free && begun
	f.begun = f.begun && !begun
	f.Last = l
	f.takeTurns(i, m)
	f.sparkle(i, foe, l.Missed)
	f.Manners.bow()
	if f.Oven != nil && m.Skill.Vents {
		f.Oven.vent()
	}
	if f.Paint != nil && m.Skill.Coats {
		f.Paint.coat()
	}

	d := &f.Deeds
	d.Hardest = max(d.Hardest, l.Damage)
	if !l.Missed {
		if chosen {
			d.Landed++
			f.cued()
			d.Cooled += one(foe.Oven.cool(m))
			foe.Ears.hear(m, l.Damage, healed, shielded)
			foe.Asking.hear(m)
			foe.Trail.feel()
		}
		foe.Cloth.feel(m, early)
		foe.House.feel(m, early, l.Damage)
		foe.Rails.feel(m, l.Damage)
		foe.Ends.feel(m, l.Damage, foe.Bar.Move != nil || broke, d)
		f.send(m, l.Damage, healed, shielded)
		f.Pull.hold(m)
		f.Applause.hear(m, foe, d)
		foe.Hedge.feel(m, l.Damage)
		foe.Sweater.feel(m, l.Damage, broke && foe.Lost.Move.Big)
		foe.Votes.feel(m, early, l.Damage, foe.Voting() || broke && foe.Lost.Move.Skill == motionCarried)
		if skilled {
			foe.Nodder.hear(i, begun)
			foe.Manners.feel(gap)
		}
		if len(f.against) > 0 || len(f.Tricks) > 0 {
			blow.Damage, blow.Stopped = l.Damage, broke
			f.blows = append(f.blows, blow)
		}
		f.repaid(i, m, lent)
		d.Costly += one(m.Energy < 0)
		if len(f.Tricks) == 0 && m.Energy < 0 && hit && l.Damage > 0 {
			d.count(costlyKey)
		}
		if aims {
			if chosen {
				f.touched(m, foe)
			}
			foe.Temper.feel(m, early, l.Damage)
		}
		if early && !f.given {
			d.Clean++
		}
		if chosen && hit && foe.Barrel != nil && foe.Barrel.Aloft > 0 {
			d.Aloft++
		}
	}
	switch {
	case f.given:
	case early:
		f.object(m)
		f.peel()
		d.Perfects++
		d.Streak++
	case !f.atOnce(i) && !lent: // nobody could have finished that one early
		d.Streak = 0
	}
	if m.Heals() || m.Skill.Slot == Heal {
		d.Heals++
	}
	if broke {
		d.Broken++
		if foe.Lost.Move.Big {
			d.Stopped++
		}
	}
	if l.Bounced {
		d.Bounced++
	}
	big := chosen && m.Big && !l.Missed
	if big {
		d.Big++
		if slowed && l.Damage > 0 && !foe.Alive() {
			d.Cold++
		}
	}
	if early && f.high() {
		d.Light++
	}
	if chosen && low && l.Damage > 0 {
		d.Knocks++
		if m.Big {
			d.Heavy++
			d.Knocks += bigKnock - 1
		}
	}
	for _, loud := range [...]bool{early, broke, big, chosen && l.Followed != nil} {
		if loud {
			d.Loud++
		}
	}

	// Whoever falls does not strike back.
	if hit && foe.Alive() {
		if foe.Has(Thorns) > 0 {
			f.lose(foe.powered(statusRules[Thorns].amount), Thorns)
		}
		foe.trigger(onHitTaken, f)
		if m.Skill.Slot == Auto {
			f.trigger(onAutoHit, foe)
		}
	}
	if broke {
		f.trigger(onInterrupt, foe)
	}
	if early {
		f.trigger(onEarlyFinish, foe)
	}
	if f.Has(Hex) > 0 && foe.Alive() {
		f.use(Hex)
		f.lose(foe.powered(foe.might(statusRules[Hex].amount)), Hex)
	}
}

// do carries out one effect of a move or a passive. The damage is that of a
// passive: it goes through shields and never misses.
func (f *Fighter) do(t todo, foe *Fighter) {
	switch t.Do {
	case doDamage:
		foe.lose(f.powered(t.Amount), noStatus)
	case doHeal:
		f.heal(t.Amount+t.more, t.passive, foe)
	case doApply:
		if t.To == byFoe {
			foe.give(t.Status, t.Amount, f)
		} else {
			f.give(t.Status, t.Amount, f)
		}
	case doConsume:
		if t.Who == byFoe {
			foe.drop(t.Status)
		} else {
			f.drop(t.Status)
		}
	case doCleanse:
		f.shed(t.Amount, cleanseOrder)
	case doStrip:
		foe.shed(t.Amount, stripOrder)
	case doTake:
		if foe.shed(1, stripOrder) > 0 {
			f.give(Shield, t.Amount, f)
		}
	case doSell:
		if foe.sold() {
			f.give(Shield, t.Amount, f)
		}
	case doFlood:
		if f.Tide != nil {
			f.Tide.flood()
		}
	case doRewind:
		f.rewind(foe)
	case doLaugh:
		f.laugh(foe, t.Amount)
	case doGainEnergy:
		f.Energy = addEnergy(f.Energy, t.Amount)
	case doDrainEnergy:
		stolen := min(t.Amount, foe.Energy)
		foe.Energy -= stolen
		f.Energy = addEnergy(f.Energy, stolen)
	case doLoseHP:
		if n := min(t.Amount, f.HP-1); n > 0 {
			f.lose(n, noStatus)
		}
	}
}

// speedUp shortens the cooldowns of all skills but i.
func (f *Fighter) speedUp(i, seconds int) {
	for j := range f.Chains {
		if j != i {
			f.Chains[j].speedUp(seconds)
		}
	}
}

// trigger lets every passive and lasting power work that waits for this moment.
func (f *Fighter) trigger(when string, foe *Fighter) {
	for i := range f.Chains {
		c := &f.Chains[i]
		work := func(p *Passive, rest *time.Duration) {
			if p == nil || p.Trigger != when || *rest > 0 || !f.allows(p, foe) {
				return
			}
			*rest, c.Fired = f.takes(p.Seconds), firedShown
			for _, e := range p.Effects {
				t := f.todo(e)
				t.passive = true
				f.do(t, foe)
			}
		}
		work(c.Skill.Passive, &c.rest)
		if c.On() {
			work(c.Skill.Lasting, &c.onRest)
		}
	}
}

// allows reports whether the condition of p holds, if it has one.
func (f *Fighter) allows(p *Passive, foe *Fighter) bool {
	return p.If == nil || f.holds(*p.If, foe, false)
}

// modifier is the sum of what the equipment, the passives and the lasting powers of
// the fighter change all the time.
func (f *Fighter) modifier(stat string, foe *Fighter) int {
	sum := 0
	for _, e := range f.Traits {
		if e.Stat == stat {
			sum += e.Amount
		}
	}
	add := func(p *Passive) {
		if p == nil || p.Trigger != onAlways || !f.allows(p, foe) {
			return
		}
		for _, e := range p.Effects {
			if e.Stat == stat {
				sum += e.Amount
			}
		}
	}
	for _, c := range f.Chains {
		add(c.Skill.Passive)
		if c.On() {
			add(c.Skill.Lasting)
		}
	}
	return sum
}

// factor is what the damage of a move is multiplied with.
func (f *Fighter) factor(foe *Fighter) float64 {
	percent := func(s Status) int { return statusRules[s].amount }
	more := f.Has(Rage)*percent(Rage) + foe.Has(Cracked)*percent(Cracked) +
		f.modifier(statDamage, foe) + foe.modifier(statDamageTaken, f) - foe.Has(Ally)*percent(Ally)
	if f.Form > 0 {
		more += stretchHits
	}
	if foe.Form < 0 {
		more -= stretchHolds
	}
	if foe.Cabinet != nil && foe.Cabinet.Open > 0 {
		more += cabinetHits
	}
	product := float64(f.Power) * float64(100+min(more, maxMore)) / 100 / 100
	if f.Has(Veil) > 0 {
		product = product * float64(100+percent(Veil)) / 100
	}
	if f.Has(Weak) > 0 {
		product = product * float64(100-percent(Weak)) / 100
	}
	if s := foe.Barrel; s != nil {
		if s.Aloft > 0 {
			product *= aloftHits
		} else {
			product *= seatedHits
		}
	}
	product *= float64(100+f.edge(foeForce, heroForce)) / 100
	return product * f.turn() * f.Oven.heat() * f.Flag.courage() * f.Temper.loud() * f.House.weight() * foe.Temper.sore() * foe.Sleepy.sore() * foe.Votes.sore() * foe.Manners.sore() * f.Manners.extra() * f.Hem.gentle(f.charging)
}
