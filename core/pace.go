package core

import (
	"regexp"
	"strconv"
	"time"
)

// The player fights in calm steps: everything the hero does takes longer than in the data of
// the skills, and does more. The foes keep the pace of the data. Pace is one number, so it
// can grow with the player later on.

// takes is how long something of d takes at the pace of the fighter: a move, a cooldown, or
// how long an effect works that the fighter has brought about.
func (f *Fighter) takes(d time.Duration) time.Duration { return paced(d, f.Pace) }

func paced(d time.Duration, pace int) time.Duration {
	if pace == 0 {
		return d
	}
	return d * 100 / time.Duration(pace)
}

// might is what a number of HP in the data of a skill is worth when the fighter uses it.
func (f *Fighter) might(n int) int {
	if f.Might == 0 {
		return n
	}
	return n * f.Might / 100
}

// todo returns e with the numbers of the fighter.
func (f *Fighter) todo(e Effect) todo {
	switch {
	case e.Do == doDamage, e.Do == doHeal, e.Do == doTake, e.Do == doSell, e.Do == doLoseHP,
		e.Do == doApply && e.Status == Shield:
		e.Amount = f.might(e.Amount)
	}
	return todo{Effect: e}
}

// A number in the text of a skill counts seconds, HP or something that the pace does not
// change: percent, energy, stacks, and the HP of an effect that works every second.
var (
	secondsIn = regexp.MustCompile(`\b(\d+) seconds?\b`)
	numberIn  = regexp.MustCompile(`\b\d+(%| energy| HP each second| HP every second|( more)? (Poison|Burn|Bleed|Rage|Hex|Cracked|Decoys?|Helpers?|wolves|drones|poison|burn|rage|debuffs?|charges)| more energy| more for each point| seconds)?`)
)

// heroic rewrites the text of a skill or a gem, so that it says what the skill does in the
// hands of the player.
func heroic(text string) string {
	text = secondsIn.ReplaceAllStringFunc(text, func(s string) string {
		n, _ := strconv.Atoi(secondsIn.FindStringSubmatch(s)[1])
		return strconv.Itoa(int(paced(time.Duration(n)*time.Second, heroPace).Round(time.Second)/time.Second)) + " seconds"
	})
	return numberIn.ReplaceAllStringFunc(text, func(s string) string {
		n, err := strconv.Atoi(s)
		if err != nil { // with a word that says what it counts
			return s
		}
		return strconv.Itoa(n * heroMight / 100)
	})
}
