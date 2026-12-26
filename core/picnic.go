package core

import "time"

// King Ant lifts one thing after the other, and each is heavier than the one before. All
// of it is a single long bar. Whoever stops him, with an interruption or with a big move
// that costs energy, gets on his head what he holds at that moment. To stop him early is
// safe, to wait for the basket hurts him most, and whoever waits too long gets it thrown
// at them.

// Load is what King Ant holds over his head.
type Load int

const (
	Biscuit Load = iota
	JamJar
	Basket
	NoLoad
)

// kindsOfLoad is how many things he lifts in one go.
const kindsOfLoad = int(NoLoad)

func loadAt(progress float32) Load {
	return Load(min(int(progress*float32(kindsOfLoad)), kindsOfLoad-1))
}

// Carries is what the foe holds and whether it lies on top of him already.
func (e *Enemy) Carries() (load Load, fell bool) {
	switch {
	case !e.Lifts:
	case e.Interrupted > 0 && e.spilled > 0 && e.Lost.Move != nil && e.Lost.Move.Skill.Loose:
		return loadAt(e.Lost.Progress), true
	case e.Bar.Move != nil && e.Bar.Move.Skill.Loose:
		return loadAt(e.Bar.Progress()), false
	}
	return NoLoad, false
}

// lift lets the rule of the king work. fell is whether he was stopped since the last frame.
func (e *Enemy) lift(fell bool, hero *Fighter) {
	if fell {
		load := loadAt(e.Lost.Progress)
		e.lose(dropHurts[load], noStatus)
		hero.Deeds.Baskets += one(load == Basket)
	}
	b := &e.Bar
	begins := b.Move != nil && b.Move.Skill.Loose
	if e.halved() {
		e.remark(textWholeBasket)
		if begins && !e.lifting {
			b.Charged = max(b.Charged, time.Duration(float64(b.Time)*halfwayUp))
		}
	}
	e.lifting = begins
}
