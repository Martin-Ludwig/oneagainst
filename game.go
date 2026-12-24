package main

// Game owns the state that lives across screens.
type Game struct {
	screen Screen
	quit   bool
}

// NewGame returns a game that starts on the menu.
func NewGame() *Game {
	return &Game{screen: NewMenu()}
}

// SetScreen switches to another screen, e.g. from the menu to a battle.
func (g *Game) SetScreen(s Screen) {
	g.screen = s
}

// Quit asks the main loop to stop after this frame.
func (g *Game) Quit() {
	g.quit = true
}

func (g *Game) Update() {
	g.screen.Update(g)
}

func (g *Game) Draw() {
	g.screen.Draw()
}
