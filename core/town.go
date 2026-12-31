package core

import (
	"fmt"
	"slices"
	"time"
)

// MenuKind tells the menus apart.
type MenuKind int

const (
	Town MenuKind = iota
	OptionList
	DifficultyQuestion // before a new game
	ResetQuestion      // before the saved game is deleted
	Briefing           // an area with its challenges
	Trophies           // a world with its achievements
	PrototypeList      // what is only there to be tried
)

// Menu is a screen that only has a headline and buttons: the town, the options
// and whatever lists goals.
type Menu struct {
	ButtonList
	Kind    MenuKind
	Heading string
	Behind  int      // the button of the back door on a briefing, 0 if there is none
	Plate   int      // the same for the dish of the day
	Signs   []string // of the first buttons in town
	Area    Area     // of the briefing
	World   *World   // of the trophies
	back    func()   // nil on the town screen
	age     time.Duration
}

// Update handles one frame of input.
func (m *Menu) Update(in Input, dt time.Duration) {
	m.age += dt
	if in.Back && m.back != nil {
		m.back()
		return
	}
	m.press(in)
}

// showTown is the main menu. It only has what the player can go to: the village comes
// with the way there.
func (g *Game) showTown() {
	m := &Menu{Kind: Town, Heading: Title}
	add := func(sign, label string, do func()) {
		m.Signs = append(m.Signs, sign)
		m.Buttons = append(m.Buttons, Button{Label: label, Do: do})
	}
	add("path", textExplore, func() { g.showMap(g.at) })
	add("tunic", textEquipment, func() { g.showEquipment(0, g.showTown) })
	add("ship", textShip, func() { g.showShip(g.showTown) })
	if g.Profile.InVillage() {
		add("house", textVillage, func() { g.showVillage(village(), theBoard, g.showTown) })
	}
	add("book", textGuide, g.showGuide)
	add("gear", textOptions, g.showOptions)
	m.Buttons[0].Area = Rect{300, 284, 324, 80}
	row := m.Buttons[1:]
	for i := range row {
		left, right := 640*i/len(row), 640*(i+1)/len(row)
		row[i].Area = Rect{int32(left), 368, int32(right - left), 112}
	}
	if g.options.CanQuit {
		m.Buttons = append(m.Buttons, Button{Label: textQuit, Area: Corner, Do: func() { g.quit = true }})
	}
	for i, b := range m.Buttons { // whoever comes back finds the same one selected
		m.Buttons[i].Do = func() {
			g.item = b.Label
			b.Do()
		}
		if b.Label == g.item {
			m.Selected = i
		}
	}
	g.Screen = m
}

// MayEnter reports whether an area is open.
func (p *Profile) MayEnter(a Area) bool {
	return p.Rank >= a.Rank && p.MayFly(WorldOf(a)) && p.PartsFound() >= a.Parts && p.reached(a) &&
		(a.After == "" || p.past(a.After)) && (a.Quest == "" || slices.Contains(p.Told, a.Quest))
}

// Needs says what it takes to open the area, one thing at a time.
func (p *Profile) Needs(a Area) string {
	switch {
	case sequelTo(a.ID) != nil && !p.past(a.After): // nobody knows yet that the story comes back here
		return TextMoreToCome
	case a.After != "" && !p.past(a.After):
		return fmt.Sprintf(textNeedFinale, endName(a.After))
	case p.PartsFound() < a.Parts:
		return fmt.Sprintf(textNeedParts, a.Parts)
	case a.Quest != "" && !slices.Contains(p.Told, a.Quest):
		return fmt.Sprintf(textNeedQuest, questByKey(a.Quest).Who)
	}
	return fmt.Sprintf(textNeedRank, max(a.Rank, WorldOf(a).Rank))
}

// endName is what an end is called, see World.End.
func endName(end string) string {
	if i := slices.IndexFunc(Worlds, func(w World) bool { return w.Finale.Set == nil && w.ID == end }); i >= 0 {
		return Worlds[i].Name
	}
	return areaByID(end).Place
}

