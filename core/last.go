package core

import "time"

// The rules on board of the third ship: the Correction on every deck, and what the
// Dictionary, the Pointer and the ship's voice do. Their numbers are in content_last.go.

// Correction cuts in half what a hit of the heroes does above a limit. It is the rule of
// the place, so it sees every foe of a run.
type Correction struct {
	noTrick
	Above    int           // the limit, shown on the sign at the edge
	Old, New int           // the last corrected hit: struck through and beside it, 0 before the first
	Since    time.Duration // that one
	Marked   bool          // a pressed skill was corrected in this fight
}

func newCorrection() Trick     { return &Correction{Above: correctsAbove} }
func newLastCorrection() Trick { return &Correction{Above: correctsLast} }

func (c *Correction) Begin(*Bout) { c.Old, c.New, c.Since, c.Marked = 0, 0, 0, false }

// Weigh rounds a half up.
func (c *Correction) Weigh(_ *Bout, m Blow) int {
	if m.Theirs || m.Damage <= c.Above {
		return m.Damage
	}
	return c.Above + (m.Damage-c.Above+1)/2
}

func (c *Correction) Pass(b *Bout) bool {
	c.Since += b.Dt
	return false
}

func (c *Correction) Feel(b *Bout, m Blow) {
	if m.Damage >= m.Raw {
		return
	}
	c.Old, c.New, c.Since = m.Raw, m.Damage, 0
	c.Marked = c.Marked || m.Pressed
	if b.Once(correctedKey, textCorrected) {
		b.Foe.silent = TwistShown // the second line waits for the first
		b.Say(textManySmall)
	}
}

func (c *Correction) Won(b *Bout) {
	if !c.Marked {
		b.Count(smallKey)
	}
}

// Dictionary opens at a skill that costs energy, which is free for a moment.
type Dictionary struct {
	noTrick
	Skill  int           // the button that glows, 0 if none
	Letter string        // large on the page, the first one of that skill
	Left   time.Duration // of the offer
	Turned time.Duration // since it last turned a page, with or without an offer
	clock  time.Duration
}

func newDictionary() Trick { return &Dictionary{Turned: time.Hour} }

func (d *Dictionary) Pass(b *Bout) bool {
	d.Turned += b.Dt
	if d.Skill > 0 {
		d.Left = max(d.Left-b.Dt, 0)
		switch c := b.Skill(d.Skill); {
		case !c.Free: // it was used
			d.close(b)
		case d.Left == 0 && !b.Heroes.Charging(d.Skill): // one that was begun in time stays free
			d.close(b)
		}
	}
	if d.clock += b.Dt; d.clock < wordEvery {
		return false
	}
	d.clock -= wordEvery
	d.close(b)
	d.Turned = 0
	var fit []int
	for i := 1; i < len(b.Heroes.Chains); i++ {
		c := b.Skill(i)
		if !c.Empty && !c.Rests && c.Sold == 0 && c.Taped == 0 && c.Shut == 0 && c.Next().Energy < 0 && c.Cooldown <= WordFree {
			fit = append(fit, i)
		}
	}
	if len(fit) > 0 {
		d.Skill, d.Left = fit[b.Rng.IntN(len(fit))], WordFree
		c := b.Skill(d.Skill)
		c.Free, d.Letter = true, string([]rune(c.Skill.Name)[:1])
	}
	return false
}

func (d *Dictionary) Feel(b *Bout, m Blow) {
	if d.Skill > 0 && m.Pressed && m.Index == d.Skill {
		if m.Damage > 0 {
			b.Say(textInterject)
		}
		d.close(b)
	}
}

func (d *Dictionary) Won(b *Bout) { d.close(b) }

// close takes the offer back.
func (d *Dictionary) close(b *Bout) {
	if d.Skill > 0 {
		b.Skill(d.Skill).Free = false
	}
	d.Skill, d.Letter, d.Left = 0, "", 0
}

