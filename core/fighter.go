package core

// Fighter is anyone who takes part in a battle: the hero or an enemy.
type Fighter struct {
	Name   string
	HP     int
	MaxHP  int
	Attack int
}

// Alive reports whether the fighter can still fight.
func (f Fighter) Alive() bool {
	return f.HP > 0
}

func (f *Fighter) takeHit(dmg int) {
	f.HP = max(f.HP-dmg, 0)
}
