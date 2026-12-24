package main

// Screen is one "page" of the game: the menu, a battle, ...
// Any type that has these two methods is a Screen automatically.
type Screen interface {
	Update(g *Game)
	Draw()
}
