package core

import (
	"fmt"
	"slices"
	"time"
)

// Parcel is what lies on a drifted road. Every run holds one of each, in any order.
type Parcel int

const (
	NoParcel    Parcel = iota
	Lunch              // a level, at once
	ScrapParcel        // scrap, if the run is won
	Tip                // a step for the scouts, if the run is won
)

// Name is what is written beside the picture of a parcel.
func (p Parcel) Name() string {
	switch p {
	case Lunch:
		return textLunch
	case ScrapParcel:
		return fmt.Sprintf(textScrapParcel, parcelScrap)
	case Tip:
		return textTip
	}
	return ""
}

// Forks say where the road through an area splits, and what the two ways look like.
type Forks struct {
	Before []int     // these fights
	Names  [2]string // of the usual road and of the harder one
	Line   string    // that is said at the first one
	Lines  []string  // or one for each of them, in every run
}

// Road is one way to go on, with the foe who waits there.
type Road struct {
	Foe     EnemyKind
	Drifted bool   // snow lies on it: the foe is stronger, and there is a parcel
	Parcel  Parcel // none on a cleared road
}

// points is what a road counts for those who ask for forks.
func (r *Road) points() int {
	if r.Drifted {
		return driftedPoints
	}
	return 1
}

// Fork is the choice between two roads. The time stands still until the player has
// taken one, and none is chosen in the beginning.
type Fork struct {
	Roads [2]Road // the cleared one and the drifted one
	Age   time.Duration
	First bool   // those of the area still have to be explained
	Line  string // what somebody says about it, maybe nothing
}

// roadless is what is selected as long as no road is: no button at all.
const roadless = 99

// forkKey is how it is saved that the player knows forks, and with the area behind it
// those of the area.
const forkKey = "fork"

// Forking reports whether the road splits now.
func (r *Run) Forking() bool { return r.Fork != nil }

// next leads to the next fight, or to a fork before it.
func (r *Run) next() {
	r.Road, r.Guard = nil, false
	if r.meets() {
		return
	}
	if r.called {
		r.callGuard()
		return
	}
	i := slices.Index(r.Area.Forks.Before, r.Stage+1)
	if i < 0 || r.Passes() || r.Behind {
		r.nextStage()
		return
	}
	if r.parcels == nil {
		r.parcels = []Parcel{Lunch, ScrapParcel, Tip}
		r.game.rng.Shuffle(len(r.parcels), func(a, b int) { r.parcels[a], r.parcels[b] = r.parcels[b], r.parcels[a] })
	}
	foes := r.Area.Foes()
	if r.Night != nil {
		foes = r.Night.Foes
	}
	cleared := r.another(foes)
	drifted := r.another(foes, cleared.Name)
	r.Fork = &Fork{
		Roads: [2]Road{{Foe: cleared}, {Foe: drifted.grown(driftedHP, driftedPower), Drifted: true, Parcel: r.parcels[i%len(r.parcels)]}},
		First: !r.game.Profile.has(forkKey + "/" + r.Area.ID),
	}
	switch forks := &r.Area.Forks; {
	case len(forks.Lines) > 0:
		r.Fork.Line = forks.Lines[i]
	case r.Fork.First:
		r.Fork.Line = forks.Line
	}
	if r.held = r.Selected; r.held >= r.Skills { // the corners
		r.held = 0
	}
	r.Selected = roadless
}

// take goes down one of the two roads.
func (r *Run) take(i int) {
	road, p := r.Fork.Roads[i], &r.game.Profile
	if r.Fork.First {
		if !p.has(forkKey) {
			p.Seen = append(p.Seen, forkKey)
		}
		p.Seen = append(p.Seen, forkKey+"/"+r.Area.ID)
	}
	if road.Drifted {
		r.drifts++
		p.Drifted++
	}
	r.Fork, r.Road = nil, &road
	r.Selected, r.fleeAsks = r.held, 0
	r.game.save()
	r.nextStage()
}

// passed is called when the foe on a road of a fork is beaten.
func (r *Run) passed() {
	if r.Road == nil {
		return
	}
	r.walked += r.Road.points()
	switch r.Road.Parcel {
	case NoParcel:
		return
	case Lunch:
		r.levelUp()
	default:
		r.carried = append(r.carried, r.Road.Parcel)
	}
	r.sayNext(r.Road.Parcel.Name())
}

// deliver pays out the parcels that wait for the victory.
func (r *Run) deliver() {
	for _, parcel := range r.carried {
		switch parcel {
		case ScrapParcel:
			r.game.Profile.Scrap += parcelScrap
			r.Scrap += parcelScrap
		case Tip:
			if r.Area.Scoutable() { // a full tin stays on the screen, even if the next one was begun
				r.Scouted = max(r.Scouted, r.game.scout(r.Area))
			}
		}
	}
	r.carried = nil
}

// forkButtons are the two halves of the screen.
func (r *Run) forkButtons() {
	early := r.Fork.Age < slideAfter
	r.Buttons, r.Skills = nil, len(r.Fork.Roads) // these are what the selection comes back to
	for i, label := range r.Area.Forks.Names {
		r.Buttons = append(r.Buttons, Button{
			Label: label, Area: Rect{8 + 320*int32(i), 84, 304, 296}, Disabled: early, Do: func() { r.take(i) },
		})
	}
}

// choose handles one frame at a fork.
func (r *Run) choose(in Input, dt time.Duration) {
	f := r.Fork
	switch {
	case in.Pause:
		r.togglePause()
	case in.Back:
		r.flee()
	case in.Left && f.Age >= slideAfter:
		r.Selected = 0
	case in.Right && f.Age >= slideAfter:
		r.Selected = 1
	case in.moved(), f.Age < slideAfter && in.Tap == nil:
	case in.Key != NoKey, in.Confirm && r.Selected == roadless:
		r.game.tell(textPickRoad)
	default:
		if r.press(in); r.Fork == f && !r.Paused && (f.Age < slideAfter || r.Selected >= r.Skills) { // a stray tap, or a corner
			r.Selected = roadless
		}
	}
	if r.game.Screen != Screen(r) {
		return
	}
	if r.Fork == f && !r.Paused {
		f.Age += dt
		r.fleeAsks = max(r.fleeAsks-dt, 0)
	}
	r.layout()
}
