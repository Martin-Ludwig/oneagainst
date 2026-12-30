package core

import (
	"fmt"
	"slices"
	"strings"
	"time"
)

// Quest is something the people of the village ask for. It counts by itself
// while the player fights, and whoever comes back gets the reward.
type Quest struct {
	Key  string // saved, never rename it
	Who  string
	Line string // why they ask
	Task
	Reward
	Asks   []string // what they tell about it if the player asks, maybe nothing
	Thanks []string // what they say in the end, always in a tale
}

// Tale is a story in several quests by one person. One hangs on the board after the
// other, and none of them comes back.
type Tale []Quest

// Task is what a quest asks for.
type Task struct {
	Text  string
	Need  int
	What  string // is counted, for the map
	Area  string // where it has to be done, anywhere if it is empty
	count func(d deed) int
}

// Reward is what a quest pays. The shards are those of its area.
type Reward struct {
	Gold, Supplies, Scrap, Shards int
}

// XP is the rank experience for the quest.
func (q *Quest) XP() int {
	for i := range Worlds {
		if questIn(Worlds[i].Host, q.Key) >= 0 {
			return hostXP
		}
	}
	return questXP
}

// deed is what happened in one frame of a run.
type deed struct {
	foe, won          bool // one was beaten, the whole run was won
	perfects, stopped int
	loud, knocks      int             // see Deeds
	broken            int             // moves of the foe that were interrupted
	points            int             // moves that landed, and a perfect one twice
	cheered           int             // foes beaten in a good mood
	costly            int             // moves that landed and cost energy
	forks             int             // points for the roads, see Road.points
	counted           *map[string]int // what the tricks have counted, nil if nothing
}

func beatFoes(n int, area string) Task {
	return Task{fmt.Sprintf("Defeat %d foes%s", n, in(area)), n, "foes", area, func(d deed) int { return one(d.foe) }}
}

func winRuns(n int, area string) Task {
	return Task{fmt.Sprintf("Win %s%s", times(n, "run"), in(area)), n, "runs", area, func(d deed) int { return one(d.won) }}
}

func landSkills(n int) Task {
	return Task{fmt.Sprintf("Land %d costly skills", n), n, "skills", "", func(d deed) int { return d.costly }}
}

func finishPerfect(n int) Task {
	return Task{fmt.Sprintf("Finish %d moves perfectly", n), n, "perfects", "", func(d deed) int { return d.perfects }}
}

func stopMoves(n int) Task {
	return Task{fmt.Sprintf("Interrupt %d big moves", n), n, "moves", "", func(d deed) int { return d.stopped }}
}

// beLoud counts what wakes the audience of the finale, see Hall.
func beLoud(n int, area string) Task {
	return Task{fmt.Sprintf("%d perfects or big moves%s", n, in(area)), n, "loud moves", area, func(d deed) int { return d.loud }}
}

// loudTimes is the same in the words of somebody who used to forbid it.
func loudTimes(n int, area string) Task {
	t := beLoud(n, area)
	t.Text = fmt.Sprintf("Be loud %d times", n)
	return t
}

// winFights counts the same as beatFoes in other words: a run that is lost later takes
// nothing back.
func winFights(n int, area string) Task {
	t := beatFoes(n, area)
	t.Text, t.What = fmt.Sprintf("Win %d fights%s", n, in(area)), "fights"
	return t
}

func landCostly(n int, area string) Task {
	return Task{fmt.Sprintf("%d costly moves%s", n, in(area)), n, "moves", area, func(d deed) int { return d.costly }}
}

// knock counts what hits at low tide.
func knock(n int, area string) Task {
	return Task{fmt.Sprintf("Knock %d times at low tide", n), n, "knocks", area, func(d deed) int { return d.knocks }}
}

// stopThem counts whoever is beaten, for that stops them as well, and an interruption
// as stopWorth of them.
func stopThem(n int, area string) Task {
	return Task{fmt.Sprintf("Stop %d moves%s", n, in(area)), n, "moves", area, func(d deed) int { return one(d.foe) + stopWorth*d.broken }}
}

func in(area string) string {
	if area == "" {
		return ""
	}
	return " in " + setByID(area).Place
}

func one(yes bool) int {
	if yes {
		return 1
	}
	return 0
}

