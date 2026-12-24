package main

import (
	"fmt"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// Fighter is anyone who takes part in a battle: the hero or an enemy.
type Fighter struct {
	Name   string
	HP     int
	MaxHP  int
	Attack int
}

// Battle is a placeholder fight: Confirm trades one hit each, Back returns to the menu.
type Battle struct {
	hero  Fighter
	enemy Fighter
	log   string
}

func NewBattle() *Battle {
	return &Battle{
		hero:  Fighter{Name: "Hero", HP: 100, MaxHP: 100, Attack: 5},
		enemy: Fighter{Name: "Slime", HP: 30, MaxHP: 30, Attack: 2},
	}
}

func (b *Battle) over() bool {
	return b.hero.HP <= 0 || b.enemy.HP <= 0
}

func (b *Battle) Update(g *Game) {
	if Pressed(ActionBack) {
		g.SetScreen(NewMenu())
		return
	}
	if !Pressed(ActionConfirm) {
		return
	}
	if b.over() {
		g.SetScreen(NewMenu())
		return
	}

	b.enemy.TakeHit(b.hero.Attack)
	b.logMessage(fmt.Sprintf("%s attacked %s for %d", b.hero.Name, b.enemy.Name, b.hero.Attack))
	if b.over() {
		g.SetScreen(NewMenu())
		return
	}

	b.hero.TakeHit(b.enemy.Attack)
	b.logMessage(fmt.Sprintf("%s attacked %s for %d", b.enemy.Name, b.hero.Name, b.enemy.Attack))
	if b.over() {
		g.SetScreen(NewMenu())
		return
	}
}

func (b *Battle) Draw() {
	drawFighter(b.hero, 60, rl.DarkGreen)
	drawFighter(b.enemy, 380, rl.Maroon)

	msg := "Confirm: attack   Back: menu"
	if b.over() {
		msg = "Battle over - Confirm to continue"
	}
	rl.DrawText(msg, 60, 420, 20, rl.Gray)

	drawLogMessage(b.log)
}

func drawFighter(f Fighter, x int32, color rl.Color) {
	rl.DrawRectangle(x, 160, 120, 120, color) // placeholder sprite
	rl.DrawText(fmt.Sprintf("%s  %d/%d", f.Name, max(f.HP, 0), f.MaxHP), x, 300, 20, color)
}

func drawLogMessage(m string) {
	rl.DrawText(fmt.Sprintf("%s", m), 180, 350, 20, rl.Blue)
}

func (b *Battle) logMessage(m string) {
	b.log = m
}

func (f *Fighter) TakeHit(dmg int) {
	f.HP -= dmg
}
