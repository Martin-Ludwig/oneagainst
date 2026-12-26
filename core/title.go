package core

import (
	"slices"
	"time"
)

// Opening shows the title when the game starts. Any press goes on.
type Opening struct {
	Age  time.Duration
	game *Game
	next Screen
}

// Open puts the title in front of the first screen. Who has only seen an older
// prologue gets the new one in between, once.
func (g *Game) Open() {
	first := g.Screen
	if _, telling := first.(*Story); !telling && !slices.Contains(g.Profile.Seen, prologueKey) {
		g.showPrologue(func() { g.Screen = first })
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
