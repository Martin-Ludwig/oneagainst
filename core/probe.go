package core

import (
	"fmt"
	"slices"
	"strconv"
	"strings"
	"time"
)

// This file helps to look at the game and to test it, no player ever gets here: a build
// with the tag probe jumps right to a scene, a map or a fight, see probe_js.go and
// art/shots/probe.js.

// upTo is a player who has done everything that does not come after an area, and stands
// in front of it.
func upTo(area string) Profile {
	later := []string{area}
	is := func(id string) bool { return id != "" && slices.Contains(later, id) }
	for n := 0; n != len(later); {
		n = len(later)
		for i := range Worlds {
			w := &Worlds[i]
			for _, a := range w.places() {
				if !is(a.ID) && (is(a.After) || is(w.After) && sequelTo(a.ID) == nil || w.ends(a.ID) && slices.ContainsFunc(w.first(), func(b Area) bool { return is(b.ID) })) {
					later = append(later, a.ID)
				}
			}
			if !is(w.ID) && slices.ContainsFunc(w.first(), func(a Area) bool { return is(a.ID) }) {
				later = append(later, w.ID)
			}
		}
	}
	p := newProfile()
	p.Rank, p.Supplies, p.Gold, p.Scrap, p.Loadout = 999, 99, 9999, 99, defaultLoadout
	p.Heard = append(p.Heard, villageKey)
	see := func(scenes ...Scene) {
		for _, s := range scenes {
			if s.Key != "" {
				p.first(s.Key)
			}
		}
	}
	see(unmasking, partners)
	for _, key := range []string{prologueKey, forkKey, moodsKey, twiceKey, floorsKey, entryKey, banisterKey, parryKey, bumpKey, owedKey} {
		p.first(key)
	}
	for i := range Worlds {
		w := &Worlds[i]
		if !is(w.After) || w.After == "" {
			see(w.Arrival)
		}
		if !is(w.ID) && !slices.ContainsFunc(w.places(), func(a Area) bool { return w.ends(a.ID) && is(a.ID) }) {
			see(w.Meeting, w.Ending)
		}
		for _, a := range w.places() {
			if !is(a.ID) {
				p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
				p.Trips[a.ID] = 3
				for _, key := range []string{wordsKey(a), hailsKey(a), forkKey + "/" + a.ID} {
					p.first(key)
				}
				see(a.Opening, a.Midway.Scene)
			}
		}
		for _, q := range w.Host {
			if !is(q.Area) {
				p.Told = append(p.Told, q.Key)
			}
		}
	}
	for i := range sequels {
		if s := &sequels[i]; !is(s.Area) {
			see(s.Scene, s.Home)
		} else if s.Area == area {
			see(s.Scene)
		}
	}
	for _, s := range caseVisits {
		if !is(s.After) {
			see(s)
		}
	}
	see(p.visits()...)
	for i := range homeSteps {
		see(homeSteps[i].Scene(&p))
	}
	for _, a := range additions {
		if p.has(a.In) {
			see(a.Scene)
		}
	}
	return p
}

// Shots names everything to look at in an act: id is its new world or, for an act that
// leads back, its area.
func Shots(id string) []string {
	var all []string
	scene := func(s Scene) {
		for i := range s.Slides {
			all = append(all, fmt.Sprintf("scene/%s/%d", s.Key, i))
		}
		if s.Fight != nil {
			for _, at := range []int{0, 3, 5, 9, 14, 16} { // seconds
				all = append(all, fmt.Sprintf("fight/%s/%d", s.Key, at))
			}
		}
	}
	act := acts[slices.IndexFunc(acts, func(a Act) bool {
		return a.World.ID == id || a.Sequel != nil && a.Sequel.Area == id
	})]
	areas := act.Areas
	all = append(all, "chart/"+id)
	if act.Sequel != nil {
		scene(act.Sequel.Scene)
	} else {
		areas = act.World.places()
		scene(act.World.Arrival)
	}
	for _, a := range areas {
		all = append(all, "map/"+a.ID)
		scene(a.Opening)
		if a.Hails != nil {
			all = append(all, "hails/"+a.ID)
		}
		for i := range a.Foes() {
			all = append(all, fmt.Sprintf("foe/%s/%d", a.ID, i))
		}
		if len(a.Forks.Before) > 0 {
			all = append(all, "fork/"+a.ID, "hard/"+a.ID)
		}
		scene(a.Midway.Scene)
		for i := range nights[a.ID] {
			all = append(all, fmt.Sprintf("night/%s/%d", a.ID, i))
		}
		if act.World.ends(a.ID) {
			scene(act.World.Meeting)
		}
		all = append(all, "words/"+a.ID)
		for _, at := range []string{"100/2", "100/5", "100/9", "60/3", "45/3", "45/7", "30/5", "15/4"} { // HP in percent, and seconds
			all = append(all, "boss/"+a.ID+"/"+at)
		}
		all = append(all, "beaten/"+a.ID)
		for _, s := range act.Visits {
			if s.After == a.ID {
				scene(s)
			}
		}
	}
	if slices.ContainsFunc(act.Guide, func(l lesser) bool { return l.Key == guideMouldAfter }) {
		all = append(all, "mould/0", "mould/1", "mould/2", "mould/3", "mould/4")
	}
	if len(act.Smalls) > 0 {
		all = append(all, "pocket/0", "pocket/1")
	}
	if slices.ContainsFunc(act.Guide, func(l lesser) bool { return l.Key == guideUpgradeAfter }) {
		for i := range 11 {
			all = append(all, fmt.Sprintf("upgrade/%d", i))
		}
	}
	if slices.ContainsFunc(act.Visits, func(s Scene) bool { return s.Key == sparkSeen }) { // also with old bosses
		for _, a := range []string{areas[0].ID, "windows", "counting"} {
			all = append(all, "atonce/"+a+"/0", "atonce/"+a+"/1", "atonce/"+a+"/3", "atonce/"+a+"/8")
		}
		all = append(all, "atonce/"+areas[0].ID+"/12", "atonce/"+areas[0].ID+"/28")
	}
	if act.Sequel != nil {
		scene(act.Sequel.Home)
		if d := act.Sequel.Detour; d.When != nil {
			scene(d.scene(act.Sequel))
		}
	} else {
		scene(act.World.Ending)
		all = append(all, "table/"+id)
	}
	scene(act.Last.Scene)
	return append(all, "over/"+areas[len(areas)-1].ID)
}

