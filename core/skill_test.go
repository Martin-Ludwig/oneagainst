package core

import (
	"strings"
	"testing"
	"time"
)

// Every skill of the game has to follow the rules. loadSkills checks them, a
// broken file would already have stopped the game.
func TestSkillsAreComplete(t *testing.T) {
	if len(Sets) < 39 || len(Skills) < 229 { // only to see that none gets lost
		t.Errorf("%d sets and %d skills, want at least 39 and 229", len(Sets), len(Skills))
	}
	ids := map[string]bool{}
	for _, s := range Skills {
		if ids[s.ID] {
			t.Errorf("%s is there twice", s.ID)
		}
		ids[s.ID] = true
		if s.Name == "" || s.Text == "" || len(s.Color) != 7 || len(s.Spark) != 7 {
			t.Errorf("%s lacks a name, a text or a color", s.ID)
		}
		for i := range s.Stages {
			if m := &s.Stages[i]; m.Skill != s || m.Stage != i || m.Name == "" {
				t.Errorf("%s: stage %d is not linked", s.ID, i)
			}
		}
	}
	for _, w := range Worlds { // each brings something for all four slots, its areas share that
		kinds := map[string]int{}
		for _, a := range w.Areas {
			n := 0
			for _, s := range Skills {
				if s.Set == a.ID {
					kinds[s.Slot]++
					n++
				}
			}
			if n < 4 && !a.Duel {
				t.Errorf("%s has only %d skills", a.ID, n)
			}
		}
		if kinds[Auto] == 0 || kinds[Heal] == 0 || kinds[Free] < 2 {
			t.Errorf("%s: %v do not fill four slots", w.ID, kinds)
		}
	}
}

func TestEnemiesFightWithRealSkills(t *testing.T) {
	for _, set := range Sets {
		for _, k := range append(set.Enemies[:len(set.Enemies):len(set.Enemies)], set.Boss) {
			if k.HP <= 0 || k.Power <= 0 || k.Pause <= 0 || len(k.Skills)+len(k.own) == 0 || len(k.Skills) > 4 {
				t.Errorf("%s has strange numbers", k.ID)
				continue
			}
			for i, id := range k.Skills {
				s := SkillByID(id)
				if s == nil {
					t.Errorf("%s: no skill %q", k.ID, id)
				} else if (i == 0) != (s.Slot == Auto) || s.Set != set.ID && s.Set != "basic" {
					t.Errorf("%s: %s does not belong there", k.ID, id)
				}
			}
		}
	}
	if len(allAreas) != len(Sets) {
		t.Errorf("%d areas for %d sets", len(allAreas), len(Sets))
	}
}

func TestBrokenSkillsAreRefused(t *testing.T) {
	const good = `{"sets": [{"id": "x"}], "skills": [{"id": "x_a", "set": "x", "slot": "free",
		"stages": [{"chargeMs": 500, "effects": [{"do": "damage", "amount": 5}]}]}]}`
	if _, _, err := loadSkills([]byte(good)); err != nil {
		t.Fatal(err)
	}
	for _, tt := range []struct{ name, old, new string }{
		{"unknown field", `"amount"`, `"mount"`},
		{"unknown effect", `"damage"`, `"dance"`},
		{"unknown slot", `"free"`, `"fifth"`},
		{"unknown set", `"set": "x"`, `"set": "y"`},
		{"unknown status", `"do": "damage"`, `"do": "apply", "to": "foe", "status": "sleepy"`},
		{"debuff on oneself", `"do": "damage"`, `"do": "apply", "to": "self", "status": "burn"`},
		{"heal slot without healing", `"free"`, `"heal"`},
		{"instant without cooldown", `500`, `0`},
		{"unknown condition", `"effects"`, `"bonus": [{"if": {"is": "sunny"}, "effects": [{"do": "interrupt"}]}], "effects"`},
		{"modify in a move", `"damage"`, `"modify"`},
		{"unknown trigger", `"slot"`, `"passive": {"trigger": "full_moon", "effects": [{"do": "interrupt"}]}, "slot"`},
	} {
		if _, _, err := loadSkills([]byte(strings.Replace(good, tt.old, tt.new, 1))); err == nil {
			t.Errorf("%s was accepted", tt.name)
		}
	}
}

// moves returns a skill whose stages do the given effects, one each.
func moves(effects ...Effect) *Skill {
	s := &Skill{Slot: Free}
	for _, e := range effects {
		s.Stages = append(s.Stages, Move{Name: "Test", Time: 500 * time.Millisecond, Effects: []Effect{e}})
	}
	s.link()
	return s
}

func give(s Status, amount int) Effect {
	to := byFoe
	if s.Buff() {
		to = bySelf
	}
	return Effect{Do: doApply, Status: s, Amount: amount, To: to}
}

func hit(amount int) Effect { return Effect{Do: doDamage, Amount: amount} }

// with adds a skill to a fighter and returns its number.
func (f *Fighter) with(s *Skill) int {
	f.Chains = append(f.Chains, Chain{Skill: s})
	return len(f.Chains) - 1
}

func TestComboModes(t *testing.T) {
	stagesOf := func(s *Skill, uses int) (stages []int) {
		hero, foe := duel(0)
		i := hero.with(s)
		for range uses {
			stages = append(stages, hero.Chains[i].Stage)
			hero.land(i, foe, false)
			if hero.Chains[i].Cooldown > 0 {
				stages = append(stages, -1)
			}
		}
		return stages
	}
	three := func() *Skill { return moves(hit(1), hit(1), hit(1)) }
	hold := three()
	hold.Hold = true
	slow := three()
	slow.Cooldown = time.Second
	one := moves(hit(1))
	for _, tt := range []struct {
		name  string
		skill *Skill
		want  []int
	}{
		{"loop", three(), []int{0, 1, 2, 0, 1}},
		{"hold", hold, []int{0, 1, 2, 2, 2}},
		{"one stage", one, []int{0, 0, 0, 0, 0}},
		{"cooldown after the last stage", slow, []int{0, 1, 2, -1}},
	} {
		got := stagesOf(tt.skill, 5)
		for i, want := range tt.want {
			if got[i] != want {
				t.Errorf("%s: stages %v, want %v", tt.name, got, tt.want)
				break
			}
		}
	}
}

func TestHeldComboRunsOut(t *testing.T) {
	hero, foe := duel(0)
	s := moves(hit(1), hit(1))
	s.Hold = true
	i := hero.with(s)
	for range 3 {
		hero.land(i, foe, false)
	}
	pass(hero, foe, chainWindow)
	if hero.Chains[i].Stage != 0 {
		t.Error("the last stage should not be held for ever")
	}
}

func TestCooldownStartsWhenTheComboRunsOut(t *testing.T) {
	hero, foe := duel(5)
	s := moves(hit(1), hit(1))
	s.Cooldown = 9 * time.Second
	i := hero.with(s)
	use(hero, foe, i)
	if hero.Chains[i].Cooldown != 0 {
		t.Fatal("cooldown in the middle of the combo")
	}
	pass(hero, foe, chainWindow)
	if c := hero.Chains[i]; c.Stage != 0 || c.Cooldown != c.Skill.Cooldown {
		t.Errorf("stage %d, cooldown %v; want 0 and %v", c.Stage, c.Cooldown, c.Skill.Cooldown)
	}
	if hero.CanPress(i) {
		t.Error("the skill can be used on cooldown")
	}
	hero.press(i, foe)
	if hero.Bar.Move != nil || hero.Chains[i].Refused == 0 {
		t.Error("the press on cooldown was not refused")
	}
}
