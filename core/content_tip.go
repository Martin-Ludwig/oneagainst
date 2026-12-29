package core

// What the tips after a defeat say, see tip.go.
const (
	TextTip       = "Tip"
	textTipSkill  = "A new skill for your %s waits under Equipment"
	textTipGem    = "The smith in Highbough can add a gem to your %s"
	textTipShards = "The trader in Highbough sells what you need for a gem in your %s"
	textTipStone  = "The trader in Highbough has a gem for %d Favours"
	textTipSmith  = "The smith in Highbough can improve your %s for %d gold and %d scrap"
	textTipRaise  = "The smith in Highbough can raise your %s to %s"
	textTipMould  = "The mould under Equipment is still empty"
	textTipSave   = "With %d more gold the smith in Highbough can improve your %s"
)

// tipOrder is which piece a tip speaks of first when several lack the same: what keeps the
// heroes alive comes before what hits.
var tipOrder = [len(Pieces)]int{3, 1, 2, 4, 0}
