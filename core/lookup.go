package core

// What the screens ask for in every frame is looked up here by its key. A search through a
// list would take longer with every act, and a predicate like func(a Area) bool copies the
// whole area each time: walk over long lists of large things with an index instead.

// skillAt is filled with Skills, since the content asks for skills while it is put together.
var skillAt = func() map[string]*Skill {
	all := make(map[string]*Skill, len(Skills))
	for _, s := range Skills {
		all[s.ID] = s
	}
	return all
}()

var (
	areaAt   map[string]*Area   // all of teachers
	sequelAt map[string]*Sequel // by every area that it added
	goesOn   map[string]bool    // the areas behind which a sequel begins
)

// lookUp fills the lists by key, once every act has joined.
func lookUp() {
	areaAt = make(map[string]*Area, len(teachers))
	for i := range teachers {
		areaAt[teachers[i].ID] = &teachers[i]
	}
	sequelAt, goesOn = map[string]*Sequel{}, map[string]bool{}
	for i := range sequels {
		s := &sequels[i]
		for _, area := range append([]string{s.Area}, s.areas...) {
			sequelAt[area] = s
		}
		goesOn[s.area().After] = true
	}
}

// SkillByID returns nil if there is no such skill.
func SkillByID(id string) *Skill { return skillAt[id] }

// areaByID is a copy of an area or a finale. There has to be one.
func areaByID(id string) Area { return *areaAt[id] }

// sequelTo is the act that added an area to its world later, nil for all other areas.
func sequelTo(area string) *Sequel { return sequelAt[area] }

func worldByID(id string) *World {
	for i := range Worlds {
		if Worlds[i].ID == id {
			return &Worlds[i]
		}
	}
	return nil
}

// GemOf returns the gem of a set, nil if there is none yet.
func GemOf(set string) *Gem {
	for i := range Gems {
		if Gems[i].ID == set {
			return &Gems[i]
		}
	}
	return nil
}
