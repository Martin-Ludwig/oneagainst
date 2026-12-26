// Package core holds the game state and rules. It knows nothing about
// windows, drawing or devices.
package core

import (
	"log"
	"math/rand/v2"
	"time"
)

// Screen is one "page" of the game.
type Screen interface {
	Update(in Input, dt time.Duration)
}

// Options describes what the platform can do.
type Options struct {
	CanQuit bool  // false in the browser, where a game cannot close itself
	Keys    bool  // the device has no touch screen, so the selection shows from the start
	Store   Store // nil keeps progress only until the game closes

	// Only the browser has these two: whether a newer version is ready, and what
	// starts it. The running game is lost with that, the saved one is not.
	Newer func() bool
	Renew func()
}

// Game owns the state that lives across screens.
type Game struct {
	Screen  Screen
	Profile Profile
	Keys    bool   // the player uses keys or a gamepad, so the selection matters
	at      string // the spot of the map where the hero is
	next    string // the one where the story went on when the map was open last
	item    string // the button pressed last in town
	note    string
	noted   time.Duration // time left to show the note
	options Options
	rng     *rand.Rand
	quit    bool
}

// NewGame loads the saved progress and returns a game that starts in town,
// or with the story if there is none.
func NewGame(o Options) *Game {
	g := &Game{
		options: o,
		Keys:    o.Keys,
		Profile: newProfile(),
		rng:     rand.New(rand.NewPCG(rand.Uint64(), rand.Uint64())),
	}
	if o.Store == nil {
		g.goHome()
		return g
	}
	p, found, err := loadProfile(o.Store)
	if err != nil {
		log.Printf("loading the game, nothing will be saved: %v", err)
		g.options.Store = nil
		g.tell(textCannotLoad)
	}
	if g.Profile = p; found {
		g.resume()
	} else {
		g.begin()
	}
	return g
}

// begin asks for the difficulty and tells how it all started. The game is saved from then on.
func (g *Game) begin() {
	g.askDifficulty(func() { g.showPrologue(g.goHome) })
}

// showPrologue shows the prologue, remembers that and goes on with then.
func (g *Game) showPrologue(then func()) {
	g.showStory(prologue, func() {
		g.Profile.Seen = append(g.Profile.Seen, prologueKey)
		g.save()
		then()
	})
}

// reset deletes the saved game and starts over. The options are no progress, so
// they stay.
func (g *Game) reset() {
	fresh := newProfile()
	fresh.AutoAttack, fresh.Sound = g.Profile.AutoAttack, g.Profile.Sound
	g.Profile = fresh
	g.at, g.next, g.item = "", "", ""
	if g.options.Store != nil {
		if err := g.options.Store.Save(nil); err != nil { // the next save replaces it anyway
			log.Printf("deleting the saved game: %v", err)
		}
	}
	g.begin()
}

// autoAttack starts the basic attack when the bar rests, if the player wants
// that. It only starts a resting bar, so it never finishes early.
func (g *Game) autoAttack(hero, foe *Fighter) {
	if g.Profile.AutoAttack && hero.Bar.Move == nil {
		hero.press(0, foe)
	}
}

// maxStep limits how far one frame advances, so that a game that was in the
// background does not jump ahead.
const maxStep = 100 * time.Millisecond

// Update advances the game by one frame that took dt.
func (g *Game) Update(in Input, dt time.Duration) {
	switch {
	case in.Tap != nil:
		g.Keys = false
	case in.moved() || in.Confirm || in.Back || in.Pause || in.Key != NoKey:
		g.Keys = true
	}
	g.noted = max(g.noted-dt, 0)
	g.offerUpdate()
	screen := g.Screen
	screen.Update(in, min(dt, maxStep))
	if l, ok := screen.(interface{ refusal() string }); ok {
		if why := l.refusal(); why != "" {
			g.tell(why)
		}
	}
}

// tell shows a note about what the last press did, so that nobody has to guess.
func (g *Game) tell(note string) {
	g.note, g.noted = note, noteShown
}

// Note is what there is to tell, empty most of the time, and for how much longer.
func (g *Game) Note() (text string, left time.Duration) {
	if g.noted == 0 {
		return "", 0
	}
	return g.note, g.noted
}

// Done reports whether the player asked to quit.
func (g *Game) Done() bool {
	return g.quit
}

func (g *Game) save() {
	g.Profile.finish()
	saveProfile(g.options.Store, g.Profile)
}
