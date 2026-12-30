package core

import (
	"fmt"
	"slices"
	"time"
)

// Before a run the two may eat a dish. It works for exactly that run, costs nothing and has a
// good and a bad side. The ingredient of every dish lies in one area.

// platesKey is the scene that opens the plate.
const platesKey = "dish_of_the_day"

// Taste is what a dish does.
type Taste string

const (
	Sweet  Taste = "sweet"
	Salty  Taste = "salty"
	Bitter Taste = "bitter"
	Hot    Taste = "hot"
	Sour   Taste = "sour"
)

// tasteRule is one good and one bad side, and the text for both numbers.
type tasteRule struct {
	Good, Bad int
	Text      string
}

// Dish is something that Emil can cook.
type Dish struct {
	Key   string // saved, and the name of the picture: never rename it
	Area  string // where its ingredient lies, by its id
	Name  string
	Taste Taste
	From  string // the ingredient
	Words string // when it is cooked for the first time
	First bool   // it is known as soon as there is a plate
}

// Plate reports whether there are dishes at all. Nothing shows them before.
func (p *Profile) Plate() bool { return p.has(platesKey) }

// mayEat reports whether a meal works in an area: only where a run leads to the boss.
func (p *Profile) mayEat(a Area) bool { return p.Plate() && !a.Duel && !a.Told && a.Stages > 1 }

// menu is every dish whose area is in the game.
func menu() []*Dish {
	var all []*Dish
	for i := range dishes {
		if slices.ContainsFunc(teachers, func(a Area) bool { return a.ID == dishes[i].Area }) {
			all = append(all, &dishes[i])
		}
	}
	return all
}

// EveryDish is all that there will ever be, for a look at all of them.
func EveryDish() []Dish { return dishes }

// Cooks reports whether the player knows a dish.
func (p *Profile) Cooks(d *Dish) bool {
	return p.Plate() && (d.First || slices.Contains(p.Dishes, d.Key))
}

// Suggested is the dish that was cooked last, nil if there was none.
func (p *Profile) Suggested() *Dish {
	for _, d := range menu() {
		if d.Key == p.Dish && p.Cooks(d) {
			return d
		}
	}
	return nil
}

// Meal is the dish that is cooked for the next run, nil if there is none.
func (p *Profile) Meal() *Dish {
	if !p.Cooked {
		return nil
	}
	return p.Suggested()
}

// good is the good side of a taste. It grows by a quarter with every further dish of it.
func (p *Profile) good(t Taste) int {
	n := 0
	for _, d := range menu() {
		n += one(d.Taste == t && p.Cooks(d))
	}
	return (tastes[t].Good*(3+max(n, 1)) + 2) / 4
}

// Describe says what a dish does for the player now.
func (p *Profile) Describe(d *Dish) string { return d.Taste.Text(p.good(d.Taste)) }

// Text says what a taste does with this good side.
func (t Taste) Text(good int) string {
	r := tastes[t]
	if t == Hot && good == r.Bad {
		return fmt.Sprintf(textHot, good)
	}
	return fmt.Sprintf(r.Text, good, r.Bad)
}

// Meal is what the two have eaten before this run.
type Meal struct {
	noTrick
	Dish      *Dish
	Good, Bad int
}

func (m *Meal) is(t Taste) bool { return m != nil && m.Dish.Taste == t }

func (m *Meal) Edges() Edges {
	switch m.Dish.Taste {
	case Sweet:
		return Edges{HeroSpeed: -m.Bad}
	case Hot:
		return Edges{HeroSpeed: m.Good, FoeSpeed: m.Bad}
	}
	return Edges{}
}

func (m *Meal) Weigh(_ *Bout, b Blow) int {
	switch {
	case b.Theirs && m.is(Salty):
		n := strokes(b.Move)
		return max(b.Damage-n*m.Good, min(b.Damage, n))
	case b.Theirs || !m.is(Bitter):
	case !b.Pressed: // also the big end of its combo
		return (b.Damage*(100-m.Bad) + 50) / 100
	case b.Move.Big:
		return (b.Damage*(100+m.Good) + 50) / 100
	}
	return b.Damage
}

// strokes is how many hits a move has.
func strokes(m *Move) int {
	n := 0
	for _, e := range m.Effects {
		if e.Do == doDamage {
			n += max(e.Hits, 1)
		}
	}
	return max(n, 1)
}

// eat uses up the meal that was cooked, before the first fight. The dish stays suggested.
func (r *Run) eat() {
	p := &r.game.Profile
	d := p.Meal()
	if d == nil || !p.mayEat(r.Area) {
		return
	}
	p.Cooked = false
	r.game.save()
	r.dine(&Meal{Dish: d, Good: p.good(d.Taste), Bad: tastes[d.Taste].Bad})
}

// dine is what a meal changes for the whole run. The rest is up to its methods.
func (r *Run) dine(m *Meal) {
	r.meal = m
	h := &r.Hero
	switch m.Dish.Taste {
	case Sweet:
		h.Traits = append(h.Traits, Effect{Do: doModify, Stat: statHealing, Amount: m.Good})
	case Salty:
		h.Traits = append(h.Traits, Effect{Do: doModify, Stat: statHealing, Amount: -m.Bad})
	case Sour:
		h.MaxHP -= h.MaxHP * m.Bad / 100
		h.HP = min(h.HP, h.MaxHP)
	}
}

