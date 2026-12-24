package core

import "fmt"

// Battle is a placeholder fight: every attack trades one hit each.
type Battle struct {
	ButtonList
	Hero  Fighter
	Enemy Fighter
	Log   []string // what happened in the last turn
}

func newBattle() *Battle {
	b := &Battle{
		Hero:  Fighter{Name: "Hero", HP: 100, MaxHP: 100, Attack: 5},
		Enemy: Fighter{Name: "Slime", HP: 30, MaxHP: 30, Attack: 2},
	}
	b.Buttons = []Button{
		{ID: ButtonAttack, Label: "Attack", Area: Rect{60, 380, 250, 72}},
		{ID: ButtonMenu, Label: "Menu", Area: Rect{330, 380, 250, 72}},
	}
	return b
}

// Over reports whether one side has fallen.
func (b *Battle) Over() bool {
	return !b.Hero.Alive() || !b.Enemy.Alive()
}

// Update handles one frame of input.
func (b *Battle) Update(g *Game, in Input) {
	if in.Back {
		g.showMenu()
		return
	}
	id, ok := b.press(in)
	if !ok {
		return
	}
	switch id {
	case ButtonAttack:
		b.turn()
	case ButtonMenu, ButtonContinue:
		g.showMenu()
	}
}

// turn lets the hero hit first; a fallen enemy does not hit back.
func (b *Battle) turn() {
	b.Log = b.Log[:0]
	b.attack(&b.Hero, &b.Enemy)
	if b.Enemy.Alive() {
		b.attack(&b.Enemy, &b.Hero)
	}
	if b.Over() {
		b.ButtonList = ButtonList{Buttons: []Button{
			{ID: ButtonContinue, Label: "Continue", Area: Rect{190, 380, 260, 72}},
		}}
	}
}

func (b *Battle) attack(from, to *Fighter) {
	to.takeHit(from.Attack)
	b.Log = append(b.Log, fmt.Sprintf("%s attacked %s for %d", from.Name, to.Name, from.Attack))
}
