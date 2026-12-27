# Build guide — built-in cabinet, start to finish

One guide, in the order you do the work. Read down; every step has the sizes and parts
it needs, so you never open another file. Each step is one action.

**You are here: Stage 2, step 2.1.** Stage 1 (the sheet goods) is done.

Dimensions come from `../CUTLIST.md` and the Fusion model. If a number here disagrees
with the cut list, the cut list wins, and the places where the old guides disagreed
with each other are listed in [Notes on this rewrite](#notes-on-this-rewrite) at the end.

| Stage | What you finish with | Time |
|---|---|---|
| 1 | ✅ Sheet goods cut (done) | — |
| 2 | 2x4s and 2x2s cut, every piece labelled | a few hours |
| 3 | Shelf-pin and hinge-plate holes in the tall sides | 1 to 2 hours |
| 4 | Tall box assembled | half a day |
| 5 | Doors trimmed, hinges in, plates on, tall door test-hung | half a day |
| 6 | Everything primed and painted | 4 sessions over a week |
| 7 | Studs and level lines marked on the walls | 1 hour |
| 8 | Tall cabinet fixed to the wall | 1 to 2 hours, with a helper |
| 9 | TV ladder built on the wall | most of a day |
| 10 | Kicks on | 1 hour |
| 11 | Doors hung | 1 to 2 hours |
| 12 | Top slab fixed, seam filled, painted | half a day + drying |

---

## What you are building

One frameless box and one ladder. The tall cabinet (18-3/8 W x 82-11/16 H x 24-7/16 D)
is a 5/8 spruce plywood box (left side, top, bottom, 3 shelves) with a 5/8 MDF exposed
right side, a 1/8 hardboard back nailed over the rear edges, two 2x4 hanging rails, and
one 5/8 MDF door 82-11/16 x 18-1/8 on 5 hinges, hinged at the wall.

The TV run (181 W x 15 H x 16 D) has no boxes and no back. It is a 2x2 ladder on the
wall: two full-length bottom stringers (front and rear, each in 3 pieces), 7 cross
blocks, three 2x4 rails end to end as the top-rear member screwed to the studs, and six
short 2x2 top-front stringers between the dividers. On that sit three 1/2 spruce
bottoms, five 1/2 spruce dividers notched rear-top for the rail, a 1/2 MDF top slab in
two pieces jointed over divider 3, and six 5/8 MDF doors 29-63/64 x 14-3/8, each hinged
on the divider to its left and opening right.

Both units stand 4-15/16 off the floor on 2x2 sleeper blocks and shims behind 5/8 MDF
kick plates; no adjustable legs. The slab top lands at 19-15/16, flush with the wall
panelling. Everything you see is painted black.

![Whole-wall front elevation with the doors off](diagrams/03-ladder-elevation.svg)

### Words used throughout

- **Front**: the door side. **Rear**: the wall side.
- **Left / right**: as you stand in the room facing the doors. The tall cabinet is on the left.
- **X**: distance along the rear wall from the left wall.
- **Divider**: a vertical 1/2 spruce panel in the TV run. **Bay**: the space between two
  dividers (bay 1 is against the tall cabinet, bay 6 against the right wall).
- **Stringer**: a 2x2 (1-1/2 x 1-1/2 actual) running along the wall. **Cross block**: a 2x2
  between the front and rear bottom stringers.
- **Rail**: a 2x4 (1-1/2 x 3-1/2 actual) that takes the wall screws. Two inside the tall
  cabinet at the rear, three end to end as the top-rear member of the TV run.
- **Sleeper**: a short 2x2 block stood on end on the floor, shimmed, hidden by the kick.

### Height lines (used from Stage 5 on)

Heights above the finished floor at its high spot.

| line | height | what sits on it |
|---|---|---|
| A | 4-15/16 | underside of both bottom stringers and the tall cabinet |
| B | 6-7/16 | top of the bottom stringers; the TV bottoms sit on this |
| C | 6-15/16 | top of the 1/2 bottoms; dividers stand here (2" above the tall cabinet's bottom edge) |
| D | 15-15/16 | bottom edge of the 2x4 TV rails |
| E | 19-7/16 | top of the rails, dividers and top-front stringers; slab underside |
| F | 19-15/16 | slab top = panelling bottom edge |

---

## Stage 1 — Sheet goods ✅ done

You have already measured the wall, built the saw guide and cut the plywood, MDF and
hardboard. The details are kept here for reference.

<details>
<summary>What Stage 1 covered (open only if you need to check a sheet part)</summary>

**Wall check.** The rear wall was measured at 5" and 20" above the floor and 16" out.
The rule: if any reading is below 199-5/8, set `wall_w` in the Fusion model to the
smallest reading minus 1/4 and regenerate the cut list. The cut list uses 199-3/8.

**Saw guide.** A 3" fence ripped off a factory edge of the 1/2 MDF, glued and screwed on
an 8" hardboard base, base trimmed by one pass of the saw. The base edge is the cut line.

![Saw guide cross-section](diagrams/02-saw-guide.svg)

**5/8 spruce (tall carcass).** Tall left side 82-11/16 x 23-11/16; top and bottom
23-11/16 x 17-1/8; three shelves 23-1/16 x 17-1/16 (5/8 short of the front edge, and
1/16 narrow so they drop onto the pins).

![5/8 spruce nest](diagrams/02-nest-spruce-58.svg)

**1/2 spruce (TV bottoms and dividers).** Three 15-3/8 strips, each one bottom and two
dividers. Bottom 1 60-9/16, bottom 2 60-13/64, bottom 3 60-15/64. Six dividers
15-3/8 x 12-1/2 (five used, one spare), each notched 3-1/2 up x 1-1/2 in at the rear top
corner.

![1/2 spruce nest and the divider notch](diagrams/02-nest-spruce-12.svg)

**5/8 MDF (Nest A).** Sheet 1: tall right side 82-11/16 x 23-11/16 (the exposed face,
marked), tall door blank 83-3/16 x 18-1/8 (1/2 long), TV kick left piece 90-11/16 x
4-15/16. Sheet 2: six TV door blanks 30-31/64 x 14-3/8 (1/2 long), TV kick right piece
90-5/16, tall kick 18-3/8, kick return 10-15/16, all 4-15/16 tall.

![5/8 MDF Nest A](diagrams/02-nest-mdf-58.svg)

**1/2 MDF (slab).** After the fence strip, two 16" strips: slab left piece cut to
90-43/64 x 16; slab right piece left 1/2 long at 90-53/64 (finishes at 90-21/64 in
Stage 12). Leftover strip about 13-5/8 x 97: paint test panels and the hinge-plate template.

**1/8 hardboard.** Tall back 82-11/16 x 18-3/8, then the 8" saw-guide base. Leftover:
shelf-pin template.

![1/2 MDF and hardboard sheets](diagrams/02-nest-mdf-12-hardboard.svg)

</details>

---

## Stage 2 — Cut the 2x4s and 2x2s ← start here

Miter saw, block plane, pencil. Kerf is 1/8. Leave the pencil line on the waste side.

![Crosscut plan for the eight 2x2 boards and the 2x4 stock, with leftovers hatched](diagrams/02-sticks.svg)

### 2x4 rails (from the boards on hand)

2.1. Sight each 2x4 along its length for bow. Pick the straightest three for the TV
rails: they are the top-rear member of the ladder, and a bowed one pushes the whole run
out of line.

2.2. Cut the five rails. Crosscuts only; a 2x4 is already exactly 3-1/2 wide with
parallel factory edges.

| board | cut | leftover |
|---|---|---|
| 8' #1 | TV rail 60-21/64 (end rail) | 35-43/64 |
| 8' #2 | TV rail 60-21/64 (end rail) | 35-43/64 |
| 6-1/2' #1 | TV rail 60-11/32 (middle rail, the one that is 1/64 longer) | 17-21/32 |
| 47" | both tall rails, 17-1/8 each | 12-5/8 |
| 6-1/2' #2 | untouched | 78 |

2.3. Mark the middle TV rail "MIDDLE" on one end.

2.4. Block-plane the rounded factory edge off both long edges of the face of each tall
rail that will sit at the rear, so the hardboard back nails flat. Mark that face "REAR".
The TV rails need no planing; their rear face sits against drywall.

2.5. Keep the 78" board and every offcut: shims and blocking at the wall, bearers,
and cauls for the slab.

### 2x2 (8 boards: 7 bought + 1 on hand)

2.6. Square one end of each board. Measure every length from that end.

2.7. Sight each board and set the straightest six aside for boards #1 to #6 (they
carry the bottom stringers).

2.8. Cut boards #1 to #7:

| board | cuts | leftover |
|---|---|---|
| #1 | bottom stringer 60-9/16 + top-front stringer bay 1, 30-13/64 | 4-63/64 |
| #2 | bottom stringer 60-9/16 + top-front stringer bay 6, 29-7/8 | 5-5/16 |
| #3, #4 | bottom stringer 60-15/64 + top-front stringer 29-39/64 (bays 2, 3) | 5-59/64 each |
| #5, #6 | bottom stringer 60-13/64 + top-front stringer 29-39/64 (bays 4, 5) | 5-15/16 each |
| #7 | seven cross blocks, 12-3/8 each | 8-1/2 |

The rear and front bottom stringers are each 60-9/16 + 60-13/64 + 60-15/64 = 181, so
you get one of each length for the rear and one for the front.

> **Top-front stringers:** cut them to the table only if you trust the wall. Otherwise
> cut those six pieces at 31" and trim each to fit between the dividers in Stage 9.
> There is no slack in this plan: leftovers are under 6" on six boards.

2.9. Leave board #8 whole. It becomes the 18 sleepers, cut in Stages 8 and 9. Keep the
2x2 leftovers too: they are sleeper length, and three of them become end blocks later.

### Small parts from offcuts

2.10. Cut door 1's hinge packer: 5/8 thick, 3 wide x 11 tall, from a 5/8 spruce offcut
(an MDF offcut also works).

### Finish the sheet parts (skip any you have already done)

2.11. Notch each divider's rear top corner 3-1/2 up x 1-1/2 in for the rail: hand saw
down both shoulders, chisel out the waste.

2.12. Pick the flattest five dividers; the hinge plates go on them. The sixth is the spare.

2.13. Check the three shelves are 17-1/16 wide, not 17-1/8. If not, take 1/16 off so
they drop onto the pins without forcing.

2.14. Sight each spruce part for flatness. A shelf that rocks goes in the middle position.

### Label

2.15. On a hidden face of every piece, pencil the part name and an arrow pointing to
the front edge.

2.16. On each of the five dividers, pencil an "H" on the RIGHT face. The door that
hinges on a divider sits to its right, so that face carries the hinge plates.

2.17. Number the TV door blanks 1 to 6 from the tall cabinet, on the back face.

2.18. Sand cut edges lightly with 120 to knock off splinters, and no more.

2.19. Stack by group: tall carcass, TV bottoms and dividers, doors, slab, kicks, 2x2, 2x4.

---

## Stage 3 — Drill the tall cabinet sides (flat on the bench)

Parts: tall left side (5/8 spruce) and tall right side (5/8 MDF), both 82-11/16 x
23-11/16. Lay them flat, inside face up. Holes are much easier now than in a box.

### Shelf-pin holes (both sides)

3.1. Set a stop collar on the 5 mm bit at 1/2 deep. A hole that goes through the MDF
right side shows on the exposed face.

3.2. Clamp the shelf-pin jig (or a hardboard strip with holes on a 32 mm pitch)
against the front edge, so the row is 37 mm (1-15/32) back from the front edge.

3.3. Drill the front row from 6" above the bottom edge to 6" below the top edge. Stop
there: the rails fill the bottom 3-1/2 and top 3-1/2 at the rear, and a 23-1/16 shelf
runs to the back, so a pin any lower or higher puts a shelf into a rail.

3.4. Skip any hole within 1" of 22-7/16, 41-3/8 or 60-1/4 above the bottom edge. Those
are hinge-plate heights, and the plate and arm stand 5/8 into the cabinet in the
shelf's path. (If you ever need a shelf there, notch its front-left corner 1-1/4 deep x
2-1/2 long.)