// digested counts a run that was won after a meal, and finds the ingredient of the area.
func (r *Run) digested() {
	if r.meal != nil {
		r.Hero.Deeds.count(mealKey)
	}
	p := &r.game.Profile
	if !p.mayEat(r.Area) {
		return
	}
	for _, d := range menu() {
		if d.Area == r.Area.ID && !p.Cooks(d) {
			p.Dishes = append(p.Dishes, d.Key)
			r.News = append(r.News, News{Text: d.From, Dish: d})
		}
	}
}

// Dishes is the screen on which the player chooses what Emil cooks.
type Dishes struct {
	ButtonList
	Dishes []*Dish // their buttons come first
	Focus  *Dish   // the one described
	Talk   Talk    // what Emil says to it
	back   func()
	game   *Game
}

func (g *Game) showDishes(back func()) {
	p := &g.Profile
	m := &Dishes{Dishes: menu(), Focus: p.Suggested(), back: back, game: g}
	if !p.has(dishSeen) {
		p.Seen = append(p.Seen, dishSeen)
		g.save()
	}
	if m.Selected = len(m.Dishes); m.Focus == nil {
		m.Selected = max(slices.IndexFunc(m.Dishes, p.Cooks), 0)
		m.Focus = m.Dishes[m.Selected]
	}
	m.layout()
	g.Screen = m
}

// dishesInARow is how many plates stand side by side.
const dishesInARow = 7

func (m *Dishes) layout() {
	p := &m.game.Profile
	m.Buttons = m.Buttons[:0]
	for i, d := range m.Dishes {
		row, n := i/dishesInARow, len(m.Dishes)
		left := 320 - 45*min(n-row*dishesInARow, dishesInARow)
		m.Buttons = append(m.Buttons, Button{Label: d.Name, Area: Rect{int32(left + 90*(i%dishesInARow) + 2), int32(78 + 106*row), 86, 102}, Do: func() {
			m.Focus = d
			if m.layout(); m.game.Keys {
				m.Selected = n
			}
		}})
	}
	act := Button{Label: textCook, Area: actionArea, Do: m.cook}
	switch {
	case !p.Cooks(m.Focus):
		act.Disabled, act.Why = true, textEmilHasAnIdea
	case p.Meal() == m.Focus:
		act.Label, act.Do = textClearPlate, func() {
			p.Cooked = false
			m.game.save()
			m.layout()
		}
	}
	m.Buttons = append(m.Buttons, act, Button{Label: textBack, Area: Corner, Do: m.back})
}

// cook puts the dish on the plate. The first time Emil has something to say about it.
func (m *Dishes) cook() {
	p, d := &m.game.Profile, m.Focus
	p.Dish, p.Cooked = d.Key, true
	key := "dish/" + d.Key
	first := !slices.Contains(p.Heard, key)
	if first {
		p.Heard = append(p.Heard, key)
	}
	m.game.save()
	if m.layout(); first {
		m.Talk.say([]string{d.Words}, m.back)
		return
	}
	m.back()
}

// Update handles one frame of input.
func (m *Dishes) Update(in Input, dt time.Duration) {
	if m.Talk.Speaking() {
		m.Talk.listen(in, dt)
		return
	}
	if in.Back {
		m.back()
		return
	}
	m.press(in)
	if in.moved() && m.Selected < len(m.Dishes) && m.Focus != m.Dishes[m.Selected] {
		m.Focus = m.Dishes[m.Selected]
		m.layout()
	}
}

// shootDish shows one step of it, with every dish there will be.
func (g *Game) shootDish(step int) {
	for i := range dishes {
		dishes[i].Area = Areas[0].ID
	}
	g.Profile = upTo("")
	p, a := &g.Profile, Areas[0]
	p.Seen = append(p.Seen, platesKey, dishSeen)
	for _, d := range dishes[:9] {
		p.Dishes = append(p.Dishes, d.Key)
	}
	if step > 1 {
		p.Dish = dishes[1].Key
	}
	p.Cooked = step > 3
	switch g.showBriefing(a); step {
	case 1, 2, 3:
		m := g.Screen.(*Menu)
		m.Buttons[m.Plate].Do()
		if step == 3 {
			g.Screen.(*Dishes).cook()
		}
	case 5:
		g.startRun(a)
		r := g.Screen.(*Run)
		r.Night, r.Shake, r.Hero.Safe, r.Stage = nil, Shake{}, true, a.Stages
		r.Enemy.HP = 0
		r.probe(6 * time.Second)
	case 6: // where somebody stands at the ring, and the way in behind that
		for _, a := range Areas {
			if w := WorldOf(a); w.Helped && p.BackDoor(a) {
				g.showBriefing(a)
				break
			}
		}
	case 8: // the same before anybody has been there
		g.Profile = upTo(depotAreas[0].ID)
		g.Profile.Seen = append(g.Profile.Seen, platesKey)
		g.showBriefing(depotAreas[0])
	case 7: // an area that nobody has beaten
		g.Profile = upTo(a.ID)
		g.Profile.Seen = append(g.Profile.Seen, platesKey)
		g.showBriefing(a)
	}
}
