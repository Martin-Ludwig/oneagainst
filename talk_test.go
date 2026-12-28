package main

import (
	"go/ast"
	"go/parser"
	source "go/token"
	"path/filepath"
	"strconv"
	"strings"
	"testing"

	"oneagainst/core"
)

// Everything that somebody says fits in the window and has all its letters. The lines are
// read from the source, so that none can be forgotten.
func TestEveryLineFitsInTheWindow(t *testing.T) {
	files, err := filepath.Glob("core/content*.go")
	if err != nil {
		t.Fatal(err)
	}
	n := 0
	for _, name := range files {
		file, err := parser.ParseFile(source.NewFileSet(), name, nil, 0)
		if err != nil {
			t.Fatal(err)
		}
		check := func(all ast.Expr, told bool) {
			list, ok := all.(*ast.CompositeLit)
			if !ok {
				return
			}
			for _, e := range list.Elts {
				lit, ok := e.(*ast.BasicLit)
				if !ok || lit.Kind != source.STRING {
					continue
				}
				line, _ := strconv.Unquote(lit.Value)
				if !told && core.Speaker(line) == "" {
					continue
				}
				n++
				if !talkFits(line) {
					t.Errorf("%s: %q does not fit", name, line)
				}
				for _, r := range line {
					if _, ok := faces[0].letters[r]; !ok && r != ' ' {
						t.Errorf("%s: %q: there is no %q", name, line, r)
					}
				}
			}
		}
		ast.Inspect(file, func(node ast.Node) bool {
			switch node := node.(type) {
			case *ast.KeyValueExpr:
				if key, ok := node.Key.(*ast.Ident); ok && strings.Contains(" Lines Reply ", " "+key.Name+" ") {
					check(node.Value, true)
				}
			case *ast.CompositeLit:
				check(node, false)
			}
			return true
		})
	}
	if n < 1000 {
		t.Errorf("only %d lines were found", n)
	}
}
