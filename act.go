package main

import (
	"maps"
	"reflect"
	"slices"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// actLook is how the places, foes and rules of an act look. It lives in a file of its own,
// which calls join in an init. Nothing else has to be registered for pictures.
type actLook struct {
	over    string  // the world whose map and planet change once its end was told, to map_<world>_1 and <world>_1
	life    mapLife // what moves on the map of that world
	places  map[string]scenery
	looks   map[string]look
	rings   map[string]float32
	figures map[string][]string                      // more figures of a boss: other forms, or what belongs to it
	onMap   map[string]func(h *hud, p *core.Profile) // what else changes on the map of a world
	steps   []mapStep                                // for a world on whose map several acts leave something
	planets []mapStep                                // the same for a planet on the star chart, world is its key
	icons   map[string]string                        // moves of bosses that look like a skill
	hangs   map[string]rl.Vector2                    // souvenirs on the wall of the galley, see souvenirsAt
}

// mapStep is what a map looks like after an area was won or a scene was told. The last step
// that has come counts, so an act adds its own at the end.
type mapStep struct{ world, after, picture string }

// mapSteps are brought into the order of the acts by join, whatever the files are called.
var mapSteps = []mapStep{{queue, "pass", "map_smooth_1"}}

// planetSteps are what a planet on the star chart looks like after a scene or an area.
var planetSteps []mapStep

// overWorlds are the worlds whose map changes once at the end.
var overWorlds = []string{waitingRoom, blotted, silent}

// onMaps are drawn on top of the map of a world.
var onMaps = map[string]func(h *hud, p *core.Profile){}

func (a actLook) join() {
	if a.over != "" {
		overWorlds, changingMaps = append(overWorlds, a.over), append(changingMaps, a.over)
		mapLives[a.over] = a.life
	}
	mapSteps = append(mapSteps, a.steps...)
	slices.SortStableFunc(mapSteps, func(a, b mapStep) int { return core.ActOf(a.after) - core.ActOf(b.after) })
	planetSteps = append(planetSteps, a.planets...)
	maps.Copy(sceneries, a.places)
	maps.Copy(onMaps, a.onMap)
	maps.Copy(looks, a.looks)
	maps.Copy(souvenirsAt, a.hangs)
	maps.Copy(rings, a.rings)
	maps.Copy(sameIcon, a.icons)
	maps.Copy(extras, a.figures)
}

// display is what the screen shows of a trick of core: the animation of the foe, the ending
// of its other figure, and what is drawn below the fighters and on top of the fight. peace
// means that nobody can lose HP, so nothing about HP and damage is shown.
type display struct {
	pose, form string
	far        string // the sky behind it, one of scenery.fars
	him, her   string // animations that Tau and Riva keep up meanwhile, like "sit"
	his, hers  string // the figures of Tau and Riva in other clothes as long as the rule says so
	draw       func(h *hud, view *scene)
	below      func(h *hud)
	costume    string // the picture that all four buttons show instead of their own
	peace      bool
	dark       bool    // nobody sees what the foe loads, nor how much HP it has
	push       float32 // how far the foe has been pushed from its place
	away       bool    // Riva is in the picture of the foe, she is missing at her place
	down       string  // the animation in which the foe goes down, draw is not asked any more by then
	firm       bool    // the pose stays, whether the foe strikes or is hurt, away does this too
	stays      bool    // the foe does not walk away at the end of a fight that nobody has won
	bare       bool    // no flowers either, the HP do not matter any more
}

// signs are the looks of the tricks by their type. Every trick has one, a test says which is
// missing. They are asked several times in every frame, so nothing searches here.
var signs = map[reflect.Type][]func(t core.Trick, r *core.Run) display{}

// show says how all tricks of one type look, in the init of the file that draws them.
func show[T core.Trick](of func(t T, r *core.Run) display) {
	kind := reflect.TypeFor[T]()
	signs[kind] = append(signs[kind], func(t core.Trick, r *core.Run) display { return of(t.(T), r) })
}

// looksOf is what a trick shows now, nothing if nobody has said how it looks.
func looksOf(t core.Trick, r *core.Run) (all []display) {
	for _, of := range signs[reflect.TypeOf(t)] {
		all = append(all, of(t, r))
	}
	return all
}

// signsOf are those of the running fight, that of the boss before that of the place.
func signsOf(r *core.Run) []display {
	var all []display
	for _, t := range r.Enemy.Tricks {
		all = append(all, looksOf(t, r)...)
	}
	if s, ok := peaceSign(r); ok {
		all = append(all, s)
	}
	return all
}

// under draws what lies behind the fighters.
func (h *hud) under(r *core.Run) {
	for _, s := range signsOf(r) {
		if s.below != nil {
			s.below(h)
		}
	}
}

// tricks draws what the rules of the fight show.
func (h *hud) tricks(r *core.Run, view *scene) {
	for _, s := range signsOf(r) {
		if s.draw != nil {
			s.draw(h, view)
		}
	}
	if n := r.Offered(); n < len(r.Buttons) && r.Skills == 0 && !r.Paused && !r.Fleeing() {
		for _, b := range r.Buttons[:n] {
			if b.Label != "" {
				h.deed(b)
			}
		}
	}
}
