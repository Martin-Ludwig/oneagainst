package core

import "time"

// Wallflower is offended when no coin falls into the hat for a while: she turns to the wall and
// loads faster until one does. When she wins the hat she puts a coin back.
type Wallflower struct {
	noTrick
	Offended bool          // she faces the wallpaper
	Quiet    time.Duration // since the last coin
}

const wallflowerKeeps = 1 // coins that she puts back

func newWallflower() Trick { return &Wallflower{} }

func (w *Wallflower) fell()      { w.Quiet, w.Offended = 0, false }
func (w *Wallflower) keeps() int { return wallflowerKeeps }

func (w *Wallflower) Pass(b *Bout) bool {
	w.Quiet += b.Dt
	w.Offended = w.Quiet >= offendedAfter
	if b.Halved() {
		b.Say(textWasntHoping)
	}
	return false
}

func (w *Wallflower) Edges() Edges {
	if w.Offended {
		return Edges{FoeSpeed: offendedSpeed}
	}
	return Edges{}
}

// HighestBidder throws two coins at a time, so the hat tips over him easily.
type HighestBidder struct{ noTrick }

func newHighestBidder() Trick { return &HighestBidder{} }

func (*HighestBidder) throws() int { return bidderThrows }

func (*HighestBidder) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textElevenHundred)
	}
	return false
}
