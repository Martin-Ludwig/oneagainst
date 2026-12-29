package main

import (
	"testing"
	"time"

	"oneagainst/core"
)

func TestPassages(t *testing.T) {
	home, far := &core.Worlds[0], &core.Worlds[1]
	chart := &core.Chart{Region: &core.Regions[0]}
	for i := range chart.Region.Sites[:2] {
		chart.Sites = append(chart.Sites, &chart.Region.Sites[i])
	}
	town, options := &core.Menu{Kind: core.Town}, &core.Menu{Kind: core.OptionList}
	run, story := &core.Run{}, &core.Story{}
	on := func(s core.Screen) stop { return stop{screen: s} }
	for _, c := range []struct {
		name  string
		a, b  stop
		blind bool
		begun *core.Run
		want  passageKind
	}{
		{name: "the start of the game", b: on(town), want: noPassage},
		{name: "a menu that is built anew", a: on(town), b: on(&core.Menu{Kind: core.Town}), want: noPassage},
		{name: "another menu", a: on(town), b: on(options), want: fades},
		{name: "the same map", a: on(&core.Map{World: home}), b: on(&core.Map{World: home}), want: noPassage},
		{name: "taking off", a: on(&core.Map{World: home}), b: on(chart), want: departs},
		{name: "landing", a: on(chart), b: on(&core.Map{World: far}), want: lands},
		{name: "landing for the first time", a: on(chart), b: on(story), want: lands},
		{name: "a fight", a: on(town), b: on(run), want: cuts},
		{name: "a fight without its pictures", a: on(town), b: stop{run, true}, want: fades},
		{name: "its pictures are there", a: stop{run, true}, b: on(run), want: cuts},
		{name: "back to a fight", a: on(story), b: on(run), begun: run, want: fades},
		{name: "nobody pressed anything", a: on(run), b: on(story), blind: true, want: brightens},
	} {
		if got, _ := between(c.a, c.b, !c.blind, c.begun); got != c.want {
			t.Errorf("%s: passage %d, want %d", c.name, got, c.want)
		}
	}
	for kind, lasts := range passageTimes {
		if lasts >= 500*time.Millisecond || lasts == 0 && kind != int(noPassage) {
			t.Errorf("passage %d takes %v, want less than half a second", kind, lasts)
		}
	}
}

func TestFightIsPaintedOnce(t *testing.T) {
	press := core.Input{Confirm: true}
	if mayLead(press, &core.Run{}) {
		t.Error("a press in a fight paints it twice")
	}
	if !mayLead(press, &core.Run{Outcome: core.Won}) || !mayLead(press, &core.Run{Paused: true}) {
		t.Error("the way out of a fight has no picture to fade")
	}
	if mayLead(core.Input{Held: core.Pad{Left: true}, Left: true}, &core.Map{}) {
		t.Error("walking paints the map twice")
	}
}
