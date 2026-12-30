package core

// A guard is one more foe between two fights of a run, called by a rule of the place. It is
// no fight of the way: what comes next is what would have come without it. The numbers are in
// content_cabinet.go.

// caller is a rule of a place that may call a guard once a foe has fallen. It is asked once
// after every fight that a guard may follow, so it can count and forget.
type caller interface{ calls(r *Run) bool }

// guarded decides after a fight whether a guard steps up before the next one. Nobody comes
// after another guard, before the boss, or too often in a run.
func (r *Run) guarded() bool {
	if r.Guard || r.Guards == guardsMost || r.Stage >= r.Area.Stages-1 {
		return false
	}
	for _, t := range r.place {
		if t, ok := t.(caller); ok && t.calls(r) {
			return true
		}
	}
	return false
}

// callGuard lets the guard step up in place of the next foe.
func (r *Run) callGuard() {
	r.called, r.Guard = false, true
	r.Guards++
	r.Turn++  // so that the screen shows somebody new
	r.Stage-- // it is counted again
	r.nextStage()
}

// watchman is who comes: one of those who live here, with less HP.
func (r *Run) watchman() EnemyKind {
	k := r.another(r.Area.Enemies)
	k.HP = k.HP * guardHP / 100
	return k
}
