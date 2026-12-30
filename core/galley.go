package core

import "cmp"

// Souvenir is something that the two bring home with them. It stays in the galley for good.
type Souvenir struct {
	Key   string
	After string // the scene that brings it
	Asks  string // only for those who gave a certain answer when this was asked, empty for everybody
	Kept  string // the answer
}

// Souvenirs are in the order in which they come, which is that of their pictures.
var Souvenirs = []Souvenir{
	{"lists", twoLists.Key, "", ""},
	{"lifebelt", bathEnding.Key, "", ""},
	{"number", caseArrival.Key, "", ""},
	{"recipe", feastKey, "", ""},
}

// AtHome reports whether it is on board already.
func (s Souvenir) AtHome(p *Profile) bool {
	return p.has(s.After) && (s.Asks == "" || s.Kept == cmp.Or(p.Answered(s.Asks), firstAnswers[s.Asks]))
}

// keptKey is what one of the three things from the pile in the nursery is saved under.
const keptKey = "kept_from_the_pile"
