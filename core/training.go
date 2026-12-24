package core

import (
	"fmt"
	"slices"
	"time"
)

// Training is a dummy that does not fight back, to get a feel for the bar.
type Training struct {
	ButtonList
	Bar      Bar
	Energy   int
	DummyHP  int
	DummyMax int
	LastHit  int
	Early    bool // the last hit was an early finish

	game *Game
}

func (g *Game) showTraining() {
	t := &Training{Energy: startEnergy, DummyHP: dummyHP, DummyMax: dummyHP, game: g}
	t.layout()
	g.Screen = t
}

func (t *Training) layout() {
	t.Buttons = []Button{
		{Label: Strike.Name, Area: Rect{8, 392, 268, 80}, Do: func() {
			t.Bar.press(&Strike, func(m *Move) { t.land(m, true) })
		}},
		{Label: fmt.Sprintf("%s +%d%%", textBonus, t.Bar.Bonus), Area: Rect{284, 392, 218, 80}, Do: t.nextBonus},
		{Label: textBack, Area: Rect{510, 392, 122, 80}, Do: t.game.showTown},
	}
}

func (t *Training) nextBonus() {
	i := slices.Index(trainingBonuses, t.Bar.Bonus)
	t.Bar.Bonus = trainingBonuses[(i+1)%len(trainingBonuses)]
	t.layout()
}

// land applies a move that took effect. A fallen dummy stands up again.
func (t *Training) land(m *Move, early bool) {
	if t.DummyHP == 0 {
		t.DummyHP = t.DummyMax
	}
	t.DummyHP = max(t.DummyHP-m.Damage, 0)
	t.Energy = min(t.Energy+m.Energy, MaxEnergy)
	t.LastHit, t.Early = m.Damage, early
}

// Update handles one frame: input first, then time passes.
func (t *Training) Update(in Input, dt time.Duration) {
	if in.Back {
		t.game.showTown()
		return
	}
	t.press(in)
	// The automatic attack only starts a resting bar, so it never finishes early.
	if t.game.Profile.AutoAttack && t.Bar.Move == nil {
		t.Bar.Move = &Strike
	}
	t.Bar.advance(dt, func(m *Move) { t.land(m, false) })
}
