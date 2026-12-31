package core

import (
	"encoding/json"
	"flag"
	"fmt"
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"
	"time"
)

var (
	monkeys = flag.Int("monkeys", 2, "how many players press at random")
	monkey  = flag.Uint64("monkey", 1, "the first of them, every fourth one gets no help")
	presses = flag.Int("frames", 60_000, "how long each of them plays")
)

// TestMonkeys lets somebody press buttons at random, from the title to wherever that leads.
// Whatever happens, the state has to make sense, and nothing may be lost when the game is
// closed. For a long search: go test -run Monkeys -monkeys 8 -frames 3000000 .
func TestMonkeys(t *testing.T) {
	for i := range *monkeys {
		seed := *monkey + uint64(i)
		t.Run(fmt.Sprint(seed), func(t *testing.T) {
			t.Parallel()
			m := newMonkeyPlayer(seed)
			for m.frame < *presses {
				if err := m.play(); err != nil {
					t.Fatalf("frame %d: %v\nthe last presses: %q", m.frame, err, m.done[max(len(m.done)-20, 0):])
				}
			}
			t.Logf("rank %d, %d scenes, %d challenges", m.game.Profile.Rank, len(m.game.Profile.Seen), len(m.game.Profile.Challenges))
		})
	}
}

// TestLateMonkeys does the same from the middle of the story on, where nobody gets who begins
// at the title: every player starts in front of another area. All of them once:
// go test -run LateMonkeys -monkeys 112 -frames 25000 .
func TestLateMonkeys(t *testing.T) {
	const step = 37 // so that a few players see different sagas
	for i := range *monkeys {
		seed := *monkey + uint64(i)
		area := teachers[seed*step%uint64(len(teachers))].ID
		t.Run(area, func(t *testing.T) {
			t.Parallel()
			m := newMonkeyPlayer(seed)
			m.game.Profile = upTo(area)
			m.game.save()
			m.start() // loading fills in what somebody who comes from nowhere lacks
			m.game.save()
			for m.frame < *presses {
				if err := m.play(); err != nil {
					t.Fatalf("frame %d: %v\nthe last presses: %q", m.frame, err, m.done[max(len(m.done)-20, 0):])
				}
			}
		})
	}
}

// monkeyPlayer presses at random. Most of them get help in fights, or they would never see
// more than the first areas.
type monkeyPlayer struct {
	game   *Game
	store  *memStore
	rng    *rand.Rand
	helped bool
	frame  int
	screen string // the last one
	done   []string
}

func newMonkeyPlayer(seed uint64) *monkeyPlayer {
	m := &monkeyPlayer{store: &memStore{}, rng: rand.New(rand.NewPCG(seed, 1)), helped: seed%4 != 0}
	m.start()
	return m
}

// start opens the game with what was saved.
func (m *monkeyPlayer) start() {
	m.game = NewGame(Options{Store: m.store, CanQuit: true})
	m.game.rng = rand.New(rand.NewPCG(m.rng.Uint64(), 2))
	m.game.Open()
	m.done = append(m.done, "START")
}

// once is true about one time in n.
func (m *monkeyPlayer) once(n int) bool { return m.rng.IntN(n) == 0 }

// play plays one frame and says what is wrong after it.
func (m *monkeyPlayer) play() error {
	m.frame++
	if m.helped {
		m.help()
	}
	loot, boosters := m.game.Profile.Loot, m.game.Profile.Boosters
	in := m.input()
	m.game.Update(in, time.Duration(10+m.rng.IntN(50))*time.Millisecond)
	p := &m.game.Profile
	if loot != "" && p.Boosters == boosters && p.Loot != loot {
		return fmt.Errorf("the pack %s was never opened", loot)
	}
	if err := sane(m.game); err != nil {
		return err
	}
	screen := fmt.Sprintf("%T", m.game.Screen)
	defer func() { m.screen = screen }()
	if _, fights := m.game.Screen.(*Run); !fights && screen != m.screen && len(m.store.data) > 0 {
		if lost := differences(m.store.data, encode(p)); len(lost) > 0 {
			return fmt.Errorf("%s after %s: not saved: %v", screen, m.screen, lost)
		}
	}
	if m.once(4000) {
		m.game.save()
		loaded, _, err := loadProfile(m.store)
		changed := differences(m.store.data, encode(&loaded))
		// the quests of the day move to where the two can go, as they would in the evening
		moves := !slices.ContainsFunc(p.venues(), func(a Area) bool { return a.ID == p.Board.Area })
		if moves {
			changed = slices.DeleteFunc(changed, func(k string) bool { return k == "board" })
		}
		if err != nil || len(changed) > 0 {
			return fmt.Errorf("loading changes %v, %v", changed, err)
		}
		m.start()
		if moves {
			m.game.save()
		}
	}
	return nil
}

// help makes fights easier, and now and then somebody finds a lot.
func (m *monkeyPlayer) help() {
	p := &m.game.Profile
	if r, ok := m.game.Screen.(*Run); ok && r.Outcome == Fighting && !r.Speaking() {
		if r.Hero.Alive() && m.once(20) {
			r.Hero.HP = r.Hero.MaxHP
		}
		if r.Enemy.Alive() && m.once(60) {
			r.Hero.Energy, r.Enemy.HP = MaxEnergy, max(r.Enemy.HP*2/3, 1, r.Enemy.floor)
		}
	}
	if !m.once(3000) {
		return
	}
	p.Gold += 500
	p.Scrap += 5
	p.addXP(150)
	for _, s := range Skills {
		if m.once(40) && !p.Owns(s.ID) && s.ready(p.lore()) {
			p.Skills = append(p.Skills, s.ID)
		}
	}
	for i := range Worlds {
		p.award(&Worlds[i])
	}
	m.game.save()
}