3.5. Flip the same jig and drill the rear row 37 mm in from the rear edge, so the rows
match. The hardboard back is nailed over this edge later.

3.6. Repeat 3.2 to 3.5 on the other side, measuring from its bottom edge so the two
sides match.

### Hinge-plate holes (left side only, inner face)

The tall door hinges at the wall, on the left side's inner face.

3.7. Set the hinge-plate jig (Kreg or Rockler) or your template (two 5 mm holes 32 mm
apart, 37 mm from a fence, made from the 1/2 MDF offcut) against the front edge. The
holes land 37 mm (1-15/32) back from the front edge, 32 mm apart in height.

3.8. Drill five plate positions, centred at 3-1/2, 22-7/16, 41-3/8, 60-1/4 and 79-3/16
above the side's bottom edge.

---

## Stage 4 — Assemble the tall box

Parts: left side, right side, top and bottom 23-11/16 x 17-1/8, two tall rails
17-1/8 x 3-1/2, back 82-11/16 x 18-3/8 hardboard. The shelves stay out until the end.
Glue on every joint.

![Tall cabinet front elevation, pocket-screw layout](diagrams/03-tall-box-front.svg)

![Tall cabinet side section](diagrams/03-tall-box-section.svg)

### Pockets

4.1. Set the pocket jig to 5/8. Drill three pockets in each end of the top and of the
bottom, the first one 1-1/2 from an edge, and none within 2" of the front-left corner
(the hinge plates land there).