func times(n int, word string) string {
	if n == 1 {
		return "a " + word
	}
	return fmt.Sprintf("%d %ss", n, word)
}

// Errand is a quest that hangs on the board and how much of it is done.
type Errand struct {
	Key  string `json:"key"`
	Area string `json:"area,omitempty"` // where it has to be done, for a quest that fits into any
	Have int    `json:"have,omitempty"`
}

// questByKey returns the quest with a key, nil if there is none.
func questByKey(key string) *Quest {
	if i := questIn(Quests, key); i >= 0 {
		return &Quests[i]
	}
	if t, i := taleOf(key); t != nil {
		return &t[i]
	}
	return nil
}

func questIn(all []Quest, key string) int {
	return slices.IndexFunc(all, func(q Quest) bool { return q.Key == key })
}

// taleOf returns the tale a quest belongs to and its place there, nil if it stands
// alone.
func taleOf(key string) (Tale, int) {
	for _, t := range Tales {
		if i := questIn(t, key); i >= 0 {
			return t, i
		}
	}
	for i := range Worlds {
		if k := questIn(Worlds[i].Host, key); k >= 0 {
			return Worlds[i].Host, k
		}
	}
	return nil, 0
}

// hosts is the quest that opens the next area of a world, nil if there is none or not
// yet. It counts from the moment its area is open, whether the player has read it or not.
func (p *Profile) hosts(w *World) *Errand {
	if all := p.wishes(w); len(all) > 0 {
		return &all[len(all)-1]
	}
	return nil
}

// wishes are all quests of a world that count now. That is one, but whoever lives in the
// area of a sequel asks for something of their own, whatever the others wait for.
func (p *Profile) wishes(w *World) []Errand {
	var all []Errand
	waits := false // one of the others is still to be done
	for _, q := range w.Host {
		alone := sequelTo(q.Area) != nil
		switch {
		case slices.Contains(p.Told, q.Key), waits && !alone:
			continue
		case p.asks(&q):
			all = append(all, Errand{Key: q.Key, Have: p.Host[q.Key]})
		}
		waits = waits || !alone
	}
	return all
}

// wishIn is what somebody who lives in the area of a sequel asks for, nil if it is nothing.
func (p *Profile) wishIn(area string) *Errand {
	for _, e := range p.wishes(WorldOf(areaByID(area))) {
		if e.Quest().Area == area && p.asked(area) {
			return &e
		}
	}
	return nil
}

// asked reports whether the player has heard of the wish in an area: with the arrival, or
// only after the first victory.
func (p *Profile) asked(area string) bool {
	s := sequelTo(area)
	return s == nil || p.beaten(area) || s.Wish != "" || s.Search != "" && p.saw(s.area().Midway.Scene)
}

// Favoured reports whether quests pay a favour besides, which is known from the first
// flight on.
func (p *Profile) Favoured() bool { return len(p.worlds()) > 1 }

// Part is the place of the quest in its tale, counted from 1, and how many parts the
// tale has. A quest that stands alone is part 0 of 0.
func (q *Quest) Part() (part, of int) {
	t, i := taleOf(q.Key)
	if t == nil {
		return 0, 0
	}
	return i + 1, len(t)
}

// Quest is what the errand is about, nil if there is no such quest any more.
func (e *Errand) Quest() *Quest {
	q := questByKey(e.Key)
	if q == nil || q.Area != "" || e.Area == "" {
		return q
	}
	if !slices.ContainsFunc(teachers, func(a Area) bool { return a.ID == e.Area }) {
		return nil
	}
	there := *q
	there.Area = e.Area
	there.Text += in(e.Area)
	return &there
}

// daily reports whether the quest is one of a day and not a part of a tale.
func (e *Errand) daily() bool { return questIn(Quests, e.Key) >= 0 }

// Done reports whether the reward waits.
func (e *Errand) Done() bool { return e.Have >= e.Quest().Need }

// QuestsDone is how many rewards wait in the village.
func (p *Profile) QuestsDone() int {
	n := 0
	for i := range p.Errands {
		n += one(p.Errands[i].Done())
	}
	return n
}

// HostDone reports whether the reward of the host of a world waits.
func (p *Profile) HostDone(w *World) bool {
	e := p.hosts(w)
	return e != nil && e.Done()
}

