package core

// From the end of one act to that of another the ship is gone. The heroes travel with the
// Post Boat then, and spend their evenings wherever the round table stands.

const (
	shipTaken = "part_payment"     // the scene that takes it away
	shipBack  = "one_friend_short" // the one that brings it back
	baronBack = "fifteen_plates"   // the one that brings the Baron back, who has stayed in its place

	textPostBoat = "Post Boat"
	textOurShip  = "Tiebreaker"

	onTheBranch = "piggy_in_the_gutter" // the table before there is a room for it
	inTheRoom   = "piggy_evening_room"  // the nursery, from then on
)

// Shipless reports whether the ship is gone.
func (p *Profile) Shipless() bool { return p.has(shipTaken) && !p.has(shipBack) }

// lent reports whether the Baron stays behind in place of the ship. Nobody hears him at the
// table meanwhile.
func (p *Profile) lent() bool { return p.has(shipBack) && !p.has(baronBack) }

// awayFromHome is the picture of an evening without the ship.
func (p *Profile) awayFromHome() string {
	if p.has(piggyVisits[0].Key) {
		return inTheRoom
	}
	return onTheBranch
}

// Title is what a spot is called for this player: where the ship lands, there is another boat
// as long as it is gone.
func (p *Profile) Title(s *Spot) string {
	if s.Name == textOurShip && p.Shipless() {
		return textPostBoat
	}
	return s.Title()
}
