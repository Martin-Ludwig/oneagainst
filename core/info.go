package core

import (
	"fmt"
	"slices"
	"strings"
	"time"
)

// Info is the screen that explains a skill: what it does, and every word in that
// which has rules of its own. The words come from the data of the skill, so a new
// one is explained without doing anything.
type Info struct {
	ButtonList
	Skill *Skill // as the player can use it now
	Facts []Fact // energy, time and cooldown
	Terms []Term // on the page
	Page  int

	terms []Term
	back  func()
}

// Fact is something about a skill that has a sign: the Key is that of its term, or termLoad.
type Fact struct{ Key, Text string }

// Term is a word that needs an explanation: a status, or something else with a Key.
type Term struct {
	Key    string
	Status Status
	Name   string
	Text   string
	Most   string // how much of a status there can be
}

// The words besides the statuses.
const (
	termCombo     = "combo"
	termLink      = "link"
	termFollow    = "follow"
	termPassive   = "passive"
	termLasting   = "lasting"
	termInterrupt = "interrupt"
	termEarly     = "early"
	termBig       = "big"
	termDebuff    = "debuff"
	termBuff      = "buff"
	termEnergy    = "energy"
	termCooldown  = "cooldown"
	termCharges   = "charges"
	termLoad      = "load" // has only a sign
)

// What in the data of a skill calls for which word. The empty ones explain
// themselves, or are about a status that is explained anyway.
var (
	effectTerms = map[string]string{
		doDamage: "", doHeal: "", doApply: "", doConsume: "", doLoseHP: "", doModify: "",
		doInterrupt: termInterrupt, doCleanse: termDebuff, doStrip: termBuff, doTake: termBuff,
		doGainEnergy: termEnergy, doDrainEnergy: termEnergy, doSpeedCooldowns: termCooldown,
	}
	conditionTerms = map[string]string{
		isHas: "", isHPBelow: "", isFoeBigMove: termBig, isEarly: termEarly, isEnergy: termEnergy,
	}
	triggerTerms = map[string]string{
		onAlways: "", onInterval: "", onFightStart: "", onAutoHit: "", onHitTaken: "", onLowHP: "",
		onEarlyFinish: termEarly, onInterrupt: termInterrupt,
	}
)

const termsPerPage = 4

// infoArea is where the button lies that explains what is described.
var infoArea = Rect{4, 292, 72, 72}

// infoButton explains s and comes back to the screen it is on.
func (g *Game) infoButton(s *Skill) Button {
	return Button{Label: textInfo, Area: infoArea, Key: KeyY, Do: func() {
		from := g.Screen
		g.showInfo(s, func() { g.Screen = from })
	}}
}

func (g *Game) showInfo(s *Skill, back func()) {
	v := g.Profile.View(s)
	m := &Info{Skill: v, Facts: v.facts(), terms: v.terms(g.Profile.lore()), back: back}
	m.layout()
	g.Screen = m
}

// Pages is the number of pages to look through.
func (m *Info) Pages() int { return max((len(m.terms)+termsPerPage-1)/termsPerPage, 1) }

func (m *Info) turn(pages int) {
	m.Page = (m.Page + pages + m.Pages()) % m.Pages()
	m.layout()
}

func (m *Info) layout() {
	first := m.Page * termsPerPage
	m.Terms = m.terms[first:min(first+termsPerPage, len(m.terms))]
	m.Buttons = append([]Button{{Label: textBack, Area: Corner, Do: m.back}}, pageButtons(m.Pages(), m.turn)...)
}

// Update handles one frame of input. The key that opened the screen closes it too.
func (m *Info) Update(in Input, _ time.Duration) {
	if in.Back || in.Key == KeyY {
		m.back()
		return
	}
	m.press(in)
}

