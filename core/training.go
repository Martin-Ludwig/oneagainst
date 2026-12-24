package core

import (
	"fmt"
	"slices"
	"time"
)

// Training is a dummy that does not fight back, to try out bar and chains.
type Training struct {
	ButtonList // the skills of the hero come first, in the order of the chains
	Hero       Duelist
	Dummy      Duelist

	game *Game
}

func (g *Game) showTraining() {
	t := &Training{
		Hero: Duelist{
			// Half the HP, so that healing shows.
			Name: HeroName, HP: heroHP / 2, MaxHP: heroHP, Energy: startEnergy,
			Chains: []Chain{{Skill: &AttackSkill}, {Skill: &PoisonSkill}, {Skill: &BloodSkill}},
		},
		Dummy: Duelist{Name: DummyName, HP: dummyHP, MaxHP: dummyHP},
		game:  g,
	}
	t.layout()
	g.Screen = t
}

// layout rebuilds the buttons, because a skill is named after its next move.
func (t *Training) layout() {
	buttons := t.Buttons[:0]
	for i := range t.Hero.Chains {
		buttons = append(buttons, Button{
			Label: t.Hero.Chains[i].Next().Name,
			Area:  skillSlot(i),
			Do:    func() { t.Hero.press(i, &t.Dummy) },
		})
	}
	t.Buttons = append(buttons,
		Button{Label: fmt.Sprintf("%s +%d%%", textBonus, t.Hero.Bar.Bonus), Area: Rect{8, 4, 150, 72}, Do: t.nextBonus},
		Button{Label: textBack, Area: Rect{482, 4, 150, 72}, Do: t.game.showTown},
	)
}

// skillSlot is the fixed place of the i-th of four skills, two in each row.
func skillSlot(i int) Rect {
	return Rect{8 + int32(i%2)*316, 292 + int32(i/2)*94, 308, 86}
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
	if in.Skill > 0 && in.Skill <= len(t.Hero.Chains) {
		t.Hero.press(in.Skill-1, &t.Dummy)
	} else {
		t.press(in)
	}
	// The automatic attack only starts a resting bar, so it never finishes early.
	if t.game.Profile.AutoAttack && t.Hero.Bar.Move == nil {
		t.Hero.press(0, &t.Dummy)
	}
	t.Hero.advance(dt, &t.Dummy)
	t.Dummy.advance(dt, &t.Hero)
	if t.Dummy.HP == 0 {
		t.Dummy.HP = t.Dummy.MaxHP // it stands up again at once, keeping its poison
	}
	t.layout()
}
