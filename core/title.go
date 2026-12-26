package core

import "time"

// Opening shows the title when the game starts. Any press goes on.
type Opening struct {
	Age  time.Duration
	game *Game
	next Screen
}

// Open puts the title in front of the first screen. In between comes, once, what is new
// in the parts of the story that the player had seen before: another prologue, or a
// scene that was added.
func (g *Game) Open() {
	first := g.Screen
	if _, telling := first.(*Story); !telling {
		late := func() { g.tellOnce(g.Profile.missed(), func() { g.Screen = first }) }
		if g.Profile.has(prologueKey) {
			late()
		} else {
			g.showPrologue(late)
		}
	}
	g.Screen = &Opening{game: g, next: g.Screen}
}

// Update handles one frame of input.
func (o *Opening) Update(in Input, dt time.Duration) {
	o.Age += dt
	if in.pressed() || in.Pause {
		o.game.Screen = o.next
	}
}
