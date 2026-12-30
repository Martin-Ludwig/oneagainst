package core

import (
	"slices"
	"testing"
	"time"
)

// onTheBench is the slide on which only silence helps.
func onTheBench(t *testing.T) (*Game, *Story, *bool) {
	t.Helper()
	g, over := NewGame(Options{Store: &memStore{}}), new(bool)
	i := slices.IndexFunc(chairSayNothing.Slides, func(s Slide) bool { return s.Leave > 0 })
	g.showStory(chairSayNothing.Slides[i:i+1], func() { *over = true })
	return g, g.Screen.(*Story), over
}

func sit(g *Game, d time.Duration) {
	for ; d > 0; d -= frame {
		g.Update(Input{}, frame)
	}
}

func TestSilenceBringsHimBack(t *testing.T) {
	g, _, over := onTheBench(t)
	g.Update(Input{Back: true}, frame)
	if sit(g, benchQuiet-time.Second); *over {
		t.Fatal("it went on too early")
	}
	if sit(g, 2*time.Second); !*over {
		t.Error("nobody has called him, and still he does not sit down")
	}
}

func TestCallingHimDrivesHimBack(t *testing.T) {
	g, s, over := onTheBench(t)
	for n := range callsMost {
		sit(g, 5*time.Second)
		if len(s.Buttons) != 1 {
			t.Fatalf("no button after %d calls", n)
		}
		g.Update(Input{Confirm: true}, frame)
		if s.Picture() != "chair_steps_back" || len(s.Buttons) != 0 {
			t.Fatal("he does not step back")
		}
	}
	if sit(g, 9*time.Second); len(s.Buttons) != 0 || *over {
		t.Error("he can be called a fourth time, or the silence was too short")
	}
	if sit(g, 2*time.Second); !*over {
		t.Error("the player is stuck")
	}
}

func TestTheDentsAreCounted(t *testing.T) {
	p := &Profile{Boosters: 1204}
	if got := p.told(Slide{Key: dentsKey}).Lines[0]; got != "Ship: I have 1204 small dents beside my hatch. I took them for hail." {
		t.Error(got)
	}
	p.Boosters = dentsFew - 1
	if got := p.told(Slide{Key: dentsKey}).Lines[0]; got != textFewDents {
		t.Error(got)
	}
}

func TestSilenceIsOnlyAPicture(t *testing.T) {
	r := tenFights("whitepage")
	if r.Hush() != NoNames || r.Twist.Text != textWatchHands || !r.game.Profile.has(quietSeen) {
		t.Errorf("hush %d, said %q", r.Hush(), r.Twist.Text)
	}
	r = tenFights("windows")
	if r.Hush() != NoNumbers {
		t.Error("there are numbers at the windows")
	}
	if r.Enemy.Boss = true; r.Hush() != NoHealth {
		t.Error("the reflection shows its HP")
	}
	g := r.game
	g.showOptions()
	tap(t, g, TextShowEverything+": off")
	if !g.Profile.ShowAll || r.Hush() != NotHushed {
		t.Error("the option does nothing")
	}
}

func TestNotesInTheTins(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	for n := range len(tinNotes) + 1 {
		g.Profile.Loot, g.Profile.Pack = "neon", g.fillPack("neon")
		g.openPack(func() {})
		p := g.Screen.(*Pack)
		p.open()
		p.Age = p.Plan.End
		p.layout()
		has := slices.ContainsFunc(p.Buttons, func(b Button) bool { return b.Label == TextNote })
		if n == 0 && has {
			t.Fatal("there is a note before the end")
		}
		g.Profile.Seen = append(g.Profile.Seen, openAgain)
		p.layout()
		if tap(t, g, TextNote); p.Note != tinNotes[n%len(tinNotes)] {
			t.Errorf("tin %d has the note %q", n, p.Note)
		}
	}
}

func TestALockedSkill(t *testing.T) {
	r := tenFights(Areas[0].ID)
	i := r.Hero.chain("basic_heavy")
	r.Hero.Energy = MaxEnergy
	r.Hero.press(i, &r.Enemy.Fighter)
	r.Hero.Chains[i].Shut = 2 * time.Second
	if m := r.Hero.Bar.Move; m == nil || r.Hero.CanPress(i) {
		t.Error("the lock stopped what was loading, or it does not lock")
	}
	r.Hero.recover(2 * time.Second)
	if r.Hero.Chains[i].Shut != 0 {
		t.Error("the lock stays")
	}
}