// Pointer points at one of the four skills. That one, or two others, knock off his glasses.
type Pointer struct {
	noTrick
	At     int           // the button he points at, 0 if none
	Left   time.Duration // of the pointing
	Others int           // other skills that have landed meanwhile
	Off    Pause         // the glasses are down and his bar stands
	clock  time.Duration
}

func newPointer() Trick { return &Pointer{} }

func (p *Pointer) Pass(b *Bout) bool {
	if p.At > 0 {
		if p.Left = max(p.Left-b.Dt, 0); p.Left == 0 {
			p.At = 0
		}
	}
	if p.clock += b.Dt; p.clock >= pointsEvery {
		p.clock -= pointsEvery
		var fit []int
		for i := 1; i < len(b.Heroes.Chains); i++ {
			if c := b.Skill(i); !c.Empty && !c.Rests {
				fit = append(fit, i)
			}
		}
		if len(fit) > 0 {
			p.At, p.Left, p.Others = fit[b.Rng.IntN(len(fit))], PointsStays, 0
		}
	}
	return p.Off.Pass(b.Dt)
}

func (p *Pointer) Feel(b *Bout, m Blow) {
	if p.At == 0 || !m.Pressed {
		return
	}
	if m.Index != p.At {
		if p.Others++; p.Others < OtherSkills {
			return
		}
	}
	p.At, p.Left, p.Off = 0, 0, Pause(GlassesOff)
	b.Count(glassesKey)
	b.Say(textMyGlasses)
}

func (p *Pointer) Won(*Bout) { p.At, p.Left, p.Off = 0, 0, 0 }

// Figurehead is the voice of the ship. At a third of her HP the fight stops, she asks to be
// answered and breaks off, and with that the heroes have won.
type Figurehead struct {
	noTrick
	Arguing bool          // the fight stands still, two buttons are there
	Left    time.Duration // until she goes on alone
	Answers int
	Closing bool // her last sentence is on its way
}

func newFigurehead() Trick { return &Figurehead{} }

// Begin keeps her from falling below the third, whatever hits her.
func (f *Figurehead) Begin(b *Bout) { b.Foe.floor = int(float64(b.Foe.MaxHP) * lastWordAt) }

func (f *Figurehead) Offers() []string {
	switch {
	case f.Closing:
		return []string{""} // nobody can answer her last sentence
	case f.Arguing:
		return []string{textYouAreRight, textYouAreWrong}
	}
	return nil
}

func (f *Figurehead) Pass(b *Bout) bool {
	switch {
	case !f.Arguing:
		if b.Foe.HP > b.Foe.floor {
			if 3*b.Foe.HP <= 2*b.Foe.MaxHP {
				b.Say(textWrongSide)
			}
			return false
		}
		f.Arguing, f.Left = true, LastWordWaits
		b.Empty()
		f.say(b, textNeverLost)
	case !f.Closing:
		if f.Left = max(f.Left-b.Dt, 0); f.Left == 0 {
			f.close(b)
		}
	case len(b.Foe.saying) == 0 && b.Foe.silent == 0: // her last sentence was read
		b.Win()
	}
	return true
}

func (f *Figurehead) Pressed(b *Bout, i int) {
	if !f.Arguing || f.Closing {
		return
	}
	f.say(b, []string{textCorrect, textMyReasons}[i])
	f.Left = LastWordWaits
	if f.Answers++; f.Answers == lastAnswers {
		f.close(b)
	}
}

// say lets her speak at once, whatever still waits to be read.
func (f *Figurehead) say(b *Bout, line string) {
	b.Foe.saying, b.Foe.silent = nil, 0
	b.Say(line)
}

func (f *Figurehead) close(b *Bout) {
	f.Closing, f.Left = true, 0
	b.Say(textWhyNobody)
}

func (f *Figurehead) Won(*Bout) { f.Arguing = false }