// Rewards reports whether somebody at the spot has a reward for the player.
func (p *Profile) Rewards(w *World, s *Spot) bool {
	if sequelTo(s.Key) != nil {
		e := p.wishIn(s.Key)
		return e != nil && e.Done()
	}
	return s.Host && p.HostDone(w) || (s.Host || s.Market) && p.QuestsDone() > 0 || s.Market && p.Called()
}

// asks reports whether a quest can be done now.
func (p *Profile) asks(q *Quest) bool {
	if q.What == backDoors && !p.has(behindKey) { // there are none yet
		return false
	}
	return q.Area == "" || p.MayEnter(areaByID(q.Area))
}

// tell is the next part of a tale, nil if there is none now. The tale that was told
// least goes on first, so that everybody gets a word in, but before that come those that
// can be done in the area of today.
func (p *Profile) tell() *Quest {
	var next *Quest
	least, near := 0, false
	for _, t := range Tales {
		told := slices.IndexFunc(t, func(q Quest) bool { return !slices.Contains(p.Told, q.Key) })
		if told < 0 || !p.asks(&t[told]) || slices.ContainsFunc(p.Errands, func(e Errand) bool { return e.Key == t[told].Key }) {
			continue
		}
		if p.Locked() && t[told].Area != "" { // those are all somewhere else
			continue
		}
		here := t[told].Area == "" || t[told].Area == p.Board.Area
		if next == nil || here && !near || here == near && told < least {
			next, least, near = &t[told], told, here
		}
	}
	return next
}

// areaByID returns an area or a finale. There has to be one.
func areaByID(id string) Area {
	return teachers[slices.IndexFunc(teachers, func(a Area) bool { return a.ID == id })]
}

// mendErrands fills the board and drops quests that are gone.
func (p *Profile) mendErrands() {
	p.Errands = slices.DeleteFunc(p.Errands, func(e Errand) bool { return e.Quest() == nil })
	if !slices.ContainsFunc(p.venues(), func(a Area) bool { return a.ID == p.Board.Area }) {
		p.Board = Board{Area: p.firstVenue(), Left: questsPerDay}
	}
	p.hangUp()
}

// advance counts a deed in an area and returns the quests that are done now.
func (p *Profile) advance(area string, d deed) []*Quest {
	var done []*Quest
	for i := range Worlds {
		for _, e := range p.wishes(&Worlds[i]) {
			q := e.Quest()
			if e.Done() || q.Area != area && q.What != backDoors {
				continue
			}
			p.Host[q.Key] = min(e.Have+q.count(d), q.Need)
			if p.Host[q.Key] == q.Need && p.asked(area) {
				done = append(done, q)
			}
		}
	}
	for i := range p.Errands {
		e := &p.Errands[i]
		q := e.Quest()
		if e.Done() || q.Area != "" && q.Area != area {
			continue
		}
		e.Have = min(e.Have+q.count(d), q.Need)
		if e.Done() {
			done = append(done, q)
		}
	}
	return done
}

// halves is what somebody says because half of the host's quest in an area is done, empty
// if it is not or if nobody has anything to say.
func (p *Profile) halves(area string) string {
	for i := range Worlds {
		if e := p.hosts(&Worlds[i]); e != nil && e.Quest().Area == area && e.Have*2 >= e.Quest().Need {
			return halfway[e.Key]
		}
	}
	return ""
}

// rewardText lists the reward in words.
func (r Reward) rewardText() string {
	var all []string
	for _, part := range [...]struct {
		n    int
		word string
	}{{r.Gold, "gold"}, {r.Supplies, "supplies"}, {r.Scrap, "scrap"}, {r.Shards, "shards"}} {
		if part.n > 0 {
			all = append(all, fmt.Sprintf("%d %s", part.n, part.word))
		}
	}
	return strings.Join(all, ", ")
}

// collect pays for an errand and hangs up what comes next, if there is more today.
func (p *Profile) collect(i int) *Quest {
	q := p.Errands[i].Quest()
	p.pay(q)
	p.Errands = slices.Delete(p.Errands, i, i+1)
	p.hangUp()
	return q
}

// pay hands out the reward of a quest.
func (p *Profile) pay(q *Quest) {
	if p.Favoured() {
		p.Favours++
	}
	p.addXP(q.XP())
	p.gain(q.Reward, q.Area)
	if t, _ := taleOf(q.Key); t != nil {
		p.Told = append(p.Told, q.Key)
	}
}

