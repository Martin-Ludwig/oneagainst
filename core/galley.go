package core

// Souvenir is something that the two bring home with them. It stays in the galley for good.
type Souvenir struct {
	Key   string
	After string // the scene that brings it
}

// Souvenirs are in the order in which they come, which is that of their pictures.
var Souvenirs = []Souvenir{
	{"lifebelt", bathEnding.Key},
	{"number", caseArrival.Key},
	{"recipe", feastKey},
}

// AtHome reports whether it is on board already.
func (s Souvenir) AtHome(p *Profile) bool { return p.has(s.After) }
