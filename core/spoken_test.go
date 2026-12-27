package core

import (
	"go/ast"
	"go/parser"
	source "go/token"
	"path/filepath"
	"regexp"
	"strconv"
	"strings"
	"testing"
)

// stilted are the patterns of a line that nobody would say aloud. A test only finds the
// crude ones, docs/text-qa.md has the questions for a reader.
var stilted = []struct {
	why string
	is  *regexp.Regexp
}{
	{"the object stands before the subject", regexp.MustCompile(`(?:^|[.!?] )(?:One|Two|Three|All|Many|Such|Wet|Cold|Old|Good) (?:\w+ )?(?:I|you|he|she|we|they) (?:am|are|is|was|were|had|have|has|did)\b`)},
	{"the subject is tacked on at the end", regexp.MustCompile(`^(?:\w+)(?: [\w']+)*, (?:(?:I|you|he|she|it|we|they) (?:did|had|does|do|is|was)|(?:is|was|did|had) (?:I|he|she|it|we|they))[.!](?: |$)`)},
	{"the subject is missing", regexp.MustCompile(`(?:^|[.!?] )(?:Already|Always|Been|Checked|Couldn't|Did|Didn't|Dreamed|Enjoyed|Fixed|Forgot|Found|Had|Haven't|Heard|Kept|Looked|Made|Measured|Mended|Never|Need|Practised|Sat|Slept|Sold|Stopped|Swallowed|Swam|Told|Tried|Used|Wanted|Was|Washed|Waved|Went|Would've|Said)(?: (?:it|that|them|this|the|a|an|to|for|on|up|my|your|her|his|you|like|been|better|think|say|want|see|met|seen|cut|packed|cooked|asked|sleep|enjoy|early|one|some|in)\b)[^?]*[.!]`)},
	{"a verb stands alone", regexp.MustCompile(`[.!?] (?:Counts|Works|Helps|Fits|Matters|Hurts|Happens|Suits|Sticks|Holds)\.`)},
}

// Everybody speaks in sentences that a person would say.
func TestNobodySpeaksLikeARiddle(t *testing.T) {
	files, err := filepath.Glob("content*.go")
	if err != nil {
		t.Fatal(err)
	}
	n := 0
	for _, name := range files {
		set := source.NewFileSet()
		file, err := parser.ParseFile(set, name, nil, 0)
		if err != nil {
			t.Fatal(err)
		}
		ast.Inspect(file, func(node ast.Node) bool {
			lit, ok := node.(*ast.BasicLit)
			if !ok || lit.Kind != source.STRING {
				return true
			}
			line, _ := strconv.Unquote(lit.Value)
			who := Speaker(line)
			if who == "" {
				return true
			}
			n++
			said := strings.TrimSpace(strings.TrimPrefix(line, who+":"))
			for _, s := range stilted {
				if s.is.MatchString(said) {
					t.Errorf("%s: %q: %s", set.Position(lit.Pos()), line, s.why)
				}
			}
			return true
		})
	}
	if n < 1000 {
		t.Errorf("only %d lines were found", n)
	}
}
