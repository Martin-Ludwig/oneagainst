package core

// Overtime shovels coal and gets faster with every shovel, until she blows the whistle by
// accident: then she stands still and begins at none again. A costly hit puts off the next
// shovel.
type Overtime struct {
	noTrick
	Shovel  Turns // the clock to the next shovel
	Shovels int   // of ShovelsMost, they stay up while the whistle blows
	Still   Pause // the whistle blows: she stands still
}

func newOvertime() Trick { return &Overtime{Shovel: Turns{Every: shovelEvery}} }

func (o *Overtime) Pass(b *Bout) (idle bool) {
	if o.Still > 0 {
		if o.Still.Pass(b.Dt) {
			return true
		}
		o.Shovels = 0
		return false
	}
	if !o.Shovel.Pass(b.Dt) {
		return false
	}
	o.Shovels++
	b.Say(textOneMoreThing)
	if o.Shovels < ShovelsMost {
		return false
	}
	o.Still = Pause(WhistleStops)
	b.Empty()
	b.Say(textEndOfTheShift)
	b.Count(whistleKey)
	return true
}

func (o *Overtime) Feel(_ *Bout, m Blow) {
	if o.Still == 0 && m.Pressed && m.Costly() && m.Damage > 0 {
		o.Shovel.Clock -= shovelLater
	}
}

func (o *Overtime) Edges() Edges { return Edges{FoeSpeed: o.Shovels * shovelFast} }
