package core

import "slices"

// Every finished area has a back door from the act on in which the heroes see a place from
// behind. A run through it begins with the boss and ends with whoever is the first one
// otherwise, and the heroes begin with all the strength of a whole run and lose one level
// after every fight. It pays like any other run, but no challenge counts.

// behindKey is the scene that opens the back doors.
const behindKey = "one_little_root"

// Hidden is what lies behind an area. One finds it after the first run from there.
type Hidden struct {
	Area string
	Scene
}

// HiddenIn is what lies behind an area, nil if that is nothing.
func HiddenIn(area string) *Hidden {
	if i := slices.IndexFunc(behinds, func(h Hidden) bool { return h.Area == area }); i >= 0 {
		return &behinds[i]
	}
	return nil
}

// BackDoor reports whether an area can be entered from behind.
func (p *Profile) BackDoor(a Area) bool {
	return p.has(behindKey) && !p.Astray() && !a.Duel && !a.Told && a.Stages > 1 && p.beaten(a.ID) && p.MayEnter(a)
}

// startBehind begins a run through the back door.
func (g *Game) startBehind(a Area) {
	p := &g.Profile
	p.Supplies -= a.Supplies
	p.Day.Spent += a.Supplies
	p.Trips[a.ID]++
	r := &Run{Area: a, Behind: true, Level: a.Stages, Hero: p.hero(p.Loadout), Shake: p.shake(), game: g}
	if r.Shake.Button {
		p.Counts[buttonsKey]++
	}
	g.save()
	r.Hero.MaxHP += (r.Level - 1) * heroHPPerLevel
	r.Hero.HP = r.Hero.MaxHP
	r.Hero.Power += (r.Level - 1) * heroPowerPerLevel
	r.eat()
	r.open()
}

// Depth is the stage that this fight has when one comes from the front. The foes are as
// strong as they are there.
func (r *Run) Depth() int {
	if r.Behind {
		return r.Area.Stages + 1 - r.Stage
	}
	return r.Stage
}

// levelDown takes back what a level has brought.
func (r *Run) levelDown() {
	if r.Level == 1 {
		return
	}
	r.Level--
	r.LevelUp = levelUpShown
	r.Hero.MaxHP -= heroHPPerLevel
	r.Hero.HP = min(r.Hero.HP, r.Hero.MaxHP)
	r.Hero.Power -= heroPowerPerLevel
}

// uncovered are the scenes of what the player has found behind the areas.
func (p *Profile) uncovered() []Scene {
	var scenes []Scene
	for _, h := range behinds {
		if p.has(throughKey(h.Area)) {
			scenes = append(scenes, h.Scene)
		}
	}
	return scenes
}

// throughKey says that a run through the back door of an area was won.
func throughKey(area string) string { return "behind/" + area }

// through remembers a victory from behind.
func (r *Run) through() {
	r.Hero.Deeds.count(backKey)
	if p, key := &r.game.Profile, throughKey(r.Area.ID); !p.has(key) {
		p.Seen = append(p.Seen, key)
	}
}
