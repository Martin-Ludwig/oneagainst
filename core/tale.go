package core

import "fmt"

// Some fights are only told by somebody who sits at a table. Their foes step up in the
// order of the list (Area.InOrder), without chance, guests or nights. Nobody can lose in
// a tale (Area.Told): the HP of the heroes stay at 1. It pays once, like any other area,
// and counts neither for the day nor for anything else that the game counts.

// mustBeInOrder stops the game if a foe is missing in the order: a test starts it first.
func (a Area) mustBeInOrder() {
	switch {
	case !a.InOrder:
	case len(a.Enemies) != a.Stages-1:
		panic(fmt.Sprintf("%s has %d foes in order for %d fights before the boss", a.ID, len(a.Enemies), a.Stages-1))
	case len(a.Guests)+len(a.Forks.Before)+len(a.Hails) > 0:
		panic(a.ID + " has an order, so nobody else can step up")
	}
}

// retold reports whether the tale was heard before, so that it brings nothing.
func (r *Run) retold() bool { return r.Area.Told && r.game.Profile.beaten(r.Area.ID) }

// hearOut is what is left of watch in a tale.
func (r *Run) hearOut() {
	fresh := r.challenged()
	if fresh { // a tale is an area of its world like any other
		r.awarded(WorldOf(r.Area))
	}
	if fresh || r.Outcome != Fighting {
		r.game.save()
	}
}
