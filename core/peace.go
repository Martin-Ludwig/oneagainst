package core

import "slices"

// Foes who never attack. The heroes do not begin with them either: the basic attack rests
// until the player presses something. A button above the skills ends such a fight at once,
// with the same reward, but nobody has been beaten then.

// PeaceArea is the button above the skills.
var PeaceArea = Rect{196, 256, 248, 72}

// calm reports whether a foe never attacks when it comes in an area.
func (a *Area) calm(k EnemyKind) bool { return k.peaceful || slices.Contains(a.Peaceful, k.ID) }

// noisy leaves out those who never attack once enough of them have come in this run.
func (r *Run) noisy(foes []EnemyKind) []EnemyKind {
	if r.quiet < peacefulMost {
		return foes
	}
	others := slices.DeleteFunc(slices.Clone(foes), r.Area.calm)
	if len(others) == 0 {
		return foes
	}
	return others
}

// greet finds out whether the foe that comes in is peaceful.
func (r *Run) greet(id string) {
	r.parting = false
	r.Enemy.Peaceful = r.Enemy.Peaceful || slices.Contains(r.Area.Peaceful, id)
	if r.Hero.Polite = r.Enemy.Peaceful; !r.Enemy.Peaceful || r.Enemy.Boss {
		return
	}
	if r.quiet++; !r.game.Profile.has(peaceSeen) {
		r.sayOnce(peaceSeen, textOnlyStands)
		r.sayNext(textSayGoodbye)
	}
}

// offerPeace adds the button. Where some are peaceful it is there for all others as well, and
// says why it does nothing.
func (r *Run) offerPeace() {
	if !r.fights() || r.Between() || !r.Enemy.Peaceful && len(r.Area.Peaceful) == 0 {
		return
	}
	b := Button{Label: TextLeavePeace, Area: PeaceArea, Key: KeySelect, Do: func() { r.parting = true }}
	if !r.Enemy.Peaceful {
		b.Disabled, b.Why = true, textThisOneStarted
	}
	r.Buttons = append(r.Buttons, b)
}

// leaveInPeace ends the fight without a winner. What was loaded lapses and costs nothing.
func (r *Run) leaveInPeace() {
	e := &r.Enemy
	e.Parted, r.parting = true, false
	r.Hero.Bar.stop()
	r.Hero.rest()
	r.Hero.Deeds.count(peaceKey)
	if e.Boss {
		r.usual = r.game.Profile.Counts[philippaKey] > 0 // only the first time pays like a boss
		r.Hero.Deeds.count(philippaKey)
	}
	r.cleared()
	if e.Name == boatsSunshade.Name && !r.game.Profile.has(shadeKey) {
		r.sayOnce(shadeKey, textMindTheShade)
	}
}

// bossPays is how much more the last fight of a run brings than the others.
func (r *Run) bossPays() int {
	if r.usual {
		return 1
	}
	return bossGoldFactor
}
