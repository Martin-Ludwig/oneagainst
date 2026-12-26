# oneagainst

"The Adventures of Tau & Riva" (`Title` in `core/content.go`), a small hero-vs-enemies game in Go 1.27 + raylib-go v0.63. Claude writes and implements the code; the owner directs the design. Talk to the owner in German.

- Design reference only (never port code): https://github.com/Martin-Ludwig/HvsG2 (Lua).
- Keep `devices/` and `docs/`.

## Targets

| Target | Build | Input |
|---|---|---|
| Browser / phone (PWA, must work offline) | `web/build.sh` | touch, on a computer also keyboard |
| Anbernic RG 35 (640x480 handheld) | `devices/rg35/build.sh` | gamepad |
| Desktop (development) | `go run .` | keyboard, gamepad, mouse |

## Rules

- `core/` holds state, rules and button layout. It never imports raylib or `syscall/js` and has tests.
- Display names and tuning numbers live in `core/content.go`; code names stay generic (Area, Stage, Perk, ...). See `docs/konzept.md`.
- The root `main` package is the thin raylib layer: loop, drawing, input, storage. Add further packages only after discussing it.
- Skills, sets, areas and enemies are pure data in `core/skills.json`, loaded strictly by `core/library.go`. A new skill needs no code as long as it uses the known statuses, triggers, conditions and effects. The file is written by `art/skilldata.py`.
- Only free skills (the basic attack) have a combo of several stages. A skill that costs energy is one strong move that leaves something behind: a status, or a follow-up (`Follow`) that the next move of another skill uses up, or a lasting power (`Lasting`) that works until the fight ends. The loader refuses anything else.
- A `Link` makes a move stronger while a status is at work that a skill of another piece brings. It uses nothing up and is left out until the player knows the status. New skills should link with old ones; measure them with `go test ./core -run Builds -search -v -in <area>`.
- Effects come one after the other (`core/lesson.go`): the boss of an area may teach one (`Area.Teaches`), until then skills do without it or wait (`sleepers` in `core/content.go`). A new skill, area or gem has to fit into that.
- A new world is content: a `World` in `core/content.go` with its map, scenes, a `Host` whose quests open the areas, and its pictures. See `docs/konzept.md`, "Eine neue Welt". `World.Rank` is the rank that the first flight takes besides the finale before, every world has one. `Spot.Soon` shuts a place until a later release. `Area.Opening` is a scene before the first trip: it says who waits there, what they want and why there is a fight.
- The star chart (`core/chart.go`, `chart.go`, `Regions` in `core/content.go`, planets in `art/chart.py`) leads from world to world, one page for every saga. Every world needs a `Site` there. A planet that nobody knows yet is only a dark ball with a lock: neither its name nor its outline, nor that the story returns to a planet.
- Gems and material (`core/gem.go`, numbers in `core/content.go`): a gem adds one effect to the skill of the piece it is set in.
- Skills come from equipment (`core/equipment.go`, `Pieces` in `core/content.go`): weapon, gloves, jewelry and armor each take one kind of skill (`Skill.Kind`). A free skill with a big move is an elite one for the jewelry. A found skill costs material the first time it is equipped; the code calls that imprinting, the player only reads "Equip" (`core/skilllist.go`, gems the same way in `core/gemlist.go`). Lists only describe what is chosen, a separate button acts.
- Two heroes share one life (`pair.go`, `art/hero.py`, `art/partner.py`): weapon and jewelry are Tau's, gloves and armor Riva's (`Piece.Hers`). Riva joins with the end of the first finale (`Profile.Duo`), and nothing before it may show or name Riva.
- A day passes with the trips (`core/day.go`): after three, or a lost one, there is an evening on board and a morning with a few supplies. What is said comes from `evenings` and `mornings` in `core/content.go`; a new world needs `World.Table` and `World.Blanket`. The two greet each other before every run (`core/shake.go`), and a scene that is added to an act that players know goes into `additions` (`core/late.go`).
- Every act ends with one more picture of something that Tau and Riva do not see (`core/content_after.go`, `Last` in `additions`, painted by `art/story_after.py`): at most two lines, one press, a question that a later act answers. A new act needs one, a test counts them.
- Every area has at least four kinds of foes (`enemies` of its set and `Area.Guests`), every night at least three, and nobody comes twice in a row (`Run.another`). A test counts them.
- Every still in the galley starts with `kitchen()` in `art/galley.py`. What the two bring home later is a `Souvenir` (`core/galley.go`, `galley.go`) that the game hangs on the wall. Only a still in which somebody stands in front of that wall paints them itself (`room` in `art/story_refund.py`).
- Repeated trips change (`core/night.go`, `nights` in `core/content.go`), and a boss may have a surprise at half of its HP (`core/twist.go`).
- `World.Tides` switches high and low tide on (`core/tide.go`): the same clock for both fighters, and a big move counts for the tide in which it lands. Loadouts (`core/preset.go`) are kept by keys of skills and effects, never by texts. A `Slide.Button` is a deed that "Skip" may not jump over.
- `Area.Rules` are stamped on the floor and hold for both fighters until the ink dries or the hero finishes a costly move perfectly (`core/stamp.go`, `rule.go`). `Fighter.Price` is what a move costs under them: ask it instead of `Move.Energy`.
- Before the first fight with a boss a few lines say who that is, why they have what the hero needs and why they keep it (`Area.Words`, `core/words.go`). Riddles may stay open, the reason for a fight not.
- The last world of the first saga lies in `core/content_depot.go`, later worlds get a file of their own as well. `World.Helped` lets somebody stand at the ring who helps now and then (`core/helper.go`, `ringside.go`). `core/depot.go` has the rules of its bosses, `core/form.go` what comes after the last fight. Whoever adds something that depends on whether Riva is there asks `Profile.Duo`, `Gone` and `Returned`.
- The first world of the second saga lies in `core/content_august.go`. From there on roads fork (`Area.Forks`, `core/fork.go`): a usual foe, or a stronger one with a parcel that never holds gold. What lies on the stronger one belongs to the place (`scenery.drift` in `world.go`). The rules of its bosses are in `core/august.go`, `core/whistle.go` and `core/lid.go`, drawn in `host.go`; none of them asks for a certain skill (`Skill.Loose`).
- The world of the ninth act lies in `core/content_bay.go`, the rules of its bosses in `core/bay.go`, drawn in `bay.go`. `Profile.Coast` says how far its coast has changed, the map has a picture for every step.
- An act that leads back to a finished world is a `Sequel` (`core/sequel.go`, the first one in `core/content_picnic.go`): its area stays hidden on the map, in the guide and on the star chart until its arrival was told, and the world stays done. Ask `Profile.Areas` for what may be shown.
- The world of the eleventh act lies in `core/content_guffaw.go`. Only there foes have a mood (`core/mood.go`, drawn in `mood.go`): basic hits cheer a foe up, costly ones annoy it, and the next foe starts with the mood of the last. The rules of both bosses build on it.
- The twelfth act is a `Sequel` in `core/content_house.go`. `Sequel.Wish` and `Sequel.Home` let an act end only when somebody who lives there has got what they asked for. Only there the house leans (`core/house.go`, drawn in `house.go`): the picture turns, never the buttons. A figure with the animation `straight` stays where it is after its fight.
- The world of the thirteenth act lies in `core/content_post.go`, the rules of its bosses in `core/mail.go`, drawn in `mail.go`. A boss with `Fighter.Ends` has a bar for each end instead of flowers. `Slide.Choices` offers three things, and the answers are kept (`Profile.Answered`): never rename their keys.
- The world of the fourteenth act lies in `core/content_yesterday.go`, its rules in `core/yesterday.go`, drawn in `yesterday.go`. With `World.Twice` a costly move lands again after five seconds at half strength, for both fighters, and open post goes on into the next fight. Tau and Riva are children there (`young`), so a new pose of theirs needs a picture in both sizes. The last boss is never beaten: a button in the place of the skills ends the fight.
- The fifteenth act is a `Sequel` in `core/content_shelf.go`, its rules in `core/pull.go`, drawn in `shelf.go`. Only there a pull goes through the ring (`Area.Pulls`), and moves of Riva's pieces hold on against it. `Area.Midway` is a scene in the middle of a run. While Riva is away (`Profile.Astray`) nothing may show Riva: ask `Profile.Together` for who is on board or on the way, `Duo` only for what is unlocked.
- The world of the sixteenth act lies in `core/content_even.go`, its rules in `core/nod.go`, drawn in `nod.go`. Only there (`World.Agrees`) repeating the same costly skill earns nods that make it stronger, until one too many makes the foe clap. The map is grey until the finale is done.
- After three improvements the smith raises a piece to the next of `tiers` (`core/tier.go`, `tier.go`) for gold, scrap and Star Crumbs. A tier only makes the trait of the piece larger; the frame around it says which one it has.
- A figure with the pose `guard` also needs `shield`, one with `shoot` also `aim`: the game takes them for Riva and for whoever has a pistol. A test counts them.
- A world without a `Finale` is done when all its open areas are, and stays done when areas are added. If its areas can be played in any order, `Slide.Beaten` picks the picture that fits what the two wear by then.
- The village (`core/village.go`, `core/quest.go`, `village.go`) has a trader, quests and a smith who improves the pieces. Equipment is changed there and at the ship. Quest keys are saved: never rename them.
- The info about a skill (`core/info.go`, `info.go`, key Y or the i) explains every status and rule that the data of the skill uses. A new status, effect, condition or trigger needs an entry in `statusTexts` or `termTexts`, a test says which.
- The guide in the main menu (`core/guide.go`, `guide.go`) is made from the data: new skills, foes, areas and effects appear in it by themselves, hidden until the player comes across them. A new rule or system needs an entry in `guideFights` or `guideTravel` (`core/content.go`), and a sign in `guideMarks`. It must never name what the player has not seen.
- Challenges (per area) and achievements (per world) are lists in `core/content.go`, their rules live in `core/challenge.go`. Keys are saved: never rename them.
- `world.go` lists as plain data what every area and foe looks like. `scene.go`, `diorama.go` and `sprite.go` show the state as a diorama, `hud.go`, `icon.go`, `goals.go`, `fight.go`, `gear.go`, `lists.go`, `pack.go`, `village.go` and `draw.go` draw the interface on top. Pictures are generated by the Python scripts in `art/`; never edit `assets/`, `atlas.go`, `icons.go`, `letters.go` or `marks.go` by hand.
- The font of the interface is EB Garamond with small and capital letters, painted by `art/font.py` in the sizes that the interface uses. Texts are written in sentence case. Leave room below a line for letters like g and p: a third of the height of a capital.
- Whoever speaks stands in front of a colon ("Riva: Hello"), and `write` in `hud.go` gives the name its color: Riva orange, Tau light brown, everybody else blue. A new speaker who is no foe and has no quest goes into `voices` (`core/content.go`), a test says who is missing.
- `pictures.go` says which pictures belong together. Desktop and handheld embed `assets/` (`pictures_native.go`), the browser fetches the files while the game runs (`pictures_js.go`), so a picture may be missing: ask `have` before `loadTexture`. `web/sw.js` stores every file under its hash.
- Devices only fill `core.Input` (`input_native.go`, `input_js.go`). Everything must be playable by tapping and by gamepad. Every press must answer: `Game.tell` says what happened, `Button.Why` why a disabled button does nothing. In menus the d-pad selects, A confirms, B goes back, L/R turn pages and X/Y trigger a `core.Button` with that `Key`; the interface writes the keys on the buttons once keys are used.
- Interface texts say one thing and stop. No tacked-on second sentence or clause that explains, comforts or jokes ("Opens at rank 5. Win to rank up", "Challenges, each pays gold once"): write "Opens at rank 5" and "Challenges". A second sentence is fine only in skill texts, when it is a rule of its own ("Heal 16. If the foe burns, heal 6 more."). Avoid the pattern in new dialogue too.
- The game was called "One Against" before. The repository, the web address, the Go module and the place of the saved game (`oneagainst.save`, `oneagainst/save.json`) keep that name: renaming them loses saved games and installed apps. The words on the hull of the ship belong to the story.
- The boss rush (`core/rush.go`) is the reward for a complete world. `RushRules` are what the player may choose for it: new rules, never higher numbers. It and the free roam are longer than one fight: `Run.Passes` says that a fight brings nothing by itself.
- The free roam (`core/roam.go`, `core/trip.go`, `roam.go`) lies under Options > Prototypes until the owner decides where it opens, and plays with the real saved game. A trip is saved as a `Trip`, and `arrange` makes from it what stands on the map. Its stories are `roamZones` in `core/content.go`. Skills in `Weathers` come only from its chest. `Input.Held` and `Input.Touch` tell what is held down, for walking.
- Screen is always 640x480. Touch targets are at least 72 px high.
- Idiomatic Go: `gofmt`, small types, no premature interfaces or abstractions.
- Before calling something done: `go test ./...`, `go vet ./...`, `go build .` and `web/build.sh` pass.

## Branches and versions

- Several sessions work on this repository at once and see nothing of each other. Read `docs/aufgaben.md` on `origin/dev` first, claim a task there before you start and follow its rules.
- Work on `dev`. Pushing `dev` builds nothing.
- A release is a merge of `dev` into `main`: raise `core/VERSION` first. The push publishes GitHub Pages and tags `v<VERSION>`.
- Finished and checked features may be pushed to `dev` and merged into `main` without asking the owner first.
