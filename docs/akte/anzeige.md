# Auftrag: zeigen, was die Regeln von Akt <NR> tun

Die Regeln laufen, die Bilder sind da. Du zeigst den Zustand der Regeln im Kampf. Verrate in Commits nichts, was über „Akt <NR>“ hinausgeht.

## Lies
1. `<ORDNER>/auftrag.md`: Abschnitt „Bosse“ und was dort über Zeichen und Posen steht.
2. `core/<name>.go`: nur die Typen und ihre exportierten Felder. `<name>` steht als Letztes in `core/acts.go`.
3. `act.go` ganz.
4. Als Muster `nod.go`, Zeile 220 bis 330: Balken, Zeichen neben den HP, ein Aufblitzen.

## Bau
Alles in `look_<name>.go`. Je Regel ein Aufruf:

```go
func init() {
	show(func(l *core.Lantern, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) { h.lantern(l) }}
		if l.Blind > 0 {
			d.pose = "blind" // eine Animation der Figur, siehe atlas.go
		}
		return d
	})
}
```

- `pose` ist eine Animation, die läuft, solange der Boss weder zuschlägt noch getroffen wird. `form` ist eine Endung, die auf eine andere Figur zeigt (`foundry_mother` und `_sits`).
- `firm` hält die Pose, auch wenn der Boss zuschlägt oder getroffen wird. `down` ist die Animation, in der er zu Boden geht: Nach dem Sieg läuft `draw` nicht mehr, `below` schon.
- `draw` liegt über allem, `below` hinter den Figuren. `peace: true` heißt: Hier verliert niemand HP, dann fehlen HP und Schadenszahlen.
- `far` tauscht den Himmel hinter dem Kampf: Name aus `scenery.fars`, Bild `<ort>_<name>_far`.
- Zahlen, die auch die Regel kennt (Anzahl, Dauer), holst du aus `core`: Konstante dort groß schreiben, nie abschreiben.
- Was nur einen Moment gilt (Karte liegt um, etwas fällt), siehst du auf den Bögen kaum. Dafür reicht, dass du den Fall im Code nennst.
- Was der Spieler wissen muss, sieht er am Boss oder an der Stelle, wo es passiert, nicht als Text. Eine Zeit ist ein Balken oder Ring, eine Zahl höchstens zweistellig.
- Frei sind: links und rechts oben neben der Pause, der Boden zwischen den beiden, die Luft über dem Boss bis y = 40. Tabu: die vier Knöpfe, die Uhr, die HP, das Gesicht der Figuren.
- Farben und Kästen aus `hud.go` (`box`, `ink`, `hollow`, `gold`, `h.shine`, `pulse`). Alles auf gerade Pixel.

## Fertig
1. `CGO_ENABLED=0 go test .` und `GOOS=js GOARCH=wasm go vet .` sind sauber.
2. `python3 tools/act.py shots <Welt oder Gebiet> boss` und **jeden Bogen ansehen**: Erkennt man jeden Zustand aus dem Auftrag ohne Text? Verdeckt nichts HP, Gesicht oder Knöpfe? Sonst nachbessern, höchstens dreimal.
3. Zum Schluss `python3 tools/act.py shots <Welt oder Gebiet>` und alle Bögen ansehen: leere Szenen, fehlende Figuren, Text, der aus dem Fenster läuft.

Antworte in höchstens zehn Zeilen: was man woran erkennt, was noch nicht schön ist, wo die Bögen liegen.