4.2. Set the jig to 1-1/2. Drill two pockets in each end of both rails, 1" from each
long edge.

> Pockets go in the ends of the top, bottom and rails, screwing into the sides. Never
> drill pockets in the sides.

### Box

4.3. Lay the left side flat, inside face up.

4.4. Glue and screw the bottom on its end at the bottom of the side, flush with the
front and rear edges. 1" coarse pocket screws.

4.5. Glue and screw the top the same way at the far end.

4.6. Glue and screw the top rail tight under the top at the rear, planed face to the
rear, flush with the rear edges. 2-1/2" coarse pocket screws.

4.7. Glue and screw the bottom rail on the bottom at the rear the same way.

4.8. Stand the assembly up. Glue and screw the MDF right side on. Pilot every screw into
MDF at 3/32, drive gently and stop when snug: MDF strips if you keep going.

> The right side is the one exposed face of the whole unit. Keep it on cardboard, face
> down, never on the floor.

4.9. Measure both diagonals across the front. Equal means square.

4.10. Lay the hardboard back on the rear, flush on all four edges. It covers the rear
edges of the sides, top and bottom.

4.11. Nail (1" brads) or screw (#6 x 3/4) every 6" into the sides, top, bottom and both
rails. The back locks the box square: check the diagonals again before the last nails.

4.12. Wipe glue squeeze-out while it is wet. Dried glue shows through paint as a shiny
patch.

4.13. Fill any screw heads that will show.

The box is now 18-3/8 W x 82-11/16 H x 23-13/16 D. The door adds 5/8 for 24-7/16.

---

## Stage 5 — Doors, hinges and plates (on the bench, before paint)

All drilling happens now, with the parts flat. The tall door is test-hung on the box;
the TV doors are only checked on the bench, because their dividers are not up yet.

![Front elevation with every door closed](diagrams/04-doors-closed-elevation.svg)

### Trim the doors

5.1. Tape the cut line on both faces of each door blank, and cut with the show face down.

5.2. Trim the tall door to 82-11/16 x 18-1/8.

5.3. Trim the six TV doors to 29-63/64 x 14-3/8.

These sizes give 1/8 between TV doors and under the slab, 1/4 at the tall cabinet and at
the right wall. The tall door sits flush with the exposed right side and 1/4 off the left
wall. If your Stage 1 wall check changed the run width from 181, the TV door width is
(run width − 2 x 1/4 − 5 x 1/8) ÷ 6, and each divider's left face moves to door width
+ 1/8 + 9 mm − 1/2 to the right of the previous door's left edge.

### Which edge gets the hinges

| Door | Hinge edge | Plate goes on | Hinges |
|---|---|---|---|
| Tall door | left (wall side) | tall left side, inner face | 5 |
| TV door 1 | left | 5/8 packer on the tall cabinet's right side | 2 |
| TV doors 2 to 6 | left | right ("H") face of dividers 1 to 5 | 2 each |

All 17 hinges are one SKU: 110°, half overlay (9 mm cover), soft-close, 35 mm cup, 0 mm
plate. Not 155° or 170°, which throw the hinge edge further out. "Left" means as seen
from the room, so with a door lying face down its hinge edge is on your right.

![Hinge plan detail looking down](diagrams/04-hinge-plan-detail.svg)

### Hinge cups

5.4. Set a depth stop (not tape) on the 35 mm Forstner at 12.5 mm. That leaves 3 mm of
the 5/8 MDF.

5.5. On the back face of each door, mark the cup centres 7/8 (22.5 mm) in from the hinge
edge:
- TV doors: two, 3-1/2 from the top and bottom edges.
- Tall door: five, at 3-1/2, 22-7/16, 41-3/8, 60-1/4 and 79-3/16 from the bottom edge.

5.6. Punch each centre.

5.7. Clamp the door face down over scrap and drill each cup. Go slowly; MDF burns if you
force the bit.

5.8. Press each hinge into its cup, square it to the door edge, and drive its two cup
screws.

### Plates on the dividers

5.9. On each divider's "H" face, drill plate holes 37 mm back from the front edge,
centred 1-1/2 and 8-7/8 above the divider's bottom edge. (The divider stands on the
bottom, 2" above the door bottom, so these line up with cups 3-1/2 from the door ends.)

5.10. Screw the plates on with 5 x 12 mm Euro screws or #6 x 1/2 wood screws, pilot
2 mm, and a dab of glue under each plate. The 15 mm screws in the hinge box break
through 1/2 ply.

### Door 1's packer on the tall cabinet

Door 1's hinge edge sits 1/4 inside the tall cabinet's right face, and that face carries
on 8-7/16 past the door, so no hinge on the face itself lands the door. The 5/8 packer
fixes that.

5.11. Mark the packer's place on the outer face of the tall right side: bottom end 2"
above the cabinet's bottom edge (that is line C), front edge 8-7/16 back from the side's
front edge (that is the TV door plane, 15-3/8 from the wall). It runs 3 toward the
wall and 11 up, stopping 1-1/2 under line E, where the bay 1 end block goes in Stage 9.

5.12. Glue and screw the packer on. (See note 4 on the screw length.)

5.13. Drill the plate holes in the packer 37 mm back from its front edge (13-29/32 from
the wall), centred 3-1/2 and 10-7/8 above the tall cabinet's bottom edge.

5.14. Screw the two plates on with the stock screws (fine in 5/8 spruce and in the packer).

### Plates on the tall left side

5.15. Screw five plates into the holes from Stage 3, stock screws.

### Test hang

5.16. Clip the tall door on.

5.17. Adjust it to 1/4 from the wall side and flush at the right. The screw nearest the
door moves it in and out, the plate slot moves it up and down, the rear screw changes
the cover.

5.18. Clip a TV door onto each divider lying flat on the bench. Its edge should land about
9 mm (11/32 to 23/64) onto the divider.

5.19. Unclip all the doors for painting. The hinge arms stay set.

---

## Stage 6 — Prime and paint

Four sessions over about a week. Paint indoors in the room the cabinets go in, or a
garage above 50°F. Doors on painter's pyramids on sawhorses, so both faces go in one
session.

> **5/8 MDF bows if one face is primed and the other is left bare overnight.** Prime
> both faces of every MDF piece in the same session and store them flat, stacked face to
> face on clean cardboard, never leaning on one edge.

What gets what:

| Part | Faces | Coats (from the schedule below) |
|---|---|---|
| 7 doors (MDF) | both faces, all edges | 2 primer, 2 colour (a 3rd if roller texture shows) |
| Tall right side (MDF) | outer face and front edge; inner face 1 primer only | 2 primer, 2 colour: the best finish of the job |
| Slab, 2 pieces (MDF) | underside 1 primer; top face and front edge primed only | 1 primer now; colour goes on in Stage 12, after the seam |
| Kicks, 3 pieces (MDF) | front face and top edge finished, back primed | 1 primer, 1 colour |
| Tall carcass inside: left side, top, bottom, back | inside faces and front edges | 1 primer, 1 colour |
| 3 shelves | all faces and edges | 1 primer, 1 colour |
| 3 TV bottoms | top face and front edge | 1 primer, 1 colour |
| 5 dividers | both faces and front edge; leave the notch bare | 1 primer, 1 colour |
| Door 1 packer | its exposed faces (see note 8) | 1 primer, 1 colour |
| Tall left side, outer face | faces the wall | 1 primer |
| 2x2 ladder parts, 2x4 rails | none | — |

The 2x2s and 2x4s are not painted. The one exception, the front faces of the
top-front stringers, gets brushed black in Stage 12.

Primer: Zinsser 1-2-3, one gallon covers everything. Colour: Behr Premium Plus black
eggshell, one gallon. Eggshell, not satin or gloss: it hides the slab seam and roller
texture.

### Prep

6.1. Pencil the number on the back of each door if it has worn off. Pencil survives
under paint.

6.2. Seal every cut MDF edge: brush 1-2-3 on the edges, let it dry, sand flat with 220.
If an edge still fuzzes, one coat of BIN shellac on the edges only.

6.3. Wipe the MDF faces. They need nothing else.

6.4. On the spruce parts: sand cut edges to 150, fill voids in the edges, sand faces
with 120 to knock the fuzz off, and stop.

### Session 1: prime the MDF

6.5. Brush primer on the door edges, then foam-roll both faces of each door.

6.6. Prime the tall right side (outer face, front edge, inner face), both slab pieces
and the kicks.

6.7. Leave overnight. Sand with 220 until smooth to the hand, vacuum, damp-wipe.

### Session 2: prime the spruce, second primer on the MDF

6.8. One coat of primer on everything in the spruce rows of the table.

6.9. Second primer coat on the doors and the tall right side.

6.10. Leave overnight. Sand with 220.

### Session 3: first colour coat, everything

6.11. One colour coat on every part except the slab and the tall left side's outer
face. Foam roller for faces, brush for edges, thin coats. Water-based enamel
self-levels: do not go back over a wet area.

6.12. Leave overnight.

### Session 4: second colour coat, MDF only

6.13. Light 220 scuff on the doors and tall right side.

6.14. Second colour coat on the doors and the tall right side. A third if you can see
roller texture in low light.

Cure: dry in hours, hard in about a week. You can handle parts after a day, build the
ladder after two, hang doors after three, and load the slab after a week.

---

## Stage 7 — Mark the walls

Everything is painted, doors off, hinges set.

![Rear wall elevation: lines A, E and F, the stud band, the tall rail heights, the right-wall stud check](diagrams/06-wall-elevation.svg)

7.1. Find every stud on the rear wall between 4" and 20" off the floor. Mark their
centres with tape above the panelling line so the marks survive.

7.2. Find the studs on the left wall (for the tall cabinet shims) and on the right wall
at 15" out (for the bay 6 end block).

7.3. Check the floor along the rear wall with the level and find the high spot. All
heights are measured from there; everywhere else the sleepers get shims.

7.4. Mark line F, 19-15/16 (the panelling bottom edge and slab top), on both end walls.

7.5. Level line E, 19-7/16, on the rear wall from the left wall to the right wall
(laser, or a 4' level walked along a straight board).

7.6. Mark line A (4-15/16) and line B (6-7/16) off line E with a tape, not off the floor.

---

## Stage 8 — Install the tall cabinet

A helper for this stage. You need the four tall sleepers, shims, glue, and #10 x 4"
structural screws (GRK R4).

![Plan of all 18 sleepers](diagrams/06-sleeper-plan.svg)

8.1. Cut four sleepers from board #8, 4-3/4 long.

8.2. Stand them on end under the corners of where the tall cabinet's bottom panel goes:
rear pair against the wall, front pair with their front face 23-13/16 from the wall
(flush with the bottom panel's front edge, which is where the flush kick's rear face
lands). The bottom panel sits 1/8 off the wall behind the back.

8.3. Stand the box on them, against the left wall and the rear wall.

8.4. Shim the sleepers until the cabinet's underside is on line A, the front edge is
plumb and the top is level both ways.

8.5. Glue the shims.

8.6. If the left wall leans, shim between the cabinet side and the wall at both rail
heights, 7-5/16 and 85-1/4 above the floor, so the cabinet stays plumb. A 1/8 gap at the
wall disappears in the door's 1/4 end gap.

8.7. If the rear wall leans, shim behind the top or bottom rail until the box is plumb.

8.8. Pilot and drive a #10 x 4" through the top rail into each of two studs.

8.9. Do the same through the bottom rail. Check plumb after each screw: screws pull a box
toward the wall.

The stack is rail 1-1/2 + hardboard 1/8 + drywall 1/2 = 2-1/8. (See note 2 about what
happens behind the stud.)

![Sections at a hanging rail: tall cabinet stack, TV rail stack, shimming a leaning left wall](diagrams/06-tall-fixing-section.svg)

---

## Stage 9 — Build the TV ladder on the wall

At least two days after the last paint. The ladder is the installation of the TV run.
Fasteners: #10 x 4" into studs, #8 x 2-1/2 for 2x2 into 2x2 (two per joint, glue on the
cross blocks), #8 x 1-1/4 for panels, 1" pocket screws at the 1/2 jig setting.

Positions are measured from the **tall cabinet's right side** unless stated.

![TV ladder cross-section through one bay, lines A to F](diagrams/03-ladder-section.svg)

![Exploded view of one bay, in build order from the bottom up](diagrams/03-ladder-exploded.svg)

### Rails (the run is only as straight as these)

9.1. Hold the three TV rails end to end on the wall, top edge on line E: 60-21/64, then
the MIDDLE rail 60-11/32, then 60-21/64. The butt joints land at 60-21/64 and 120-43/64
from the tall cabinet (78-45/64 and 139-3/64 from the left wall), inside dividers 2 and 4.

9.2. Pilot and drive one #10 x 4" into every stud, alternating high and low on the rail.
The stack is rail 1-1/2 + drywall 1/2 = 2".

9.3. Stretch a string along the rail faces.

9.4. Shim behind the rails until the run is straight within 1/16. Nothing else squares
the run, and a bowed wall pushes it all out.

9.5. Sight down the rail line before driving the last screws.

9.6. Measure from the tall cabinet's right side to the right wall along the rail. It
should be 181, which gives bay 6 its 29-7/8 clear. If it is short, divider 5 moves left
by the difference, and door 6 and the bay 6 top-front stringer get recut. The 1/4 end
gap absorbs up to 1/8 either way without moving anything.

9.7. Check the rear wall's lean at the top. If it leans back, the slab's rear edge needs
16 + the lean; the 16-deep slab covers up to a 1/4 lean.

### Rear sleepers and rear stringer

9.8. Cut seven sleepers from board #8 and the 2x2 leftovers, 4-3/4 long.

9.9. Stand them on end under line A, tight to the wall, at: the left end (against the
tall cabinet), 30-29/64, 60-9/16, 90-43/64, 120-49/64, 150-7/8 (the divider centres),
and the right end.

9.10. Shim each one up to line A.

9.11. Lay the three rear stringer pieces end to end on the sleepers: 60-9/16, 60-13/64,
60-15/64. Top on line B. Joints at 60-9/16 and 120-49/64 (under dividers 2 and 4).

9.12. Level it end to end. This is the datum for the whole bottom.

9.13. Screw it to the studs with #10 x 4".

9.14. Screw down into each sleeper with a #8 x 2-1/2.

![Bottom ladder in plan](diagrams/03-ladder-plan.svg)

### Cross blocks

9.15. Glue and screw the seven 12-3/8 cross blocks through the rear stringer into their
ends, two #8 x 2-1/2 each: one against the tall cabinet's right side, one centred under
each divider position (30-29/64, 60-9/16, 90-43/64, 120-49/64, 150-7/8), one at the
right wall.

### Front sleepers and front stringer

9.16. Cut seven more sleepers, 4-3/4 long.

9.17. Stand one under the front end of each cross block, front face 12-7/8 from the
wall (the TV kick screws to this face, 2-1/2 behind the doors). Shim each to line A.

9.18. Screw the front stringer pieces (60-9/16, 60-13/64, 60-15/64, same joints as the
rear) to the cross block ends, two #8 x 2-1/2 per block. Front face 15-3/8 from the
wall, top on line B.

9.19. Screw down into each front sleeper with a #8 x 2-1/2.

9.20. Check at every block: 15-3/8 from the wall to the front face, level across to the
rear stringer, straight along a string. Fix any error now; the doors will show it.

### Bottoms

9.21. Lay the three bottoms (60-9/16, 60-13/64, 60-15/64, all 15-3/8 deep) with their
rear edge to the wall and their joints centred over cross blocks 2 and 4. If the wall
wanders, scribe the rear edge to it and plane to the line; a gap here is scribed, not
shimmed.

9.22. Screw them down with #8 x 1-1/4: every 12" into the stringers and two into each
cross block.

### Dividers

Left faces from the tall cabinet's right side: **30-13/64, 60-5/16, 90-27/64, 120-33/64,
150-5/8** (from the left wall: 48-37/64, 78-11/16, 108-51/64, 138-57/64, 169). Set them
to these numbers; don't recompute them.

9.23. Stand divider 1 on the bottom, notch over the rail, left face on its mark, front
edge flush with the front stringer's face, "H" face to the right.

9.24. Plumb it both ways.

9.25. Drive two #8 x 1-1/4 through the divider into the rail face inside the notch.

9.26. Drive 1" pocket screws (jig at 1/2) from the "H" face down into the bottom. The
door hides them.

9.27. Repeat 9.23 to 9.26 for dividers 2 to 5. Dividers 2 and 4 each cover a rail
joint: screw into both rail ends.

### Top-front stringers

9.28. Measure between the dividers at the top front for each bay (nominal: bay 1
30-13/64, bays 2 to 5 29-39/64, bay 6 29-7/8) and cut each stringer to fit.

9.29. Drill a 1" pocket (jig at 1/2) near the top of each divider face for every
stringer end that meets it, on the "H" side where the doors hide them.

9.30. Bay 1's left end: screw a 2x2 offcut block to the tall cabinet's right side,
directly above door 1's packer at the door plane, with #8 x 1-1/4, piloted. (See note
5 on this screw.)