// showBriefing is the last stop before an area: its challenges, its scouts and
// the supplies it takes.
func (g *Game) showBriefing(a Area) {
	back := func() { g.showMap(a.ID) }
	m := &Menu{Kind: Briefing, Heading: a.Place, Area: a, back: back}
	// Whoever comes back or buys something finds the same button selected.
	again := func(key Key) {
		g.showBriefing(a)
		m := g.Screen.(*Menu)
		if i := m.with(key); !m.Buttons[i].Disabled {
			m.Selected = i
		}
	}
	short, why := g.Profile.Supplies < a.Supplies, textNeedSupply
	if missing := a.Supplies - g.Profile.Supplies; g.Profile.Gold < missing*SupplyPrice { // the way out
		free := Areas[0].Place
		if g.Profile.Locked() {
			free = g.Profile.Here().Finale.Place
		}
		why = fmt.Sprintf(textNoSupply, free)
	}
	// The row at the bottom: equipment, a scout, supplies and the way in, which takes the
	// room of whatever is missing.
	row := [...]Rect{{4, 380, 142, 96}, {150, 380, 130, 96}, {284, 380, 150, 96}}
	start := Rect{438, 380, 198, 96}
	if a.Supplies == 0 {
		start = Rect{284, 380, 352, 96}
	}
	if !a.Scoutable() {
		start = Rect{150, 380, 486, 96}
	}
	m.Buttons = []Button{
		{Label: textStart, Area: start, Disabled: short, Why: why, Do: func() { g.enter(a) }},
		{Label: textBack, Area: Corner, Do: back},
		{Label: textEquipment, Area: row[0], Key: KeyL, Do: func() {
			g.showEquipment(0, func() { again(KeyL) })
		}},
	}
	if a.Scoutable() {
		m.Buttons = append(m.Buttons, Button{Label: textHire, Area: row[1], Key: KeyY, Disabled: !g.canHire(a), Why: fmt.Sprintf(textNeedGold, ScoutPrice(a)), Do: func() {
			g.hire(a, func() { again(KeyY) })
		}})
	}
	helper, beside := HelperArea, Rect{464, 290, 160, 82}
	if g.Profile.mayEat(a) { // the plate stands above the way in
		if beside.W = 72; !WorldOf(a).Helped { // whoever helps needs all the room
			helper.W = 356
		}
		m.Plate = len(m.Buttons)
		m.Buttons = append(m.Buttons, Button{Label: textDish, Area: Rect{544, 290, 80, 82}, Do: func() {
			g.showDishes(func() {
				g.showBriefing(a)
				if m := g.Screen.(*Menu); g.Profile.Meal() == nil {
					m.Selected = m.Plate
				} else if !m.Buttons[0].Disabled {
					m.Selected = 0
				}
			})
		}})
	}
	if w := WorldOf(a); w.Helped && !a.Rescue {
		h, all := g.Profile.HelperFor(a), g.Profile.Helpers()
		m.Buttons = append(m.Buttons, Button{Label: h.Name, Area: helper, Key: KeyR, Disabled: len(all) < 2, Why: textOnlyHelper, Do: func() {
			g.Profile.Chosen[a.ID] = all[(slices.Index(all, h)+1)%len(all)].Key
			g.save()
			again(KeyR)
		}})
	}
	if g.Profile.BackDoor(a) {
		door := Button{Label: textBackDoor, Area: helper, Key: KeyR, Disabled: short, Why: why, Do: func() { g.startBehind(a) }}
		if WorldOf(a).Helped { // the helper stands there
			door.Area, door.Key = beside, NoKey
		}
		m.Behind = len(m.Buttons)
		m.Buttons = append(m.Buttons, door)
	}
	if a.Supplies > 0 {
		n := g.Profile.toBuy(a)
		label := textBuy
		if n > 1 {
			label = fmt.Sprintf(textBuyMore, n)
		}
		m.Buttons = append(m.Buttons, Button{Label: label, Area: row[2], Key: KeyX, Disabled: g.Profile.Gold < SupplyPrice, Why: fmt.Sprintf(textNeedGold, SupplyPrice), Do: func() {
			g.Profile.Gold -= n * SupplyPrice
			g.Profile.Supplies += n
			g.save()
			if n > 1 {
				g.tell(fmt.Sprintf(textBoughtMore, n))
			} else {
				g.tell(textBought)
			}
			again(KeyX)
			if g.Profile.Supplies == a.Supplies { // that was the last one missing
				g.Screen.(*Menu).Selected = 0
			}
		}})
		if i := m.with(KeyX); short && !m.Buttons[i].Disabled {
			m.Selected = i
		}
	}
	g.Screen = m
}

// HelperArea is where the helper stands on the briefing.
var HelperArea = Rect{16, 290, 440, 82}

// toBuy is how many supplies one press buys: all that are missing for the area,
// as far as the gold goes, or else a single one.
func (p *Profile) toBuy(a Area) int {
	return max(min(a.Supplies-p.Supplies, p.Gold/SupplyPrice), 1)
}

