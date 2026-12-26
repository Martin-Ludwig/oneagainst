package core

import (
	"testing"
	"time"
)

// A line runs letter by letter. The first press shows the rest, the next one goes on.
func TestALineRuns(t *testing.T) {
	const line = "Tau: Soup, and then bed. Good night."
	if n, all := Heard(line, 0); n != 0 || all {
		t.Errorf("%d letters at once", n)
	}
	if n, _ := Heard(line, perLetter); n != 1 {
		t.Errorf("%d letters after the first moment", n)
	}
	age := time.Duration(0)
	if !rush(line, &age) || rush(line, &age) {
		t.Error("one press does not show the rest")
	}
	if n, all := Heard(line, age); n != len("Soup, and then bed. Good night.") || !all {
		t.Errorf("%d letters in the end", n)
	}
	if n, all := Heard("", 0); n != 0 || !all {
		t.Error("nothing to say takes time")
	}
}

func TestEveryPressAnswersInAScene(t *testing.T) {
	g := NewGame(Options{})
	past := false
	g.showStory([]Slide{{Key: "a", Lines: []string{"One line.", "Another one."}, Button: "Go"}}, func() { past = true })
	s := g.Screen.(*Story)
	wait(g, slideAfter+frame)
	press := func() { g.Update(Input{Confirm: true}, 0) }
	if _, all := Heard(s.Saying(), s.Spoken); all {
		s.Spoken = 0
	}
	if press(); s.Line != 0 {
		t.Error("the first press goes on already")
	}
	if press(); s.Line != 1 || s.Asking() {
		t.Error("the second press does not go on")
	}
	if press(); !s.Asking() || s.Buttons[0].Label != "Go" || past {
		t.Error("the button does not come with the last line")
	}
	if press(); !past {
		t.Error("the button does nothing")
	}
}

func TestATalkEnds(t *testing.T) {
	over := 0
	var c Talk
	begin := func() { c.say([]string{"Miller: Good day to you.", "Miller: Mind the mill."}, func() { over++ }) }
	begin()
	c.listen(Input{Confirm: true}, frame) // too early
	c.listen(Input{}, slideAfter)
	for range 4 { // the rest of a line and the next one, twice
		if !c.Speaking() {
			t.Fatal("it is over too early")
		}
		if c.listen(Input{Confirm: true}, frame); c.Speaking() {
			c.listen(Input{}, slideAfter)
		}
	}
	if c.Speaking() || over != 1 {
		t.Errorf("over %d times", over)
	}
	begin()
	c.listen(Input{}, slideAfter+frame)
	if c.listen(Input{Back: true}, frame); c.Speaking() || over != 2 {
		t.Error("B does not end it")
	}
}
