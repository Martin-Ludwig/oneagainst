package core

import (
	"fmt"
	"slices"
	"time"
)

// hitsPerSave is how many hits on the dummy are counted before they are saved.
const hitsPerSave = 10

// Training is a place to try out every skill. The dummy only strikes slowly
// now and then, so that there is something to interrupt and to guard against.
type Training struct {
	ButtonList
	Hero  Fighter
	Dummy Fighter

	wait time.Duration // until the dummy strikes again
	game *Game
}

func (g *Game) showTraining() {
	t := &Training{
		Hero: g.Profile.hero(g.Profile.Practice),
		Dummy: Fighter{
			Name: DummyName, HP: dummyHP, MaxHP: dummyHP, Power: 100, Energy: MaxEnergy,
			Chains: []Chain{{Skill: dummySwing.under(g.Profile.lore())}},
		},
		wait: dummyPause,
		game: g,
	}
	t.Hero.HP /= 2 // so that healing shows
	t.Hero.Energy = MaxEnergy
	t.Hero.begin(&t.Dummy)
	t.layout()
	g.Screen = t
}

// layout rebuilds the buttons, because a skill is named after its next move.
func (t *Training) layout() {
	g := t.game
	t.setSkills(&t.Hero, &t.Dummy)
	t.Buttons = append(t.Buttons,
		Button{Label: textEquipment, Area: Rect{96, 0, 150, 72}, Do: func() { g.showEquipment(true, 0, g.showTraining) }},
		Button{Label: fmt.Sprintf("%s +%d%%", textBonus, t.Hero.Gate), Area: Rect{490, 0, 150, 72}, Do: t.nextBonus},
		Button{Label: textBack, Area: Corner, Do: t.leave},
	)
}

func (t *Training) leave() {
	t.game.save()
	t.game.showTown()
}

func (t *Training) nextBonus() {
	i := slices.Index(trainingBonuses, t.Hero.Gate)
	t.Hero.Gate = trainingBonuses[(i+1)%len(trainingBonuses)]
}

// Update handles one frame: input first, then time passes.
func (t *Training) Update(in Input, dt time.Duration) {
	if in.Back {
		t.leave()
		return
	}
	t.press(in)
	if t.game.Screen != Screen(t) {
		return
	}
	t.game.autoAttack(&t.Hero, &t.Dummy)
	before := t.Hero.Last.Age
	t.Hero.advance(dt, &t.Dummy)
	if l := t.Hero.Last; l.Reached() && l.Age < before+dt { // a new one
		t.countHit()
	}
	t.standUp()
	if t.Dummy.Bar.Move == nil && t.Dummy.Interrupted == 0 {
		if t.wait -= dt; t.wait <= 0 {
			t.Dummy.press(0, &t.Hero)
			t.wait = dummyPause
		}
	}
	t.Dummy.advance(dt, &t.Hero)
	t.standUp()
	t.layout()
}

// countHit saves only now and then, because a hit is no reason to write a file.
func (t *Training) countHit() {
	p := &t.game.Profile
	if p.DummyHits++; p.DummyHits%hitsPerSave == 0 {
		t.game.save()
	}
}

// standUp lets nobody lie on the ground: the dummy keeps its statuses, the hero
// catches its breath.
func (t *Training) standUp() {
	if !t.Dummy.Alive() {
		t.Dummy.HP = t.Dummy.MaxHP
	}
	if !t.Hero.Alive() {
		t.Hero.HP, t.Hero.wasLow = t.Hero.MaxHP/2, false
	}
}
