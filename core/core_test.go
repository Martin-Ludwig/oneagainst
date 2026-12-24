package core

import "testing"

func tap(x, y int32) Input {
	return Input{Tap: &Point{x, y}}
}

func TestMenuTapStartsBattle(t *testing.T) {
	g := NewGame(Options{})
	g.Update(tap(320, 240))
	if _, ok := g.Screen.(*Battle); !ok {
		t.Fatalf("screen = %T, want *Battle", g.Screen)
	}
}

func TestTapOutsideButtonsDoesNothing(t *testing.T) {
	g := NewGame(Options{})
	g.Update(tap(5, 5))
	if _, ok := g.Screen.(*Menu); !ok {
		t.Fatalf("screen = %T, want *Menu", g.Screen)
	}
}

func TestQuitOnlyWhereSupported(t *testing.T) {
	if n := len(NewGame(Options{}).Screen.(*Menu).Buttons); n != 1 {
		t.Errorf("buttons without quit = %d, want 1", n)
	}
	g := NewGame(Options{CanQuit: true})
	g.Update(Input{Next: true})
	g.Update(Input{Confirm: true})
	if !g.Done() {
		t.Error("Done() = false after choosing Quit")
	}
}

func TestBackLeavesBattle(t *testing.T) {
	g := NewGame(Options{})
	g.Update(Input{Confirm: true})
	g.Update(Input{Back: true})
	if _, ok := g.Screen.(*Menu); !ok {
		t.Fatalf("screen = %T, want *Menu", g.Screen)
	}
}

func TestFightUntilWon(t *testing.T) {
	g := NewGame(Options{})
	g.Update(Input{Confirm: true})
	b := g.Screen.(*Battle)
	for range 100 {
		if b.Over() {
			break
		}
		g.Update(Input{Confirm: true})
	}
	// 6 hits kill the slime; it hits back only 5 times.
	if b.Enemy.HP != 0 || b.Hero.HP != 90 {
		t.Fatalf("enemy HP = %d, hero HP = %d, want 0 and 90", b.Enemy.HP, b.Hero.HP)
	}
	g.Update(Input{Confirm: true})
	if _, ok := g.Screen.(*Menu); !ok {
		t.Fatalf("screen = %T, want *Menu", g.Screen)
	}
}
