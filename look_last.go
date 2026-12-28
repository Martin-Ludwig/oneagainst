package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "last" looks. Its rules lie in core/last.go.

func init() {
	base := scenery{
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 236, B: 206, A: 255}},
		},
		night: rl.Color{R: 60, G: 66, B: 110, A: 255},
		rays:  [2]float32{0.3, 0.45},
	}
	emptyDeck := base
	emptyDeck.layers, emptyDeck.stands = "emptydeck", emptydeckStands
	emptyDeck.flower, emptyDeck.tufts = "buoy", "grass"
	lectureHall := base
	lectureHall.layers, lectureHall.stands = "lecture", lectureStands
	lectureHall.flower, lectureHall.tufts = "candle", "floss"
	theBow := base
	theBow.layers, theBow.stands = "bow", bowStands
	theBow.flower, theBow.tufts = "lamp", "buoy"

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Empty Deck": emptyDeck, "The Lecture Hall": lectureHall, "The Bow": theBow,
		},
		icons: map[string]string{
			"dictionary_turn_the_page": "deck_word", "dictionary_long_entry": "deck_strike",
			"pointer_tap_tap": "lecture_glasses", "pointer_hard_question": "lecture_chalk",
			"actually_red_note": "deck_footnote", "actually_raised_finger": "lecture_answer",
		},
		looks: map[string]look{
			"Footnote": white("footnote"), "Longest Footnote": white("footnote_big"),
			"Life Ring":          white("lifering"),
			"Most Patient Chair": white("deckchair"), "Quietest Yes-Bird": white("yesbird_big"),
			"Chalk": white("chalk"), "Squeakiest Chalk": white("chalk_big"),
			"The Dictionary": white("dictionary"), "The Pointer": white("pointer"), "Actually": white("actually"),
		},
		rings: map[string]float32{"dictionary": 113, "pointer": 113, "actually": 113, "lifering": 113}, // wide ones need a bigger ring
		hangs: map[string]rl.Vector2{"half_pencil": {X: 580, Y: 172}},                                  // on the wall of the galley, see art/galley.py
		steps: []mapStep{{"ships", "lastword", "map_ships_1"}},
	}.join()
}
