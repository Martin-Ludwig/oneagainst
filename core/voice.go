package core

import (
	"strings"
	"sync"
)

// Speaker returns who says s: the name in front of the first colon. It is empty if
// nobody speaks, as in "Next: A hit does 3 more".
func Speaker(s string) string {
	name, _, ok := strings.Cut(s, ": ")
	if !ok || !speakers()[name] {
		return ""
	}
	return name
}

// speakers are the voices, all foes and everybody with a quest.
var speakers = sync.OnceValue(func() map[string]bool {
	all := map[string]bool{}
	for _, name := range voices {
		all[name] = true
	}
	for _, a := range Places() {
		all[a.Boss.Name] = true
		for _, e := range a.Enemies {
			all[e.Name] = true
		}
	}
	for _, q := range Quests {
		all[q.Who] = true
	}
	for _, tale := range Tales {
		for _, q := range tale {
			all[q.Who] = true
		}
	}
	return all
})