// gain adds a reward. Its shards are those of an area.
func (p *Profile) gain(r Reward, area string) {
	p.Gold += r.Gold
	p.Supplies += r.Supplies
	p.Scrap += r.Scrap
	if r.Shards > 0 {
		p.Raw[area] += r.Shards
	}
}

// QuestBoard is the screen with the quests. Its first buttons are the quests. At a host
// their own comes first, if there is one.
type QuestBoard struct {
	ButtonList
	World *World // of the host, nil in the village
	Rows  []QuestRow
	Talk  Talk // with whoever has a quest
	back  func()
	game  *Game
}

// QuestRow is a quest on the board.
type QuestRow struct {
	Errand
	Host  bool // it opens the next area
	place int  // among the errands
}

func (g *Game) showQuests(back func()) {
	if g.Profile.Locked() { // whoever lives there asks at the same board
		g.showBoard(g.Profile.Here(), back)
		return
	}
	g.showBoard(nil, back)
}

// meet leads to the host of a world: first to their town, then to the board.
func (g *Game) meet(w *World, back func()) {
	s := w.HostTown()
	g.showStory([]Slide{{Key: "town_" + s.Key, Lines: g.hears(s)}}, func() {
		if p := &g.Profile; !slices.Contains(p.Stops, s.Key) {
			p.Stops = append(p.Stops, s.Key)
			g.save()
		}
		g.showBoard(w, back)
	})
}

func (g *Game) showBoard(w *World, back func()) {
	b := &QuestBoard{World: w, back: back, game: g}
	b.layout()
	b.Selected = max(slices.IndexFunc(b.Rows, func(r QuestRow) bool { return r.Done() }), 0)
	g.Screen = b
}

// rowsMost is how many quests a finger can still hit. Only games from before there were
// quests of a day can have one more, and it shows up as soon as there is room.
const rowsMost = 5

func (b *QuestBoard) layout() {
	p := &b.game.Profile
	b.Rows, b.Buttons = b.Rows[:0], b.Buttons[:0]
	if b.World != nil {
		if e := p.hosts(b.World); e != nil {
			b.Rows = append(b.Rows, QuestRow{Errand: *e, Host: true})
		}
	}
	for i, e := range p.Errands {
		if len(b.Rows) < rowsMost {
			b.Rows = append(b.Rows, QuestRow{Errand: e, place: i})
		}
	}
	tall := int32(402) / int32(max(len(b.Rows), 3))
	for i := range b.Rows {
		b.Buttons = append(b.Buttons, Button{Label: b.Rows[i].Quest().Text, Area: Rect{8, 76 + tall*int32(i), 624, tall - 4}, Do: func() { b.answer(b.Rows[i]) }})
	}
	b.Buttons = append(b.Buttons, Button{Label: textBack, Area: Corner, Do: b.back}, b.game.purseButton())
	b.Selected = min(b.Selected, len(b.Buttons)-1)
}

// answer takes the reward of a quest, or lets whoever asks tell more about it. The next
// quest shows up after the thanks.
func (b *QuestBoard) answer(r QuestRow) {
	g, q := b.game, r.Quest()
	if !r.Done() {
		if len(q.Asks) > 0 {
			b.Talk.say(q.Asks, func() {})
			return
		}
		g.tell(fmt.Sprintf(textNotDone, r.Have, q.Need))
		return
	}
	rank := g.Profile.Rank
	if r.Host {
		g.Profile.pay(q)
		delete(g.Profile.Host, q.Key)
	} else {
		g.Profile.collect(r.place)
	}
	g.save()
	g.tell(fmt.Sprintf(textThanks, q.Who, q.rewardText()))
	if up := g.Profile.risen(rank); up != "" { // that matters more
		g.tell(up)
	}
	if len(q.Thanks) > 0 {
		b.Talk.say(q.Thanks, b.layout)
		return
	}
	b.layout()
}

// Update handles one frame of input.
func (b *QuestBoard) Update(in Input, dt time.Duration) {
	if b.Talk.Speaking() {
		b.Talk.listen(in, dt)
		return
	}
	if in.Back {
		b.back()
		return
	}
	b.press(in)
}
