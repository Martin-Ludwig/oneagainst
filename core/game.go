// Package core holds the game state and rules. It knows nothing about
// windows, drawing or devices.
package core

// Screen is one "page" of the game: the menu, a battle, ...
type Screen interface {
	Update(g *Game, in Input)
}

// Options describes what the platform can do.
type Options struct {
	CanQuit bool // false in the browser, where a game cannot close itself
}

// Game owns the state that lives across screens.
type Game struct {
	Screen  Screen
	options Options
	quit    bool
}

// NewGame returns a game that starts on the menu.
func NewGame(o Options) *Game {
	g := &Game{options: o}
	g.Screen = newMenu(o)
	return g
}

// Update advances the game by one frame.
func (g *Game) Update(in Input) {
	g.Screen.Update(g, in)
}

// Done reports whether the player asked to quit.
func (g *Game) Done() bool {
	return g.quit
}

func (g *Game) showMenu() {
	g.Screen = newMenu(g.options)
}