// SuppliesPrice is what the button for supplies takes.
func (p *Profile) SuppliesPrice(a Area) int { return p.toBuy(a) * SupplyPrice }

// with is the button that has a key.
func (m *Menu) with(key Key) int {
	return slices.IndexFunc(m.Buttons, func(b Button) bool { return b.Key == key })
}

// showTrophies lists the achievements of a world.
func (g *Game) showTrophies(w *World, spot string) {
	back := func() { g.showMap(spot) }
	m := &Menu{
		Kind: Trophies, Heading: textTrophies, World: w, back: back,
	}
	m.Buttons = []Button{{Label: textBack, Area: Corner, Do: back}}
	if g.Profile.won(w) {
		m.Buttons = append(m.Buttons, Button{
			Label: TextRush, Area: Rect{404, 0, 236, 72}, Key: KeyY, Disabled: !g.Profile.MayRush(w), Why: textRushShut,
			Do: func() { g.showRush(w, false, func() { g.showTrophies(w, spot) }) },
		})
		m.Selected = 1
	}
	g.Screen = m
}

func (g *Game) showOptions() {
	sound := "off"
	if g.Profile.Sound {
		sound = "on"
	}
	difficulty, other := textEasy, Normal
	if g.Profile.Difficulty == Normal {
		difficulty, other = textNormal, Easy
	}
	change := func(option func()) func() {
		return func() {
			option()
			g.save()
			selected := g.Screen.(*Menu).Selected
			g.showOptions()
			g.Screen.(*Menu).Selected = selected
		}
	}
	toggle := func(option *bool) func() { return change(func() { *option = !*option }) }
	m := &Menu{Kind: OptionList, Heading: textOptions, back: g.showTown}
	m.Buttons = []Button{
		{Label: "Sound: " + sound, Area: optionRow(0), Do: toggle(&g.Profile.Sound)},
		{Label: TextDifficulty + ": " + difficulty, Area: optionRow(1), Do: change(func() { g.Profile.Difficulty = other })},
		{Label: textPrototypes, Area: optionRow(2), Do: g.showPrototypes},
		{Label: textReset, Area: optionRow(4), Do: g.askReset},
		{Label: textBack, Area: Corner, Do: g.showTown},
	}
	if g.Profile.has(quietSeen) {
		all := "off"
		if g.Profile.ShowAll {
			all = "on"
		}
		m.Buttons = slices.Insert(m.Buttons, 3, Button{Label: TextShowEverything + ": " + all, Area: optionRow(3), Do: toggle(&g.Profile.ShowAll)})
	}
	g.Screen = m
}

// optionRow is the place of an option. One place stays free above the last one, which deletes everything.
func optionRow(i int32) Rect { return Rect{60, 80 + 79*i, 520, 74} }

// showPrototypes lists what is there to be tried before it gets its place in the game.
func (g *Game) showPrototypes() {
	why := textRoamShut
	if g.Profile.Gone() {
		why = textNotAlone
	}
	back := func() {
		g.showOptions()
		g.Screen.(*Menu).Selected = 2
	}
	m := &Menu{Kind: PrototypeList, Heading: textPrototypes, back: back}
	add := func(label string, do func()) { // a row for each, there is room for five
		m.Buttons = append(m.Buttons, Button{Label: label, Area: optionRow(int32(len(m.Buttons))), Disabled: !g.Profile.Duo(), Why: why, Do: do})
	}
	add(textRoam, g.showAcres)
	add(textRushTrial, func() { g.showRush(&Worlds[0], true, g.showPrototypes) })
	for i := range Modes {
		add(Modes[i].Name, func() { g.showArena(&Modes[i], g.showPrototypes) })
	}
	add(TextRaid, func() { g.showRaid(&Raids[0], true, g.showPrototypes) })
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: Corner, Do: back})
	g.Screen = m
}

// askReset makes sure that nobody deletes the saved game by accident. Cancel is
// selected and lies where the last tap was, so that a double tap does no harm.
func (g *Game) askReset() {
	back := func() {
		g.showOptions()
		m := g.Screen.(*Menu)
		m.Selected = slices.IndexFunc(m.Buttons, func(b Button) bool { return b.Label == textReset })
	}
	g.Screen = &Menu{
		Kind: ResetQuestion, Heading: textReset, back: back,
		ButtonList: ButtonList{Buttons: []Button{
			{Label: textCancel, Area: optionRow(4), Do: back},
			{Label: textErase, Area: optionRow(3), Do: g.reset},
			{Label: textBack, Area: Corner, Do: back},
		}},
	}
}