9.31. Bay 6's right end: screw a 2x2 offcut block to the right wall the same way, into
the stud found in 7.2 if there is one, drywall anchors if not. The slab bears on it;
the rail carries the load.

9.32. Fit each stringer with its top on line E and its front face flush with the
divider fronts. Pocket-screw the ends into the dividers, and screw the two end stringers
to their blocks.

### Check

9.33. Check every bay: divider plumb, top edges on line E, front faces in one plane along
a string, 15-3/8 from the wall.

---

## Stage 10 — Kicks

All 5/8 MDF, 4-15/16 tall. #8 x 1-1/4, two per sleeper, heads countersunk (they get
filled in Stage 12). Kicks come off for cleaning under the unit.

![Kick plan](diagrams/06-kick-plan.svg)

10.1. Screw the tall kick, 18-3/8, to the front pair of tall sleepers, flush with the
tall door face (24-7/16 from the wall).

10.2. Screw the TV kick left piece, 90-11/16, to the front TV sleepers starting at the
tall cabinet, front face 13-1/2 from the wall (2-1/2 behind the door plane).

10.3. Screw the right piece, 90-5/16, on the same line. The joint lands behind cross
block 3's sleeper (109-3/64 from the left wall).

10.4. Fix a 2x2 offcut block behind where the return goes, at the tall cabinet's right
side, for the return to screw to.