// Shoot goes to one of the shots.
func (g *Game) Shoot(name string) {
	kind, rest, _ := strings.Cut(name, "/")
	words := strings.Split(rest, "/")
	number := func(i int) int {
		if i >= len(words) {
			return 0
		}
		n, _ := strconv.Atoi(words[i])
		return n
	}
	g.options.Store = nil
	switch kind {
	case "scene":
		for _, s := range append(everyScene(), detours()...) {
			if s.Key == words[0] {
				g.Profile = upTo(acts[len(acts)-1].first())
				story := g.Profile.told(s.Slides[number(1)])
				g.showStory([]Slide{story}, func() {})
			}
		}
		return
	case "fight": // that of a scene
		for _, s := range everyScene() {
			if s.Key == words[0] && s.Fight != nil {
				g.Profile = upTo(acts[len(acts)-1].first())
				g.hold(s, func() {})
				r := g.Screen.(*Run)
				r.Shake = Shake{}
				r.probe(time.Duration(number(1))*time.Second + time.Second/2)
			}
		}
		return
	case "chart", "table":
		w := worldOrArea(words[0])
		g.Profile = upTo(w.places()[0].ID)
		if kind == "table" {
			g.showStory([]Slide{{Key: w.Table}, w.Blanket}, func() {})
			return
		}
		g.showChart(w)
		return
	case "mould": // the equipment, the mould empty, a list, the mould full, and a fight with it
		g.Profile = upTo("")
		p, pair := &g.Profile, Mould{From: "wild_kick", Into: "basic_heavy"}
		for _, s := range Skills {
			if len(p.Skills) < 90 {
				p.Skills = append(p.Skills, s.ID)
			}
		}
		for _, s := range Skills {
			if p.springs(s) {
				pair.From = s.ID
			}
		}
		for _, id := range p.Loadout {
			if s := SkillByID(id); p.holds(s) && id != pair.From {
				pair.Into = id
			}
		}
		if number(0) > 2 {
			p.Mould = pair
		}
		switch number(0) {
		case 0:
			g.showEquipment(1, func() {})
		case 4:
			g.startRun(areaByID("cooling"))
			r := g.Screen.(*Run)
			r.Night, r.Shake, r.Hero.Safe = nil, Shake{}, true
			r.probe(6 * time.Second)
		default:
			g.showMould(func() {})
			if number(0) == 2 {
				g.Screen.(*Caster).choose(false)
			}
		}
		return
	case "pocket": // the equipment, and who can travel along
		g.Profile = upTo("")
		g.Profile.Heard = append(g.Profile.Heard, "hooks")
		if g.showEquipment(1, func() {}); number(0) > 0 {
			g.showPockets(func() {})
		}
		return
	case "dish": // the plate, the list, the first words, the plate with a dish, and the end of a run
		g.shootDish(number(0))
		return
	case "upgrade":
		g.shootUpgrade(number(0))
		return
	case "over":
		g.Profile = upTo("")
		g.showMap(words[0])
		return
	}
	a := areaByID(words[0])
	g.Profile = upTo(a.ID)
	if kind == "map" {
		g.showMap(a.ID)
		return
	}
	g.Profile.Seen = append(g.Profile.Seen, forkKey+"/"+a.ID)
	if kind != "hails" {
		g.Profile.Seen = append(g.Profile.Seen, hailsKey(a))
	}
	if kind != "words" {
		g.Profile.Seen = append(g.Profile.Seen, wordsKey(a))
	}
	if kind == "atonce" {
		g.Profile.Seen, g.Profile.Sparks = append(g.Profile.Seen, sparkSeen), onceSparks-4
	}
	g.Profile.Nights = map[string]int{a.ID: 0}
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Night, r.Shake = nil, Shake{}
	r.Hero.Safe = true
	r.Hero.Power /= 4 // the fight goes on for as long as somebody looks
	switch kind {
	case "foe":
		r.Stage, r.Road = 1, &Road{Foe: a.Foes()[number(1)]}
		r.nextStage()
		r.probe(3 * time.Second)
	case "fork":
		r.Stage = a.Forks.Before[0] - 1
		r.next()
		r.layout()
	case "hard":
		r.Stage, r.Road = 1, &Road{Foe: a.Enemies[0], Drifted: true}
		r.nextStage()
		r.probe(2 * time.Second)
	case "night":
		n := &nights[a.ID][number(1)]
		r.Night, r.Stage = n, a.Stages/2-1
		r.nextStage()
		r.probe(3 * time.Second)
	case "puddles": // what lies on the ground: everything, or poison and fire below the next foe
		r.Stage = 1
		r.nextStage()
		r.probe(time.Second / 2)
		for s := noStatus + 1; s < statusCount; s++ {
			if !s.Buff() && (number(1) == 0 || s == Poison || s == Burn) {
				r.Enemy.give(s, 3, &r.Hero)
				r.Hero.give(s, 1, &r.Hero)
			}
		}
		if number(1) == 2 {
			r.Enemy.HP = 1
			r.Hero.Power *= 4
			r.probe(2 * time.Second)
		}
	case "atonce": // the boss, first with some of the sparks and then for so many seconds with both at once
		r.Stage = a.Stages - 1
		r.nextStage()
		if number(1) == 0 {
			r.probe(time.Second / 2)
			return
		}
		r.probe(time.Second)
		g.Profile.Sparks = onceSparks
		r.Hero.bothAtOnce()
		r.probe(time.Duration(number(1))*time.Second - introShown)
	case "words", "boss", "beaten":
		r.Stage = a.Stages - 1
		r.nextStage()
		if kind == "boss" {
			for _, t := range r.Enemy.Tricks {
				if _, ok := t.(*OneMinute); ok && number(1) < 100 { // at first it heals whatever it loses
					r.probe(rushAlone + introShown)
				}
			}
			r.Enemy.HP = r.Enemy.MaxHP * number(1) / 100
			for _, t := range r.Enemy.Tricks {
				if j, ok := t.(*Jump); ok { // or it jumps back to all of its HP
					j.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
				}
			}
			r.probe(time.Duration(number(2)) * time.Second)
		}
		if kind == "beaten" { // how it goes down
			r.Hero.Power *= 4
			r.probe(2 * time.Second)
			for i := 0; r.Outcome == Fighting && i < 100; i++ {
				r.Enemy.HP = 1
				r.probe(time.Second / 2)
			}
		}
	}
}

