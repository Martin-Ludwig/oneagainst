package core

import (
	"math/rand/v2"
	"testing"
	"time"
)

// walker goes through the whole game like somebody who presses A on every screen and does
// what the map and the aim say.
type walker struct {
	*bot
	g    *Game
	runs int
	now  *Run // the last one
}

// step is what the walker does on the screen that is there, once.
func (w *walker) step(t *testing.T) {
	g, p := w.g, &w.g.Profile
	onward := Input{Confirm: true}
	switch s := g.Screen.(type) {
	case *Run:
		if s != w.now {
			w.now, w.runs = s, w.runs+1
			w.bot = w.fresh(uint64(w.runs))
		}
		if s.Outcome == Fighting {
			g.Update(w.press(s), frame)
			return
		}
	case *Siege:
		s.decline()
		return
	case *Story:
		if s.Asking() && len(s.Slide().Looks) > 0 {
			s.Selected = len(s.Buttons) - 1 // past what there is to look at
		}
	case *BoxSearch:
		if !s.Found {
			s.Selected = s.right
		}
	case *Form:
		s.Selected = len(s.Buttons) - 1
	case *QuestBoard:
		if s.Rows[s.Selected].Done() {
			break
		}
		g.Update(Input{Back: true}, frame)
		return
	case *Neighbors:
		if s.Errand == nil || !s.Errand.Done() {
			g.Update(Input{Back: true}, frame)
			return
		}
	case *Menu:
		if s.Kind == Briefing {
			if next := p.next(WorldOf(s.Area)); next != nil && next.Key != s.Area.ID {
				t.Fatalf("after %d runs %s is offered once more, but the story goes on at %s", w.runs, s.Area.Place, next.Title())
			}
		}
		if s.Kind == Briefing && p.Supplies < s.Area.Supplies {
			p.Supplies = s.Area.Supplies // how gold comes in is measured in TestPace
			g.showBriefing(s.Area)
		}
	case *Map:
		if s.Next == nil {
			t.Fatalf("after %d runs nothing says where to go on in %s: %s, focus %s, here %s", w.runs, s.World.Name, p.Aim(), s.Spot().Title(), p.Here().Name)
		}
		s.Selected = s.index(s.Next.Key)
		s.focus(s.Selected)
		if b := s.Buttons[s.Action()]; b.Disabled {
			t.Fatalf("after %d runs the story goes on at %s, but %q is shut: %s", w.runs, s.Next.Title(), b.Label, b.Why)
		}
	}
	g.Update(onward, frame)
	wait(g, 200*time.Millisecond)
}

// From the title to the last end that there is, the map always says where it goes on, and no
// screen holds up somebody who only presses A.
func TestTheWholeStoryCanBePlayed(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.rng = rand.New(rand.NewPCG(1, 3))
	g.Open()
	b := bots[1]
	b.level, b.knows = Easy, true
	w := &walker{bot: &b, g: g}
	acts := closings()
	begin := 0
	for i, c := range acts {
		for n := 0; !g.Profile.past(c.last); n++ {
			if w.runs-begin > 40 || n > 400_000 {
				t.Fatalf("%s does not end, after %d runs the player is at %T", c.name, w.runs, g.Screen)
			}
			w.step(t)
		}
		t.Logf("%2d %-16s %2d runs", i+1, c.name, w.runs-begin)
		begin = w.runs
	}
}
