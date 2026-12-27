package core

import (
	"slices"
	"time"
)

// Helper stands beside the ring in the last world of the first saga. Only two may fight,
// but whoever wants to may stand there and help now and then.
//
// Every move of the hero that lands fills the sign of the helper, a perfect one twice as
// much. Once it is full the helper does the one thing that helpers of this kind are good
// at, without any button. Each of these powers was used against the hero before.
type Helper struct {
	Key  string // saved: never rename it
	Name string
	Deed string // what the help is called
	Text string // what it does
	Call string // what the helper says the first time
	Won  string // the area whose boss has to be beaten before, empty if there is none
	Lost string // what the helper says in the evening after a lost run, maybe nothing

	Views map[string]string // on the areas, by their ids: whether it is worth standing there

	// help does it. It returns false as long as there is nothing to do.
	help func(r *Run) bool
}

// Ring is who stands beside the ring during a run, and how full the sign is. It stays
// from one foe to the next.
type Ring struct {
	Team   []*Helper // the first one is next
	Points int
	Need   int
	Acts   int           // so often somebody helped
	Sold   int           // big moves among what was stopped by that
	Last   *Helper       // who helped last, nil if nobody has
	Since  time.Duration // then

	landed, clean int      // of the deeds of the hero, already counted
	heard         []string // the keys of those who said their line
}

// Next is who helps when the sign is full.
func (g *Ring) Next() *Helper { return g.Team[0] }

// Full reports whether the helper only waits for the right moment.
func (g *Ring) Full() bool { return g.Points >= g.Need }

// Share is how full the sign is, from 0 to 1.
func (g *Ring) Share() float32 { return float32(g.Points) / float32(g.Need) }

// newRing is who stands there in an area, nil where nobody does.
func (p *Profile) newRing(a Area) *Ring {
	switch w := WorldOf(a); {
	case w == nil || !w.Helped:
		return nil
	case a.Rescue:
		g := &Ring{Need: teamNeeds}
		for i := range Helpers {
			g.Team = append(g.Team, &Helpers[i])
		}
		return g
	}
	return &Ring{Need: helperNeeds, Team: []*Helper{p.HelperFor(a)}}
}

// Helpers are those the player can choose from.
func (p *Profile) Helpers() []*Helper {
	var all []*Helper
	for i := range Helpers {
		if h := &Helpers[i]; h.Views != nil && (h.Won == "" || p.beaten(h.Won)) {
			all = append(all, h)
		}
	}
	return all
}

// HelperFor is who stands at the ring in an area: the one the player chose for it, or the
// one who fits best there.
func (p *Profile) HelperFor(a Area) *Helper {
	all := p.Helpers()
	if i := slices.IndexFunc(all, func(h *Helper) bool { return h.Key == p.Chosen[a.ID] }); i >= 0 {
		return all[i]
	}
	if i := slices.IndexFunc(all, func(h *Helper) bool { return h.Won == a.ID }); i >= 0 {
		return all[i]
	}
	return all[0]
}

// cheer fills the sign with what the hero did, and lets somebody help.
func (r *Run) cheer(dt time.Duration) {
	g, d := r.Ring, &r.Hero.Deeds
	g.Since += dt
	g.Points = min(g.Points+moveCounts*(d.Landed-g.landed+d.Clean-g.clean), g.Need)
	g.landed, g.clean = d.Landed, d.Clean
	if !g.Full() || !r.Enemy.Alive() || !r.Hero.Alive() {
		return
	}
	h := g.Next()
	if !h.help(r) {
		if h.Views == nil { // whoever has nothing to do does not hold up the others
			g.turn()
		}
		return
	}
	g.Points, g.Last, g.Since = 0, h, 0
	g.Acts++
	if !slices.Contains(g.heard, h.Key) {
		g.heard = append(g.heard, h.Key)
		r.say(h.Call)
	}
	g.turn()
}

// turn lets the next one of the team come first.
func (g *Ring) turn() { g.Team = append(g.Team[1:], g.Team[0]) }

// sellMove waits for the next big move of the foe and takes it away.
func sellMove(r *Run) bool {
	if !r.Enemy.LoadsBig() {
		return false
	}
	r.Enemy.lapse()
	r.Ring.Sold++
	return true
}

// lightsOut lets the foe nod off in the middle of a move.
func lightsOut(r *Run) bool {
	if r.Enemy.Bar.Move == nil {
		return false
	}
	r.Enemy.lapse()
	r.Enemy.Dozes = dozeLasts
	return true
}

// comeIn brings a high tide for the hero alone.
func comeIn(r *Run) bool {
	r.Hero.Swift = swiftLasts
	return true
}

// makeVoid takes everything away that makes the foe stronger.
func makeVoid(r *Run) bool { return r.Enemy.shed(int(statusCount), stripOrder) > 0 }
