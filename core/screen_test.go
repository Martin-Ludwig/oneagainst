package core

import (
	"testing"
)

func TestDummyLoadsABigMove(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textTraining)
	tr := g.Screen.(*Training)
	for range 2 {
		wait(g, dummyPause)
		if !tr.Dummy.LoadsBig() {
			wait(g, dummySwing.Stages[0].Time)
		}
		if !tr.Dummy.LoadsBig() {
			t.Fatal("the dummy does not strike")
		}
		tap(t, g, "Kick")
		if tr.Dummy.Bar.Move != nil {
			t.Error("the swing cannot be interrupted")
		}
		wait(g, tr.Hero.Chains[kick].Cooldown)
	}
	tr.Hero.HP = 1
	wait(g, 2*dummyPause)
	if !tr.Hero.Alive() {
		t.Error("nobody should fall in the training")
	}
}

// beat wins the run at once.
func beat(t *testing.T, g *Game, area int) *Run {
	t.Helper()
	g.startRun(Areas[area])
	r := g.Screen.(*Run)
	r.Stage = r.Area.Stages - 1
	r.nextStage()
	if r.Speaking() {
		r.heard()
	}
	r.Enemy.HP = 0
	wait(g, continueAfter+2*frame)
	if r.Outcome != Won {
		t.Fatal("the run is not won")
	}
	return r
}

// reachable checks that the d-pad leads from the first button to all others.
func reachable(t *testing.T, name string, l ButtonList) {
	t.Helper()
	seen, open := map[int]bool{0: true}, []int{0}
	for len(open) > 0 {
		from := open[0]
		open = open[1:]
		for _, in := range [...]Input{{Up: true}, {Down: true}, {Left: true}, {Right: true}} {
			walk := ButtonList{Buttons: l.Buttons, Selected: from}
			if walk.move(in) && !seen[walk.Selected] {
				seen[walk.Selected] = true
				open = append(open, walk.Selected)
			}
		}
	}
	for i, b := range l.Buttons {
		if !seen[i] {
			t.Errorf("%s: the d-pad does not reach %q", name, b.Label)
		}
	}
}

// Everything that can be tapped is large enough and nothing lies on top of
// something else.
func TestButtonsAreLargeEnough(t *testing.T) {
	g := NewGame(Options{CanQuit: true})
	check := func(name string, l ButtonList) {
		reachable(t, name, l)
		for i, b := range l.Buttons {
			if b.Area.W < 72 || b.Area.H < 72 {
				t.Errorf("%s: %q is only %d x %d", name, b.Label, b.Area.W, b.Area.H)
			}
			if b.Area.X < 0 || b.Area.Y < 0 || b.Area.X+b.Area.W > 640 || b.Area.Y+b.Area.H > 480 {
				t.Errorf("%s: %q leaves the screen", name, b.Label)
			}
			for _, o := range l.Buttons[:i] {
				if a := b.Area; a.X < o.Area.X+o.Area.W && o.Area.X < a.X+a.W && a.Y < o.Area.Y+o.Area.H && o.Area.Y < a.Y+a.H {
					t.Errorf("%s: %q and %q overlap", name, b.Label, o.Label)
				}
			}
		}
	}
	check("town", g.Screen.(*Menu).ButtonList)
	g.showStory(prologue, g.showTown)
	check("story", g.Screen.(*Story).ButtonList)
	g.showShip(g.showTown)
	check("ship", g.Screen.(*Ship).ButtonList)
	g.showFound(&Parts[0], g.showTown)
	check("found part", g.Screen.(*Discovery).ButtonList)
	g.showMap("basic")
	check("map", g.Screen.(*Map).ButtonList)
	rank := g.Profile.Rank
	g.Profile.Rank = 9
	g.showMap("basic")
	check("map with all stops", g.Screen.(*Map).ButtonList)
	g.Profile.Rank = rank
	g.showStory([]Slide{{Key: "town_millstead"}}, g.showTown)
	check("visit", g.Screen.(*Story).ButtonList)
	g.showBriefing(firstLight)
	check("briefing of the finale", g.Screen.(*Menu).ButtonList)
	g.showBriefing(Areas[0])
	check("free briefing", g.Screen.(*Menu).ButtonList)
	g.showBriefing(Areas[1])
	check("briefing", g.Screen.(*Menu).ButtonList)
	g.showTrophies(&Worlds[0], "basic")
	check("trophies", g.Screen.(*Menu).ButtonList)
	g.showGuide()
	check("guide", g.Screen.(*Guide).ButtonList)
	for i := range g.guide() {
		m := g.Screen.(*Guide)
		m.open(&m.Chapters[i])
		check("guide: "+m.Open.Name, m.ButtonList)
		m.back()
	}
	g.showOptions()
	check("options", g.Screen.(*Menu).ButtonList)
	g.askReset()
	check("reset", g.Screen.(*Menu).ButtonList)
	g.showSkills(true, SkillByID("basic_kick"), g.showTown)
	check("imprints in the training", g.Screen.(*SkillList).ButtonList)
	g.showInfo(SkillByID("shadow_step"), g.showTown)
	check("info", g.Screen.(*Info).ButtonList)
	g.showEquipment(false, 0, g.showTown)
	check("equipment before there are gems", g.Screen.(*Equipment).ButtonList)
	g.showSmith(0, g.showTown)
	check("smith before there are gems", g.Screen.(*Equipment).ButtonList)
	openGems(t)
	g.Profile.graduate()
	g.showLesson(g.effectLesson(Burn), g.showTown)
	check("lesson", g.Screen.(*Lesson).ButtonList)
	g.Profile.Skills = append(g.Profile.Skills, "fire_gloves")
	g.showSkills(false, SkillByID("fire_gloves"), g.showTown)
	if m := g.Screen.(*SkillList); m.Action() < 0 {
		t.Error("a known skill has no price")
	}
	check("imprints", g.Screen.(*SkillList).ButtonList)
	g.showEquipment(false, 0, g.showTown)
	check("equipment", g.Screen.(*Equipment).ButtonList)
	g.showVillage(village(), theBoard, g.showTown)
	check("village", g.Screen.(*Village).ButtonList)
	g.showShop(g.showTown)
	check("shop", g.Screen.(*Shop).ButtonList)
	g.showQuests(g.showTown)
	check("quests", g.Screen.(*QuestBoard).ButtonList)
	g.showSmith(0, g.showTown)
	check("smith", g.Screen.(*Equipment).ButtonList)
	g.showTraining()
	check("training", g.Screen.(*Training).ButtonList)
	g.showGems(0, g.showTown)
	check("gems", g.Screen.(*GemList).ButtonList)
	g.Profile.Pack, g.Profile.Loot = []string{"fire_ash", "fire_flash", "fire_sear"}, "fire"
	g.goHome()
	check("closed pack", g.Screen.(*Pack).ButtonList)
	tap(t, g, textOpen)
	wait(g, g.Screen.(*Pack).Plan.End+frame)
	check("open pack", g.Screen.(*Pack).ButtonList)
	r := beat(t, g, 0)
	check("result", r.ButtonList)
	g.startRun(Areas[0])
	check("run", g.Screen.(*Run).ButtonList)
	tap(t, g, textPause)
	check("pause", g.Screen.(*Run).ButtonList)
}
