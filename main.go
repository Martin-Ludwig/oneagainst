package main

import (
	"fmt"
	"oneagainst/internal/game"

	rl "github.com/gen2brain/raylib-go/raylib"
)

const (
	screenWidth  = 640
	screenHeight = 480
)

// Game holds the current game state.
type Game struct {
	hero  game.Character
	enemy game.Character
}

func newGame() Game {
	return Game{
		hero:  game.Character{Name: "Hero", Hp: 100, Att: 5},
		enemy: game.Character{Name: "Enemy", Hp: 100, Att: 1},
	}
}

// Update advances the game state by one frame.
func (g *Game) Update() {
	if rl.IsKeyPressed(rl.KeyEnter) {
		g.hero.Hp -= g.enemy.Att
		g.enemy.Hp -= g.hero.Att
	}
}

// Draw renders the current game state.
func (g *Game) Draw() {
	drawCharacter(g.hero, 200, rl.Green)
	drawCharacter(g.enemy, 220, rl.Red)
}

func drawCharacter(c game.Character, y int32, color rl.Color) {
	rl.DrawText(fmt.Sprintf("%s  %dhp", c.Name, c.Hp), 190, y, 20, color)
}

func main() {
	rl.InitWindow(screenWidth, screenHeight, "One Against")
	defer rl.CloseWindow()
	rl.SetTargetFPS(60)

	g := newGame()

	for !rl.WindowShouldClose() {
		g.Update()

		rl.BeginDrawing()
		rl.ClearBackground(rl.RayWhite)
		g.Draw()
		rl.EndDrawing()
	}
}
