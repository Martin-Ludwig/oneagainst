package core

import "testing"

// The two talk once in a trip, neither before the player knows their lists nor in the later
// worlds nor while they are cross with each other.
func TestTheyTalkOnceInATrip(t *testing.T) {
	for name, c := range map[string]struct {
		seen []string
		area string
		want string
	}{
		"alone":        {nil, "basic", chatsAlone[0][0]},
		"no lists yet": {[]string{ending.Key}, "shadow", ""},
		"together":     {[]string{ending.Key, twoLists.Key}, "forest", chatsTogether[0][0]},
		"cross":        {[]string{ending.Key, twoLists.Key, quarrel.Key}, "frost", ""},
		"later world":  {[]string{ending.Key, twoLists.Key}, "square", ""},
	} {
		g := NewGame(Options{})
		g.Profile.Seen = c.seen
		a := areaByID(c.area)
		r := &Run{game: g, Area: a}
		for r.Stage = 1; r.Stage < a.Stages; r.Stage++ {
			before := r.Twist.Text
			if r.chat(); r.Twist.Text != before && r.Stage != chatAt {
				t.Errorf("%s: they talk in fight %d", name, r.Stage)
			}
		}
		if r.Twist.Text != c.want {
			t.Errorf("%s: %q, want %q", name, r.Twist.Text, c.want)
		}
	}
}

// What Tau said yes to is on board later, and only that.
func TestWhatTauPromisedArrives(t *testing.T) {
	for _, label := range twoLists.Slides[0].Choices {
		var p Profile
		p.Seen, p.Answers = []string{ending.Key, twoLists.Key}, []string{answer(saidYesKey, label)}
		n := 0
		for _, key := range []string{"act3_piano", "act3_goat", "act3_cake"} {
			for i := range evenings {
				if l := &evenings[i]; l.Key == key && l.When(&p) {
					n++
				}
			}
		}
		if n != 1 {
			t.Errorf("%s: %d evenings", label, n)
		}
	}
}
