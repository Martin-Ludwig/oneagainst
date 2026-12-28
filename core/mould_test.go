package core

import (
	"cmp"
	"math/rand/v2"
	"runtime"
	"slices"
	"strings"
	"sync"
	"testing"
	"time"
)

// moulded is a hero with a mould that holds from for into, and a foe that nothing happens to.
func moulded(t *testing.T, from, into string, l Loadout) (Profile, Fighter, *Fighter) {
	t.Helper()
	p := upTo("")
	for _, id := range append(l[:], from, into) {
		if !p.Owns(id) {
			p.Skills = append(p.Skills, id)
		}
	}
	p.Mould = Mould{from, into}
	p.mendMould()
	h := p.hero(l)
	h.Energy = 10
	return p, h, &Fighter{HP: 9999, MaxHP: 9999, Chains: []Chain{{Skill: SkillByID("basic_jab")}}}
}

func chainOf(t *testing.T, f *Fighter, id string) int {
	t.Helper()
	for i := range f.Chains {
		if f.Chains[i].Skill.ID == id {
			return i
		}
	}
	t.Fatalf("%s is not worn", id)
	return 0
}

// pair are a skill with a follow-up and one that can take it, both in their pieces.
func pourable(t *testing.T) (from, into *Skill, l Loadout) {
	p := upTo("")
	for _, s := range Skills {
		p.Skills = append(p.Skills, s.ID)
	}
	l = p.Loadout
	for _, s := range Skills {
		switch {
		case from == nil && p.springs(s) && s.Cooldown > pourRest:
			from = s
		case from != nil && into == nil && p.holds(s) && PieceFor(s) != PieceFor(from) && p.springs(s):
			into = s
		}
	}
	l[PieceFor(from)], l[PieceFor(into)] = from.ID, into.ID
	return from, into, l
}

func TestPouring(t *testing.T) {
	from, into, l := pourable(t)
	p, h, foe := moulded(t, from.ID, into.ID, l)
	if p.Mould.From == "" {
		t.Fatal("the mould does not hold", from.ID, into.ID)
	}
	a, b := chainOf(t, &h, from.ID), chainOf(t, &h, into.ID)
	if h.Chains[a].Skill.Stages[0].Follow != nil {
		t.Error("the source still leaves something behind")
	}
	if got := h.Chains[b].Skill.Stages[0].Follow; got == nil || !strings.HasPrefix(got.Text, from.Stages[0].Follow.Text) {
		t.Error("the target leaves", got)
	}
	h.land(b, foe, false)
	if h.Waiting == nil || h.Waiting.From != from {
		t.Fatal("nothing waits after the target")
	}
	h.land(b, foe, false)
	if h.Waiting == nil {
		t.Error("what still waited is gone")
	}
	h.Waiting = nil // somebody used it
	h.land(b, foe, false)
	if h.Waiting != nil {
		t.Error("it came again within the cooldown of the source")
	}
	h.recover(h.takes(from.Cooldown) + time.Second)
	if h.land(b, foe, false); h.Waiting == nil {
		t.Error("it does not come again after the cooldown")
	}
	h.land(a, foe, false)
	if h.Waiting != nil {
		t.Error("the source left something behind")
	}

	p.Mould = Mould{}
	h = p.hero(l)
	if h.Chains[a].Skill.Stages[0].Follow == nil || h.Chains[b].Skill.Stages[0].Follow.Text != into.Stages[0].Follow.Text {
		t.Error("the two are not as before")
	}
}

// TestKickInBellToll is the pair that a player finds first: what both skills say changes with
// the mould, and is as before once it is empty.
func TestKickInBellToll(t *testing.T) {
	p := upTo("")
	p.Skills = append(p.Skills, "basic_kick", "slag_toll")
	kick, toll := SkillByID("basic_kick"), SkillByID("slag_toll")
	follow := func(s *Skill) string {
		if f := p.View(s).Stages[0].Follow; f != nil {
			return f.Text
		}
		return ""
	}
	kicks, tolls := follow(kick), follow(toll)
	if kicks == "" || kicks == tolls {
		t.Fatalf("Kick leaves %q and Bell Toll %q", kicks, tolls)
	}
	p.Mould = Mould{kick.ID, toll.ID}
	if p.mendMould(); p.Mould.From == "" {
		t.Fatal("Bell Toll does not take it")
	}
	if a, b := follow(kick), follow(toll); a != "" || !strings.HasPrefix(b, kicks+" Once every") {
		t.Errorf("poured, Kick leaves %q and Bell Toll %q", a, b)
	}
	p.Mould = Mould{}
	if a, b := follow(kick), follow(toll); a != kicks || b != tolls {
		t.Errorf("taken out, Kick leaves %q and Bell Toll %q", a, b)
	}
}