10.5. Screw the 10-15/16 kick return to the block. It joins the two kick planes at the
tall cabinet's right side.

---

## Stage 11 — Hang the doors

At least three days after the last paint.

11.1. Clip the tall door on. Check it is still 1/4 from the wall side and flush at the
right; adjust if not (5.17).

11.2. Clip TV door 1 onto the packer.

11.3. Set its bottom edge flush with the stringer underside (4-15/16) and its top 1/8
under line E.

11.4. Clip on door 2. Set the 1/8 reveal to door 1 with a spacer, bottom flush with the
stringer underside.

11.5. Repeat for doors 3 to 6.

11.6. Check door 6 finishes 1/4 off the right wall. If it is more or less, the dividers
are off, not the door.

11.7. Open every door fully. Nothing may touch the wall, the tall cabinet, a neighbour
or the slab line.

---

## Stage 12 — Top slab

Two pieces of 1/2 MDF, 16 deep, that become one after filling and painting. It sits on
the three rails, the five divider tops and the six top-front stringers, all on line E,
and brings the run to 15 high.

### Fit

12.1. Measure from the centre of divider 3 to the right wall at the top (nominal
90-21/64). The right piece was cut 1/2 long (90-53/64) for this.

12.2. Cut the joint ends of both pieces square and clean on the same saw setting, tape
on the line. The left piece, 90-43/64, runs from the tall cabinet's right side to the
centre of divider 3.

