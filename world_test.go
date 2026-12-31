package main

import (
	"slices"
	"strings"
	"testing"

	"oneagainst/core"
)

// A figure that is missing in the atlas would stop the game at the first fight.
func TestEveryAreaIsPainted(t *testing.T) {
	places := slices.Clone(core.Areas)
	for _, w := range core.Worlds {
		if w.Finale.Set != nil { // some come later
			places = append(places, w.Finale)
		}
	}
	for _, r := range core.Raids {
		places = append(places, r.Area)
		for _, f := range r.Folk {
			if _, ok := folkRows[f.Key]; !ok {
				t.Errorf("%s: no picture of %s", r.Name, f.Name)
			}
		}
	}
	for _, a := range places {
		s, ok := sceneries[a.Place]
		if !ok {
			t.Errorf("%s has no scenery", a.Place)
		}
		for _, e := range peopleOf(a.Set) {
			l, ok := looks[e.Name]
			if !ok || atlas[l.figure]["idle"] == nil || atlas[l.figure]["slash"] == nil {
				t.Errorf("%s: %s has no figure", a.Place, e.Name)
			}
		}
		for _, name := range picturesOf(a.Set) {
			if !have(name) {
				t.Errorf("%s: no picture %s", a.Place, name)
			}
		}
		if props[s.flower][0].W == 0 || s.tufts != "" && props[s.tufts][0].W == 0 {
			t.Errorf("%s: no %s or %s among the props", a.Place, s.flower, s.tufts)
		}
	}
}

// peopleOf are all who can be met in an area.
func peopleOf(set *core.Set) []core.EnemyKind {
	all := append([]core.EnemyKind{set.Boss}, set.Enemies...)
	for _, n := range core.NightsOf(set) {
		all = append(append(all, n.Champion), n.Foes...)
	}
	return all
}

// Without one of these the browser version would never start.
func TestStartPictures(t *testing.T) {
	for _, name := range startPictures {
		if !have(name) {
			t.Errorf("no picture %s", name)
		}
	}
}

// What the two wear comes from the scenes the player has seen.
func TestOutfitsHavePictures(t *testing.T) {
	var p core.Profile
	for scene, want := range map[string]string{"": "hero", "tipped": "hero_brush", "case": "partner_court", "sewing": "partner_plain", "verdict": "hero_brush", "depot": "hero_patch", "feast": "hero_sewn", "tucked": "hero_dusk", "steps": "hero_daybreak",
		"august": "hero_spade", "glass": "hero_knit", "low": "hero_low", "bench": "hero_splinter", "chairs": "hero_salt", "tastes_of_plate": "hero_course"} {
		if p.Seen = []string{"dusk", scene}; scene == "" {
			p.Seen = nil
		}
		got, hers := p.Outfits()
		if strings.HasPrefix(want, "partner") {
			got = hers
		}
		if got != want || !have(got, got+"_light") || atlas[got]["idle"] == nil {
			t.Errorf("after %q the outfit is %s, want %s", scene, got, want)
		}
	}
}

// Every word of the village fits in its place and has all its letters.
func TestVillageTextsFit(t *testing.T) {
	fits := func(s string, z, width float32, rows int) {
		t.Helper()
		if n := len(lines(s, z, width)); n > rows {
			t.Errorf("%q needs %d lines", s, n)
		}
		for _, r := range s {
			if _, ok := faces[0].letters[r]; !ok && r != ' ' {
				t.Errorf("%q: there is no %q", s, r)
			}
		}
	}
	quests := slices.Clone(core.Quests)
	for _, tale := range core.Tales {
		quests = append(quests, tale...)
	}
	for _, w := range core.Worlds {
		quests = append(quests, w.Host...)
	}
	for _, q := range core.Quests { // those that fit anywhere, with every place
		for _, a := range core.Areas {
			if e := (core.Errand{Key: q.Key, Area: a.ID}); q.Area == "" {
				quests = append(quests, *e.Quest())
			}
		}
	}
	for _, q := range quests { // a long one may be a bit smaller
		if z := fitting(q.Who+": "+q.Line, 2, cardWide); z < 1.5 {
			t.Errorf("%q would be in size %.2f", q.Line, z)
		}
		if z := fitting(q.Text, 3, titleRoom(&q)); z < 2.2 {
			t.Errorf("%q would be in size %.2f", q.Text, z)
		}
		fits(q.Who+": "+q.Line+q.Text, 1, 2000, 1) // every letter is there
	}
	for _, w := range core.Worlds {
		for _, s := range w.Spots {
			if len(s.Lines) > 0 {
				fits(s.Lines[0], 2, 600, 2) // it stays above the people
			}
			for _, n := range s.News {
				fits(n.Lines[0], 2, 600, 2)
			}
		}
	}
	for _, a := range core.Places() {
		if w := textWidth(a.Won, 5); w > 600 {
			t.Errorf("%q is %.0f px wide", a.Won, w)
		}
	}
	for _, g := range core.Gems {
		fits(g.Talk, 2, 420, 1)
	}
	for _, i := range core.Improvements {
		fits(i.Talk, 2, 420, 1)
	}
}

// Whoever has a shield raises it before a blow, whoever has a pistol aims it, see
// actor.hers and actor.shoots.
func TestPosesComeInPairs(t *testing.T) {
	for name, anims := range atlas {
		for pose, before := range map[string]string{"guard": "shield", "shoot": "aim"} {
			if (anims[pose] != nil) != (anims[before] != nil) {
				t.Errorf("%s has only one of %s and %s", name, before, pose)
			}
		}
	}
}
