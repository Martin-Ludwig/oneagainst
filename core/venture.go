package core

import "time"

// A venture is something longer that a fight belongs to: the free roam, all bosses in a
// row, a horde. The fight brings nothing by itself, whoever sent it says what comes next.
type venture interface {
	// foe is who steps up now, and the key of its kind.
	foe(r *Run) (id string, e Enemy)
	// fell is called when a foe is beaten. It returns how long it takes until the next one
	// steps up, 0 if the fight is won.
	fell(r *Run) time.Duration
	// act is called in every frame after both fighters have moved and before anybody is
	// counted as fallen, so whatever it does to them still counts in this frame.
	act(r *Run, dt time.Duration)
	// watch looks at every frame of the fight, the last one as well.
	watch(r *Run)
	// over is called when the fight is over or given up.
	over(r *Run)
	// way is how many fights there are in a row, and which one this is.
	way(r *Run) (stages, stage int)
	// asks are buttons that the player has to choose from before the fight goes on, nil
	// if there is nothing to choose. The clock stands still until they are gone.
	asks(r *Run) []Button
}

// plain is what most ventures do with a fight: they leave it alone.
type plain struct{}

func (plain) act(*Run, time.Duration) {}
func (plain) watch(*Run)              {}
func (plain) asks(*Run) []Button      { return nil }

// Asking reports whether the fight waits until the player has chosen something.
func (r *Run) Asking() bool {
	return r.venture != nil && r.Outcome == Fighting && !r.Paused && len(r.venture.asks(r)) > 0
}

// Passes reports whether the fight is a part of something longer. It brings nothing by
// itself, and goes on by itself.
func (r *Run) Passes() bool { return r.venture != nil }

// Way is how many fights there are in a row, and which one this is.
func (r *Run) Way() (stages, stage int) {
	if r.venture != nil {
		return r.venture.way(r)
	}
	return r.Area.Stages, r.Stage
}