12.3. Dry fit: joint over the middle of divider 3 (so it is supported along its full
depth), front edge flush with the door faces (16 from the wall), rear edge to the wall.

12.4. If the wall isn't straight, scribe the rear edge with a block plane rather than
leaving a gap at the front.

12.5. Trim the right piece to length at the wall, last.

### Fix

12.6. Glue: a bead along every divider top, every top-front stringer and the top of the
three rails. At the rear, glue is the only fixing; a 4" screw up through a 2x4 is not an
option.

12.7. Test one screw on an offcut: counterbore 1/2 diameter, 7/8 deep up into a 2x2,
then a #8 x 1" through the remaining 5/8 into a 1/2 MDF scrap. That is 3/8 of bite;
anything longer comes through the top.

12.8. Set both pieces in place. Glue the two joint end faces and pull them together.

12.9. From below, through the top-front stringers only, counterbore and screw as in
12.7: three per stringer, 1" back from the front edge. A right-angle attachment or a
stubby driver fits in the 12-1/2 bay.

12.10. At the joint, screw both pieces through the bay 3 and bay 4 stringers within 3" of
the joint.

12.11. Clamp a straight 2x4 offcut across the joint on top while it dries so both faces
stay coplanar.

12.12. Wipe the squeeze-out.

12.13. If a divider top won't pull up tight under the slab on glue alone, toe-screw one
#6 x 1-5/8 from the divider's "H" face, 1" below its top edge, angled up into the slab
at 45°.