func TestMouldWithoutItsSkills(t *testing.T) {
	from, into, l := pourable(t)
	l[PieceFor(from)] = upTo("").Loadout[PieceFor(from)]
	_, h, foe := moulded(t, from.ID, into.ID, l)
	if h.land(chainOf(t, &h, into.ID), foe, false); h.Waiting == nil {
		t.Error("it needs the source in the loadout")
	}
	l[PieceFor(into)] = upTo("").Loadout[PieceFor(into)]
	moulded(t, from.ID, into.ID, l) // nothing happens, and nothing breaks
}

func TestWhatFitsTheMould(t *testing.T) {
	p := upTo("")
	for _, s := range Skills {
		p.Skills = append(p.Skills, s.ID)
	}
	for _, s := range Skills {
		if p.holds(s) && (s.Lasting != nil || s.Energy() >= 0) {
			t.Error(s.ID, "cannot take anything")
		}
	}
	p.Mould = Mould{"gone", "basic_jab"}
	if p.mendMould(); p.Mould != (Mould{}) {
		t.Error("a skill that is gone stays in the mould")
	}
}

// TestMouldScreen pours with keys and takes it out again.
func TestMouldScreen(t *testing.T) {
	g := NewGame(Options{})
	g.Profile = upTo("")
	from, into, _ := pourable(t)
	g.Profile.Skills = append(g.Profile.Skills, from.ID, into.ID)
	g.showMould(func() {})
	c := g.Screen.(*Caster)
	if !c.Buttons[1].Disabled || !c.Buttons[2].Disabled || !c.Buttons[3].Disabled {
		t.Error("an empty mould has more than one thing to do")
	}
	take := func(half int, s *Skill) {
		c.Buttons[half].Do()
		m, ok := g.Screen.(*Moulds)
		if !ok {
			t.Fatal("no list")
		}
		m.pick(s)
	}
	take(0, from)
	take(1, into)
	if c.Buttons[3].Do(); g.Profile.Mould != (Mould{from.ID, into.ID}) || !c.Poured() {
		t.Error("nothing was poured")
	}
	if c.Buttons[2].Do(); g.Profile.Mould != (Mould{}) {
		t.Error("nothing was taken out")
	}
}

// TestPouredBuilds looks for a pair that is too strong: the best loadouts, first as they are
// and then with whatever can be poured into one of their skills, against foes at which half
// of all loadouts fail:
//
//	go test ./core -run PouredBuilds -search -v -in cooling
func TestPouredBuilds(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	a := areaByID(cmp.Or(*buildsIn, "cooling"))
	b := bots[1]
	b.level, b.beaten = Normal, before(a)
	kinds := [len(Loadout{})]string{Auto, Heal, Elite, Support, Attack}
	builds := someBuilds(choices(a), kinds, 800)
	a = tougher(a, b.hardness(a, builds[:300]))
	results := b.playAll(a, builds, 4)
	slices.SortStableFunc(results, func(a, b tried) int { return b.wins - a.wins })
	score := func(b bot, l Loadout, seeds int) float64 { // HP left, 0 for a lost run
		hp := 0
		for seed := range uint64(seeds) {
			if f := b.explore(a, l, seed+100); f.won {
				hp += f.hp
			}
		}
		return float64(hp) / float64(seeds)
	}
	type pair struct {
		l         Loadout
		m         Mould
		hp, plain float64
	}
	var pairs []pair
	p := upTo("")
	for _, all := range choices(a) {
		p.Skills = append(p.Skills, all...)
	}
	rng := rand.New(rand.NewPCG(3, 3))
	for _, r := range results[:12] {
		for _, id := range r.l {
			if !p.holds(SkillByID(id)) {
				continue
			}
			for _, s := range Skills {
				if s.ID != id && p.springs(s) && rng.IntN(4) == 0 {
					pairs = append(pairs, pair{l: r.l, m: Mould{s.ID, id}})
				}
			}
		}
	}
	each := func(all []pair, seeds int) {
		var wg sync.WaitGroup
		for part := range runtime.NumCPU() {
			wg.Go(func() {
				for i := part; i < len(all); i += runtime.NumCPU() {
					c, d := b, b
					c.mould = all[i].m
					all[i].hp, all[i].plain = score(c, all[i].l, seeds), score(d, all[i].l, seeds)
				}
			})
		}
		wg.Wait()
		slices.SortFunc(all, func(a, b pair) int { return cmp.Compare(b.hp, a.hp) })
	}
	each(pairs, 6)
	t.Log(len(pairs), "pairs")
	pairs = pairs[:min(24, len(pairs))]
	each(pairs, 60)
	best := 0.
	for _, r := range pairs {
		best = max(best, r.plain)
	}
	for _, r := range pairs {
		t.Logf("%3.0f HP, %3.0f without, %v in %v", r.hp, r.plain, r.m, r.l)
	}
	if pairs[0].hp > best*1.1 {
		t.Errorf("a poured loadout keeps %.0f HP, the best without it %.0f", pairs[0].hp, best)
	}
}
