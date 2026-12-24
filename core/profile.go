package core

import (
	"encoding/json"
	"log"
)

// Profile is everything that stays between runs.
type Profile struct {
	Rank       int  `json:"rank"`
	XP         int  `json:"xp"` // towards the next rank
	Gold       int  `json:"gold"`
	Supplies   int  `json:"supplies"`
	Points     int  `json:"points"` // talent points, spent on upgrades later
	AutoAttack bool `json:"autoAttack"`
	Sound      bool `json:"sound"` // off unless the player turns it on
}

// Store keeps the saved game. Every platform brings its own.
type Store interface {
	Load() ([]byte, error)
	Save([]byte) error
}

// NextRankXP is the experience needed to leave the current rank.
func (p Profile) NextRankXP() int {
	return min(rankXPBase+(p.Rank-1)*rankXPPerRank, rankXPMax)
}

func (p *Profile) addXP(xp int) {
	p.XP += xp
	for p.XP >= p.NextRankXP() {
		p.XP -= p.NextRankXP()
		p.Rank++
	}
}

// loadProfile returns the saved profile, or a new one if there is none.
func loadProfile(s Store) Profile {
	fresh := Profile{Rank: 1}
	if s == nil {
		return fresh
	}
	data, err := s.Load()
	if err != nil || len(data) == 0 {
		return fresh
	}
	p := fresh
	if err := json.Unmarshal(data, &p); err != nil {
		log.Printf("saved game is unreadable, starting over: %v", err)
		return fresh
	}
	return p
}

func saveProfile(s Store, p Profile) {
	if s == nil {
		return
	}
	data, err := json.Marshal(p)
	if err == nil {
		err = s.Save(data)
	}
	if err != nil {
		log.Printf("saving the game: %v", err)
	}
}