### Hide the seam

12.14. Next day, fill the seam with 2-part filler, spread with a wide spreader, slightly
proud. Fill any dents and the kick screw heads while it is mixed.

12.15. Sand flat with 220 on a block. Run your hand across the joint with a torch held
low; if you can feel it, fill again.

12.16. Prime the whole top face and front edge. Sand 220. Second primer coat on the seam
area if you can still see a line.

12.17. Two colour coats, the same black eggshell as the doors.

12.18. While the brush is wet, paint the front faces of the six top-front stringers
black; they show through the 1/8 reveal from a low angle. Touch up the kick screw heads.

12.19. Let it cure a week before loading it.

If a hairline opens at the seam after a season, fill it with paintable caulk, wipe
flush and touch up with a small brush. Eggshell makes this invisible; gloss does not.

---

## Appendix A — Hardware by stage

Prices, quantities to buy and the tool list are in `01-materials-and-tools.md`; the
design options and unit prices are in `08-cost-reduction-options.md`. You don't need
either to build.

| Fastener | Where |
|---|---|
| Pocket screws 1" coarse | tall box (4.4, 4.5), divider feet (9.26), top-front stringers (9.32) |
| Pocket screws 2-1/2" coarse | tall rails (4.6, 4.7) |
| 1" brads or #6 x 3/4 | hardboard back (4.11) |
| 5 x 12 mm Euro or #6 x 1/2 | hinge plates on the dividers (5.10) — not on the shopping list, note 3 |
| #8 x 1-1/4 | packer (5.12), end blocks (9.30, 9.31), bottoms (9.22), dividers to rails (9.25), kicks (Stage 10) |
| #8 x 2-1/2 construction | stringers to sleepers and cross blocks (Stage 9) |
| #10 x 4" structural (GRK R4) | tall rails (8.8, 8.9), TV rails (9.2), rear stringer (9.13) |
| #8 x 1" | slab from below (12.9) — not on the shopping list, note 3 |
| #6 x 1-5/8 | divider toe-screws, only if needed (12.13) — not on the shopping list, note 3 |
| Shelf pins, 5 mm | 4 per shelf, 12 total |
| Hinges, half overlay, 0 mm plate | 17 |

