package core

import "time"

// Opening shows the title when the game starts. Any press goes on.
type Opening struct {
	Age  time.Duration
	game *Game
	next Screen
}

// Open puts the title in front of the first screen.
func (g *Game) Open() {
	g.Screen = &Opening{game: g, next: g.Screen}
}

// Update handles one frame of input.
func (o *Opening) Update(in Input, dt time.Duration) {
	o.Age += dt
	if in.pressed() || in.Pause {
		o.game.Screen = o.next
	}
}