// probe plays on for a while, with a skill every second.
func (r *Run) probe(d time.Duration) {
	const frame = time.Second / 60
	i := 0
	for t := time.Duration(0); t < d+introShown; t += frame {
		if t > introShown && t%time.Second < frame && r.fights() {
			for range r.Skills {
				if i++; !r.Buttons[i%r.Skills].Disabled {
					r.Buttons[i%r.Skills].Do()
					break
				}
			}
		}
		r.Update(Input{}, frame)
	}
}

// ends reports whether the finale of a world is fought there.
func (w *World) ends(area string) bool { return w.Finale.Set != nil && w.Finale.ID == area }

// first is the area where an act begins.
func (a *Act) first() string {
	if a.Sequel != nil {
		return a.Sequel.Area
	}
	return a.World.Areas[0].ID
}

func worldOrArea(id string) *World {
	if s := sequelTo(id); s != nil {
		return worldByID(s.World)
	}
	return worldByID(id)
}

// detours are the slides that only some players see at the end of an act. They are saved under
// the key of that end, so everyScene leaves them out.
func detours() (all []Scene) {
	for i := range sequels {
		if d := &sequels[i].Detour; d.When != nil {
			all = append(all, d.scene(&sequels[i]))
		}
	}
	return all
}

// everyScene are those of the acts.
func everyScene() []Scene {
	var all []Scene
	for _, a := range acts {
		w := &a.World
		all = append(all, w.Arrival, w.Meeting, w.Ending, a.Last.Scene)
		for _, area := range slices.Concat(w.places(), a.Areas) {
			all = append(all, area.Opening, area.Midway.Scene)
		}
		if a.Sequel != nil {
			all = append(all, a.Sequel.Scene, a.Sequel.Home)
		}
		all = append(all, a.Visits...)
	}
	for _, h := range behinds {
		all = append(all, h.Scene)
	}
	return all
}
