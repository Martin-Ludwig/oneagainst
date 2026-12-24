package core

import (
	"fmt"
	"slices"
	"time"
)

// Training is a dummy that does not fight back, to try out bar and chains.
type Training struct {
	ButtonList
	Hero  Fighter
	Dummy Fighter

	game *Game
}

func (g *Game) showTraining() {
	t := &Training{
		Hero:  newHero(),
		Dummy: Fighter{Name: DummyName, HP: dummyHP, MaxHP: dummyHP},
		game:  g,
	}
	t.Hero.HP /= 2 // so that healing shows
	t.layout()
	g.Screen = t
}

// layout rebuilds the buttons, because a skill is named after its next move.
func (t *Training) layout() {
	t.setSkills(&t.Hero, &t.Dummy)
	t.Buttons = append(t.Buttons,
		Button{Label: fmt.Sprintf("%s +%d%%", textBonus, t.Hero.Bar.Bonus), Area: Rect{8, 4, 150, 72}, Do: t.nextBonus},
		Button{Label: textBack, Area: Rect{482, 4, 150, 72}, Do: t.game.showTown},
	)
}

func (t *Training) nextBonus() {
	bar := &t.Hero.Bar
	i := slices.Index(trainingBonuses, bar.Bonus)
	bar.Bonus = trainingBonuses[(i+1)%len(trainingBonuses)]
}

// Update handles one frame: input first, then time passes.
func (t *Training) Update(in Input, dt time.Duration) {
	if in.Back {
		t.game.showTown()
		return
	}
	t.press(in)
	t.game.autoAttack(&t.Hero, &t.Dummy)
	t.Hero.advance(dt, &t.Dummy)
	t.Dummy.advance(dt, &t.Hero)
	if !t.Dummy.Alive() {
		t.Dummy.HP = t.Dummy.MaxHP // it stands up again at once, keeping its poison
	}
	t.layout()
}