---

## Notes on this rewrite

Where the old guides disagreed with each other or with the cut list. I flagged these
rather than changing the build.

1. **When to trim the doors.** Old guide 2 said to finish the doors "against the real
   installed run", but old guide 4 trims them before painting, which is before install.
   This guide follows guide 4 and the documented order of work (trim in Stage 5, sized
   from the wall check), with the recut rule kept in 9.6 if bay 6 comes out short.
2. **Screw bite at the studs.** `CUTLIST.md` says the #10 x 4" leaves 2" in the stud
   (TV rails), and old guide 6 says 1-7/8 (tall rails). The old fixing diagram points
   out that a 2x4 stud is only 1-1/2 deep, so the tip comes out the back of the stud by
   1/2 (TV) or 3/8 (tall). Worth knowing if anything runs behind that wall. The screw
   size is unchanged.
3. **Screws missing from the shopping list.** The steps call for #8 x 1" (slab),
   #6 x 1-5/8 (divider toe-screws, only if needed) and 5 x 12 mm Euro or #6 x 1/2 (plates
   on the dividers). None are in `01-materials-and-tools.md`.
4. **Packer screw length.** The shopping list gives #8 x 1-1/4 for the packer, but the
   packer (5/8) plus the tall side (5/8) is exactly 1-1/4, so the tip reaches the inside
   face of the side. A #8 x 1" stays 1/4 short.
5. **End-block screws.** Old guide 3 fixes the bay 1 and bay 6 2x2 end blocks with
   #8 x 1-1/4 and says that gives "1/2 bite in 5/8 MDF". Through a 1-1/2 block, a 1-1/4
   screw doesn't reach the MDF or the wall at all. It needs a counterbore, a longer
   screw, or driving from inside the tall cabinet.
6. **Kicks or doors first.** Old guide 3 step 10 said doors, then kicks. Old guide 6 and
   its order diagram said kicks, then doors. This guide uses kicks first.
7. **Slab depth.** Old guide 6 said to check the wall's lean "before cutting the slab",
   but the slab was already cut 16 deep in the cutting stage. The check is now 9.7, while
   the rails go up; 16 covers up to a 1/4 lean.
8. **Packer paint.** The packer wasn't in the old paint list. It shows in bay 1 when door
   1 is open, so it is listed with the spruce parts.
9. **Packer position.** Old guide 4 gave it by line C and the TV door plane. Stage 5
   puts those on the box itself (2" above its bottom edge, 8-7/16 back from the side's
   front edge) so it can go on in the shop, matching the Fusion model.
10. **Tall door cup spacing.** Old guide 4 called the cups "every 18-15/16", but the five
    listed positions (3-1/2 to 79-3/16) are evenly spaced at 18-59/64 and rounded. Use the
    listed positions; the cups and plates use the same numbers, so they line up.
11. **Order diagram.** `diagrams/06-order.svg` is left out because it refers to the old
    guide numbers; this guide's stage order replaces it. Its bay 6 check is step 9.6.

The old guides `00` to `08` are unchanged.
