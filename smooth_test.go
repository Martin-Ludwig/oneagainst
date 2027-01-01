package main

import (
	"image/color"
	"testing"
)

// painted makes a canvas from rows of letters: one color for each letter.
func painted(rows ...string) canvas {
	c := newCanvas(len(rows[0]), len(rows))
	for y, row := range rows {
		for x, r := range row {
			c.pix[y*c.w+x] = map[rune]color.RGBA{'.': {A: 255}, '#': {R: 255, G: 255, B: 255, A: 255}}[r]
		}
	}
	return c
}

func TestSmoothingOnlyTouchesSlantedEdges(t *testing.T) {
	straight := painted("####", "####", "....", "....")
	smooth, plain := straight.smoothed(), straight.doubled()
	for i := range plain.pix {
		if smooth.pix[i] != plain.pix[i] {
			t.Fatalf("a straight edge changed at %d", i)
		}
	}
	stairs := painted("#.....", "##....", "###...", "####..", "#####.", "######")
	smooth, plain = stairs.smoothed(), stairs.doubled()
	greys := 0
	for i := range plain.pix {
		if smooth.pix[i] != plain.pix[i] {
			greys++
		}
	}
	if greys == 0 {
		t.Error("the stairs are still there")
	}
}

// A road that opens lies exactly above the same road while it is shut.
func TestASmoothMapKeepsItsParts(t *testing.T) {
	c := newCanvas(mapWide, mapOpen+mapLand)
	green, sand, sign := color.RGBA{G: 160, A: 255}, color.RGBA{R: 240, G: 220, B: 160, A: 255}, color.RGBA{R: 200, A: 255}
	for i := range mapLand * c.w {
		c.pix[i] = green
	}
	c.pix[(mapLand+3)*c.w+5] = sign
	for x := 40; x < 90; x++ {
		for d := range 6 {
			c.pix[(mapOpen+x+d)*c.w+x] = sand
		}
	}
	m := mapCanvas(c)
	if m.w != mapFine*c.w || m.h != mapFine*c.h {
		t.Fatalf("%d x %d", m.w, m.h)
	}
	if got := m.pix[(mapLand+3)*mapFine*m.w+5*mapFine]; got != sign {
		t.Errorf("the small picture turned to %v", got)
	}
	if got := m.pix[(mapOpen+63)*mapFine*m.w+60*mapFine]; got != sand {
		t.Errorf("the open road is %v", got)
	}
	if got := m.pix[(mapOpen+20)*mapFine*m.w+60*mapFine]; got.A != 0 {
		t.Errorf("beside the road lies %v", got)
	}
	if fine := newCanvas(2*mapWide, 10); &mapCanvas(fine).pix[0] != &fine.pix[0] {
		t.Error("a map that is fine already was changed")
	}
}

func TestSoftThingsStandWhereTheyStood(t *testing.T) {
	sheet := newCanvas(80, 40)
	for y := range 20 {
		for x := range 16 {
			sheet.pix[(y+4)*sheet.w+x+8] = color.RGBA{R: 200, G: 100, B: 40, A: 255}
		}
	}
	stands := []stand{{u: 8, v: 4, w: 16, h: 20, left: -8, top: -20, k: 0.3}, {u: 8, v: 4, w: 16, h: 20, left: -8, top: -20, k: 0.9}}
	out, soft := softened(sheet, stands)
	if len(soft) != 1 {
		t.Fatalf("%d soft things, want only the far one", len(soft))
	}
	o := soft[0]
	if o.left != -8-bleed || o.top != -20-bleed || o.w != 16+2*bleed || o.h != 20+2*bleed {
		t.Errorf("it moved: %+v", o)
	}
	at := func(x, y int) color.RGBA { return out.pix[(int(o.v)+y)*out.w+int(o.u)+x] }
	if c := at(bleed+8, bleed+10); c.A < 200 || c.R < 195 || c.R > 205 {
		t.Errorf("its middle is %v", c)
	}
	if c := at(bleed-2, bleed+10); c.A == 0 || c.A > 200 || c.R < 190 {
		t.Errorf("its edge is %v, want half of it and no darker color", c)
	}
	if stands[0].left != -8 {
		t.Error("the things of the place were changed")
	}
}

// Whoever hides somebody on the free map is in the sheet, and they stand from back to front.
func TestThingsOfTheFreeMap(t *testing.T) {
	for i, s := range acresThings {
		if s[0] < 0 || int(s[0]) >= len(acresKinds) {
			t.Fatalf("thing %d is of kind %d", i, s[0])
		}
		if i > 0 && s[2] < acresThings[i-1][2] {
			t.Fatalf("thing %d stands behind the one before it", i)
		}
	}
}