// facts says in words what s costs, how long it takes and how long it rests.
func (s *Skill) facts() []Fact {
	var out []Fact
	switch energy := s.Energy(); {
	case energy > 0:
		out = append(out, Fact{termEnergy, fmt.Sprintf(textGives, energy)})
	case energy < 0:
		out = append(out, Fact{termEnergy, fmt.Sprintf(textCosts, -energy)})
	}
	if s.Instant() {
		out = append(out, Fact{termLoad, textAtOnce})
	} else {
		out = append(out, Fact{termLoad, fmt.Sprintf(textLoads, s.Loads().Seconds())})
	}
	if s.Cooldown > 0 {
		out = append(out, Fact{termCooldown, fmt.Sprintf(textRests, s.Rests().Seconds())})
	}
	return out
}

// terms are the words to explain, in the order in which s uses them. l is what the
// player knows.
func (s *Skill) terms(l lore) []Term {
	var out []Term
	add := func(t Term) {
		if t.Name != "" && !slices.ContainsFunc(out, func(o Term) bool { return o.Name == t.Name }) {
			out = append(out, t)
		}
	}
	word := func(key string) { add(explain(key, l)) }
	status := func(st Status) { add(st.explain()) }
	condition := func(c *Condition) {
		if c != nil {
			status(c.Status)
			word(conditionTerms[c.Is])
		}
	}
	effects := func(all []Effect) {
		for _, e := range all {
			status(e.Status)
			if e.Per != nil {
				status(e.Per.Status)
			}
			word(effectTerms[e.Do])
			if e.Stat == statGate {
				word(termEarly)
			}
		}
	}

	if len(s.Stages) > 1 {
		word(termCombo)
	}
	for i := range s.Stages {
		effects(s.Stages[i].Effects)
		for _, b := range s.Stages[i].Bonus {
			condition(&b.If)
			effects(b.Effects)
		}
	}
	if s.Charges > 1 {
		word(termCharges)
	}
	for i := range s.Stages {
		if k := s.Stages[i].Link; k != nil {
			word(termLink)
			condition(&k.If)
			effects(k.Effects)
		}
	}
	passive := func(p *Passive, kind string) {
		if p != nil {
			word(kind)
			word(triggerTerms[p.Trigger])
			condition(p.If)
			effects(p.Effects)
		}
	}
	passive(s.Passive, termPassive)
	passive(s.Lasting, termLasting)
	for i := range s.Stages {
		if f := s.Stages[i].Follow; f != nil {
			word(termFollow)
			condition(f.If)
			effects(f.Effects)
		}
	}
	return out
}

// explain is the term for a key, an empty one if there is none.
func explain(key string, l lore) Term {
	t := Term{Key: key, Name: termTexts[key].name, Text: termTexts[key].text}
	if key == termDebuff { // which ones
		var names []string
		for _, s := range cleanseOrder {
			if l[s] {
				names = append(names, s.Name())
			}
		}
		if len(names) > 0 {
			t.Text = fmt.Sprintf(textDebuffs, strings.Join(names, ", "))
		}
	}
	return t
}

// explain says what a status does, with the numbers of its rule.
func (s Status) explain() Term {
	if s == noStatus {
		return Term{}
	}
	r := &statusRules[s]
	t := Term{Key: r.key, Status: s, Name: s.Name()}
	n, most := r.amount, r.most
	if s == Hex {
		n = n * heroMight / 100
	}
	switch {
	case s == Shield:
		most = most * heroMight / 100
	case r.clock == timed:
		most = most * 100 / heroPace
	}
	t.Text = strings.NewReplacer(
		"{hp}", fmt.Sprint(r.tick), "{every}", fmt.Sprint(r.every.Seconds()),
		"{time}", fmt.Sprint(paced(r.lasts, heroPace).Seconds()), "{n}", fmt.Sprint(n),
	).Replace(statusTexts[s])
	switch {
	case r.clock == timed:
		t.Most = fmt.Sprintf(textMostTime, most)
	case r.most > 1:
		t.Most = fmt.Sprintf(textMost, most)
	}
	return t
}

// AllTerms are the words of s for somebody who knows every effect.
func AllTerms(s *Skill) []Term {
	var all lore
	for i := range all {
		all[i] = true
	}
	return s.terms(all)
}
