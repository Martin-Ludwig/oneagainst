package main

import (
	"bytes"
	"encoding/binary"
	"math"
	"math/rand/v2"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// speaker plays a sound whenever a move takes effect. The sounds are computed
// when they are first needed, so the game needs no audio files and leaves the
// audio device alone while the sound is off.
type speaker struct {
	ready     bool
	hits      [voices]rl.Sound
	finishers [voices]rl.Sound
	kick      rl.Sound
	miss      rl.Sound

	hero, foe core.Landing // what was heard last
}

// The voices of the moves: the blade, a spell and one that heals.
const (
	steel = iota
	spell
	life
	voices
)

func voice(m *core.Move) int {
	switch {
	case m.Heals():
		return life
	case m.Cast:
		return spell
	}
	return steel
}

func (s *speaker) open() {
	rl.InitAudioDevice()
	s.ready = true
	s.kick = newSound(tone{from: 320, to: 90, seconds: 0.12, noise: 0.7})
	s.miss = newSound(tone{from: 700, to: 500, seconds: 0.14, noise: 0.95})
	s.hits[steel] = newSound(tone{from: 420, to: 160, seconds: 0.09, noise: 0.5})
	s.hits[spell] = newSound(tone{from: 180, to: 460, seconds: 0.16, noise: 0.1})
	s.hits[life] = newSound(tone{from: 900, to: 300, seconds: 0.11, noise: 0.35})
	s.finishers[steel] = newSound(tone{from: 260, to: 45, seconds: 0.42, noise: 0.55})
	s.finishers[spell] = newSound(tone{from: 90, to: 520, seconds: 0.45, noise: 0.3})
	s.finishers[life] = newSound(tone{from: 700, to: 80, seconds: 0.48, noise: 0.25})
}

func (s *speaker) close() {
	if s.ready {
		rl.CloseAudioDevice()
	}
}

// play makes everything heard that happened in the last update.
func (s *speaker) play(g *core.Game) {
	if !g.Profile.Sound {
		return
	}
	if !s.ready {
		s.open()
	}
	switch screen := g.Screen.(type) {
	case *core.Run:
		s.follow(&screen.Hero, &screen.Enemy.Fighter)
	case *core.Training:
		s.follow(&screen.Hero, &screen.Dummy)
	default:
		s.hero, s.foe = core.Landing{}, core.Landing{}
	}
}

func (s *speaker) follow(hero, foe *core.Fighter) {
	heard := func(last *core.Landing, now core.Landing, pitch, volume float32) {
		fresh := now.Move != nil && (now.Move != last.Move || now.Age < last.Age)
		*last = now
		if !fresh {
			return
		}
		sound := s.hits[voice(now.Move)]
		switch {
		case now.Missed:
			sound = s.miss
		case now.Move.Interrupts():
			sound = s.kick
		case now.Move.Big:
			sound = s.finishers[voice(now.Move)]
		}
		rl.SetSoundPitch(sound, pitch*(1.08-0.22*weightOf(now))) // a heavy hit sounds deeper
		rl.SetSoundVolume(sound, volume)
		rl.PlaySound(sound)
	}
	heard(&s.hero, hero.Last, 1, 0.8)
	heard(&s.foe, foe.Last, 0.7, 0.45) // the foe sounds lower and further away
}

// tone describes a sound that slides from one pitch to another and fades out.
type tone struct {
	from, to float64 // Hz
	seconds  float64
	noise    float64 // share of noise, from 0 to 1
}

// newSound computes t as a WAV file in memory and loads it.
func newSound(t tone) rl.Sound {
	const rate = 22050
	samples := make([]int16, int(t.seconds*rate))
	phase := 0.0
	for i := range samples {
		at := float64(i) / float64(len(samples))
		phase += 2 * math.Pi * t.from * math.Pow(t.to/t.from, at) / rate
		value := (1-t.noise)*math.Sin(phase) + t.noise*(2*rand.Float64()-1)
		attack := min(float64(i)/40, 1) // no click at the start
		samples[i] = int16(value * attack * math.Pow(1-at, 2) * 0.8 * math.MaxInt16)
	}

	size := uint32(2 * len(samples))
	var wav bytes.Buffer
	for _, part := range []any{
		[]byte("RIFF"), 36 + size, []byte("WAVEfmt "),
		uint32(16), uint16(1), uint16(1), uint32(rate), uint32(2 * rate), uint16(2), uint16(16),
		[]byte("data"), size, samples,
	} {
		binary.Write(&wav, binary.LittleEndian, part) // a buffer never fails
	}
	wave := rl.LoadWaveFromMemory(".wav", wav.Bytes(), int32(wav.Len()))
	defer rl.UnloadWave(wave)
	return rl.LoadSoundFromWave(wave)
}
