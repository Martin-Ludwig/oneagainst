package core

// A night is what is going on in an area when the player comes back. The first
// trips are the plain area, until its boss is beaten. After that every trip is
// another one, so that repeating an area is not the same run again.
type Night struct {
	Name     string
	Foes     []EnemyKind
	Champion EnemyKind // waits halfway and is stronger than the others
}

// NightsOf returns the nights of an area, none if it always stays the same.
func NightsOf(set *Set) []Night { return nights[set.ID] }

// tonight returns the night of the next trip to a, nil for a plain one, and counts it.
// They take turns, with a plain trip after the last.
func (p *Profile) tonight(a Area) *Night {
	all := NightsOf(a.Set)
	if len(all) == 0 || !p.beaten(a.ID) {
		return nil
	}
	i := p.Nights[a.ID] % (len(all) + 1)
	p.Nights[a.ID] = i + 1
	if i == len(all) {
		return nil
	}
	return &all[i]
}

// kindOf returns an enemy of a set by its id.
func kindOf(set, id string) EnemyKind {
	for _, k := range setByID(set).Enemies {
		if k.ID == id {
			return k
		}
	}
	panic("no enemy " + id + " in " + set) // a test starts the game first
}

// as returns k under another name, with other skills and so much more HP in percent.
func (k EnemyKind) as(name string, hp int, skills ...string) EnemyKind {
	k.Name, k.HP, k.Skills = name, k.HP*hp/100, skills
	return k
}

// called returns k under another name.
func (k EnemyKind) called(name string) EnemyKind {
	k.Name = name
	return k
}

// strong returns k with other power, for a guest from an area that is easier or
// harder.
func (k EnemyKind) strong(power int) EnemyKind {
	k.Power = power
	return k
}
