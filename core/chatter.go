package core

// Once in every trip through the first worlds the two say something while the next foe steps
// up. It changes nothing: it is there so that one gets to know them in the fights as well.

// chatter is what one of them says, and the answer.
type chatter [2]string

// chatAt is the fight of a trip in which they talk. By then everybody knows what the place is
// about, and the boss is still far away.
const chatAt = 4

// chatKey counts how often they did.
const chatKey = "chatter"

// chats are those that fit now, nil if nobody feels like it.
func (p *Profile) chats() []chatter {
	switch {
	case p.alone():
		return chatsAlone
	case !p.Together() || p.shake().Averse || !p.saw(twoLists):
		return nil
	}
	return chatsTogether
}

// chat says the next of them.
func (r *Run) chat() {
	p := &r.game.Profile
	if r.Stage != chatAt || r.venture != nil || r.Passes() || r.Behind || r.Enemy.Boss || r.Hush() > 0 || r.Twist.Shown() {
		return
	}
	w := WorldOf(r.Area)
	if w == nil || w.ID != "green" && w.ID != "dusk" && w.ID != "low" {
		return
	}
	all := p.chats()
	if len(all) == 0 {
		return
	}
	c := all[p.Counts[chatKey]%len(all)]
	if p.Counts == nil {
		p.Counts = map[string]int{}
	}
	p.Counts[chatKey]++
	r.say(c[0])
	r.Twist.then = c[1]
}
