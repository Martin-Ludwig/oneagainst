package main

// pace notices when the device is too slow for all the light and mist, and
// takes some of it away. If that does not help, it was not the reason: a phone
// that saves its battery shows 30 pictures a second whatever they cost. Then
// everything stays.
type pace struct {
	less    int // 1: no glow in the ground and nothing close to the eye, 2: no rays and mist either
	seconds float32
	frames  int
	before  float32 // seconds for a picture before something was taken away
	settled bool
}

// tick is told how long each picture of a fight took.
func (p *pace) tick(dt float32) {
	if p.settled || dt > 0.25 { // nobody was looking
		return
	}
	p.seconds += dt
	p.frames++
	if p.seconds < 3 {
		return
	}
	took := p.seconds / float32(p.frames)
	p.seconds, p.frames = 0, 0
	if p.before > 0 && took > p.before*0.85 {
		p.less--
		p.settled = true
		return
	}
	p.before = 0
	if took > 1.0/40 && p.less < 2 {
		p.before = took
		p.less++
	}
}