// input is what is pressed now. It rarely leaves a fight and hardly ever erases the game.
func (m *monkeyPlayer) input() (in Input) {
	switch s := m.game.Screen.(type) {
	case *Roam:
		on := m.frame / 40
		in.Held = Pad{Up: on%4 == 0, Down: on%4 == 1, Left: on/4%2 == 0, Right: on/4%2 == 1}
	case *Menu:
		if s.Kind == ResetQuestion && !m.once(20) {
			return Input{Back: true}
		}
	case *Guide:
		if m.once(5) {
			return Input{Back: true}
		}
	case *Map:
		if m.once(4) { // to where the story goes on
			if s.Next != nil && s.Spot() != s.Next {
				return Input{Tap: &Point{s.Next.At.X, s.Next.At.Y}}
			}
			return Input{Tap: middle(s.Buttons[s.Action()].Area)}
		}
	}
	r, fights := m.game.Screen.(*Run)
	if fights && r.fights() && !m.once(10) || !m.once(3) {
		return in
	}
	list := buttonsOf(m.game.Screen)
	did := ""
	switch k := m.rng.IntN(20); {
	case k < 13 && len(list.Buttons) > 0:
		b := list.Buttons[m.rng.IntN(len(list.Buttons))]
		leaves := b.Label == textFlee || b.Label == textConfirm || b.Label == textGiveUp
		if b.Label == textErase && !m.once(50) || leaves && !m.once(20) || b.Label == TextSkip && !m.once(3) {
			return in
		}
		in.Tap, did = middle(b.Area), b.Label
		in.Touch = in.Tap
	case k < 15:
		in.Confirm, did = true, "A"
	case k == 15 && (!fights || m.once(20)):
		in.Back, did = true, "B"
	case k == 16:
		in.Key = Key(1 + m.rng.IntN(4))
		did = fmt.Sprintf("key %d", in.Key)
	case k == 17:
		in.Pause, did = true, "pause"
	default:
		*[...]*bool{&in.Up, &in.Down, &in.Left, &in.Right}[m.rng.IntN(4)] = true
		return in
	}
	m.done = append(m.done, fmt.Sprintf("%T %s", m.game.Screen, did))
	return in
}

// buttonsOf are the buttons of any screen.
func buttonsOf(s Screen) ButtonList {
	if f := reflect.ValueOf(s).Elem().FieldByName("ButtonList"); f.IsValid() {
		return f.Interface().(ButtonList)
	}
	return ButtonList{}
}

// sane says what cannot be true about a game.
func sane(g *Game) error {
	p := &g.Profile
	counts := map[string]int{"gold": p.Gold, "supplies": p.Supplies, "scrap": p.Scrap, "crumbs": p.Crumbs, "favours": p.Favours, "xp": p.XP, "scrap parts": p.ScrapParts, "sparks": p.Sparks, "room for sparks": onceSparks - p.Sparks}
	for k, n := range p.Raw {
		counts["raw "+k] = n
	}
	for i := range Gems {
		counts["spare "+Gems[i].Stone] = p.Spare(&Gems[i])
	}
	for name, n := range counts {
		if n < 0 {
			return fmt.Errorf("%s: %d", name, n)
		}
	}
	for name, keys := range map[string][]string{"skills": p.Skills, "seen": p.Seen, "heard": p.Heard, "challenges": p.Challenges, "achievements": p.Achievements, "stops": p.Stops, "told": p.Told, "evenings": p.Evenings, "answers": p.Answers} {
		keys = slices.Sorted(slices.Values(keys))
		if len(slices.Compact(slices.Clone(keys))) != len(keys) {
			return fmt.Errorf("%s has something twice: %v", name, keys)
		}
	}
	if r, ok := g.Screen.(*Run); ok {
		for _, f := range []*Fighter{&r.Hero, &r.Enemy.Fighter} {
			if f.HP < 0 || f.HP > f.MaxHP || f.Energy < 0 || f.Energy > MaxEnergy {
				return fmt.Errorf("%s has %d of %d HP and %d energy", f.Name, f.HP, f.MaxHP, f.Energy)
			}
		}
	}
	if _, ok := g.Screen.(*Map); ok { // signs may touch there
		return nil
	}
	buttons := buttonsOf(g.Screen).Buttons
	for i, b := range buttons {
		for _, other := range buttons[:i] {
			if a, o := b.Area, other.Area; a.W > 0 && o.W > 0 && a.X < o.X+o.W && o.X < a.X+a.W && a.Y < o.Y+o.H && o.Y < a.Y+a.H {
				return fmt.Errorf("%T: %q lies on %q", g.Screen, b.Label, other.Label)
			}
		}
	}
	return nil
}

func encode(p *Profile) []byte {
	data, err := json.Marshal(p)
	if err != nil {
		panic(err)
	}
	return data
}

// differences are the entries of a saved game that are not the same in another one.
func differences(a, b []byte) (keys []string) {
	var before, after map[string]any
	if json.Unmarshal(a, &before) != nil || json.Unmarshal(b, &after) != nil {
		return []string{"everything"}
	}
	for k := range after {
		if !reflect.DeepEqual(before[k], after[k]) {
			keys = append(keys, k)
		}
	}
	for k := range before {
		if _, ok := after[k]; !ok {
			keys = append(keys, k)
		}
	}
	return keys
}
