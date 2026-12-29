"""Notes printed under each diagram (svgkit.Canvas.save looks the file up here).

Each entry: file name -> (panel title, [note, ...]). A note that starts with "WARNING"
prints in red. Keep these in step with guides/build: every number here is also in the
step the diagram sits next to, and comes from CUTLIST.md.
"""

NOTES = {
    # ---------------- Stage 1 (done)
    "02-saw-guide.svg": ("Stage 1: saw guide (done)", [
        "Fence: 3 x 97 strip of 1/2 MDF, ripped off a factory edge. Base: 8 x 96 hardboard strip.",
        "Glue and screw the fence on the base, factory edge outward, about 3 of base on the cut side.",
        "One pass of the saw trims the base. From then on the base edge is the cut line: clamp it on the mark.",
        "Fresh 40-tooth blade. Spruce: tape the line, good face down. MDF doors: tape both faces, show face down.",
    ]),
    "02-nest-spruce-58.svg": ("Stage 1: 5/8 spruce sheet (done)", [
        "Needs a true 48 x 96 sheet: 23-11/16 + kerf + 23-11/16 = 47-1/2.",
        "Rip 23-11/16 full length, cross-cut the tall left side at 82-11/16.",
        "Five blanks at 17-1/4 from the 24-3/16 strip: top and bottom 23-11/16 x 17-1/8, three shelves 23-1/16 x 17-1/16.",
        "Shelves are 5/8 short of the front edge and 1/16 narrow so they drop onto the pins.",
    ]),
    "02-nest-spruce-12.svg": ("Stage 1: 1/2 spruce sheet (done) and the divider notch (Stage 2)", [
        "Three 15-3/8 strips; each gives one TV bottom and two dividers 15-3/8 x 12-1/2.",
        "Bottoms: 60-9/16, 60-13/64, 60-15/64. Six dividers come off: use the flattest five, one is spare.",
        "Notch every divider's rear top corner 3-1/2 down x 1-1/2 in: hand saw both shoulders, chisel the waste.",
        "The inset shows the RIGHT face: front edge on the left, notch on the right. Pencil the H on this face.",
    ]),
    "02-nest-mdf-58.svg": ("Stage 1: 5/8 MDF sheets, Nest A (done)", [
        "Sheet 1: tall right side 82-11/16 x 23-11/16 (the exposed face, keep it scratch-free), tall door blank 83-3/16 x 18-1/8, TV kick left 90-11/16.",
        "Sheet 2: six TV door blanks 30-31/64 x 14-3/8, TV kick right 90-5/16, tall kick 18-3/8, kick return 10-15/16.",
        "Door blanks are 1/2 long on purpose: they are trimmed in Stage 5.",
        "All kicks are 4-15/16 tall.",
    ]),
    "02-nest-mdf-12-hardboard.svg": ("Stage 1: 1/2 MDF and hardboard (done)", [
        "1/2 MDF: 3 fence strip first, then two 16 slab strips.",
        "Slab left piece cut to 90-43/64. Right piece left at 90-53/64 (1/2 long); it is trimmed at the wall in Stage 12.",
        "Hardboard: tall back 82-11/16 x 18-3/8, then the 8 saw-guide base strip.",
        "Keep the leftovers: paint test panels, hinge-plate template, shelf-pin template.",
    ]),
    # ---------------- Stage 2
    "02-sticks.svg": ("Stage 2, steps 2.1 to 2.9: crosscut plan", [
        "Square one end of every board first and measure every length from it. Kerf 1/8 after each cut.",
        "Straightest three 2x4s become the TV rails. The 60-11/32 rail is the MIDDLE one.",
        "Straightest six 2x2s are boards #1 to #6 (bottom stringers). Board #8 stays whole for the 18 sleepers.",
        "Top-front stringers are the model's lengths. The cut list prefers 31 blanks trimmed to fit in Stage 9.",
        "Already cut to these lengths? Bays 1 to 5 fit if each divider goes on its mark. Bay 6 (29-7/8) depends on the right wall: check the run is 181 at step 9.6.",
        "Leftovers are under 6 on six boards: there is no spare 2x2 length for a recut. Keep them for sleepers and end blocks.",
    ]),
    "stage02-small-parts.svg": ("Stage 2, steps 2.3, 2.4, 2.10 to 2.17: marks and small parts", [
        "Divider: H on the RIGHT face (the door hinged on it sits to its right). Front edge left, notch right in this view.",
        "Pencil the part name and an arrow to the front edge on a hidden face of every piece.",
        "Packer: 5/8 thick, 3 x 11, from a 5/8 spruce offcut (MDF also works).",
        "Tall rails: plane the round factory edges off the REAR face so the hardboard nails flat. TV rails need no planing.",
        "Mark one end of the 60-11/32 TV rail MIDDLE.",
        "Number the TV door blanks 1 to 6 on the back, 1 next to the tall cabinet.",
    ]),
    "stage02-packer-cut.svg": ("Step 2.10: door 1's hinge packer", [
        "One piece, 5/8 thick x 3 wide x 11 tall. Spruce offcut preferred (MDF also works). Grain runs the 11 way.",
        "Lay it out on two factory edges of the offcut so only two cuts are needed. Leave the pencil line on the waste side.",
        "Pencil FRONT on the 11 edge that will face the room, and TOP/BOTTOM on the ends. The plate holes are not centred: 1-1/2 and 8-7/8 up from the BOTTOM end.",
        "Do not drill it now. Stage 5 glues it to the tall right side (bottom end on line C, front edge on the TV door plane) and then drills the plate holes 37 mm from the FRONT edge.",
        "Screw it on with #8 x 1 (step 5.12): #8 x 1-1/4 reaches the inside face of the tall side.",
        "Its exposed faces get 1 primer and 1 colour in Stage 6: it shows in bay 1 when door 1 opens.",
    ]),
    # ---------------- Stage 3
    "stage03-tall-sides.svg": ("Stage 3, steps 3.1 to 3.8: holes in the tall sides", [
        "Both sides lie inside face up. Measure every height from the side's bottom edge.",
        "Pin rows 37 mm (1-15/32) from the front edge and from the rear edge, 32 mm apart, 5 mm, 1/2 deep with a stop collar.",
        "Rows run from 6-5/8 above the bottom edge (6 above the bottom panel) to 6-5/8 below the top edge, clear of the rails.",
        "No pin within 1 of 22-7/16, 41-3/8 or 60-1/4 (red bands): the hinge plate and arm stand in the shelf's path there.",
        "Left side only: five plate positions 37 mm from the front edge, centred at 3-1/2, 22-7/16, 41-3/8, 60-1/4, 79-3/16.",
        "WARNING: a hole right through the MDF right side shows on the exposed face. Use the stop collar.",
    ]),
    # ---------------- Stage 4
    "03-tall-box-front.svg": ("Stage 4, steps 4.1 to 4.8: pocket screws", [
        "Pockets go in the ENDS of the top, bottom and rails, screwing into the sides. Never in the sides.",
        "Top and bottom: jig at 5/8, three pockets per end, first 1-1/2 from an edge, none within 2 of the front-left corner. 1 coarse screws.",
        "Rails: jig at 1-1/2, two pockets per end, 1 from each long edge. 2-1/2 coarse screws.",
        "Glue on every joint. MDF right side: pilot 3/32 and stop when snug, or it strips.",
    ]),
    "03-tall-box-section.svg": ("Stage 4, steps 4.3 to 4.13: box layout", [
        "Top and bottom stand on their ends between the sides, flush front and rear.",
        "Top rail tight under the top, bottom rail on the bottom, both at the rear, planed face to the rear.",
        "Back 82-11/16 x 18-3/8 over the rear edges, nails or #6 x 3/4 every 6 into sides, top, bottom and rails.",
        "Check the front diagonals before the back and again before the last nails. Box is 23-13/16 deep with the back.",
    ]),
    # ---------------- Stage 5
    "04-doors-closed-elevation.svg": ("Stages 5 and 11: door sizes and reveals", [
        "Tall door 82-11/16 x 18-1/8: flush with the tall right side, 1/4 off the left wall, hinged at the wall.",
        "TV doors 29-63/64 x 14-3/8: bottom flush with the front stringer underside (4-15/16), top 1/8 under the slab.",
        "1/8 between TV doors, 1/4 at the tall cabinet and at the right wall.",
        "Every TV door hinges on its LEFT edge and opens right. Hang tall door first, then 1 to 6 from the tall cabinet.",
    ]),
    "04-hinge-plan-detail.svg": ("Stage 5: how the hinges land", [
        "All 17 hinges: half overlay (9 mm cover), 0 mm plate, 35 mm cup, 110 degrees.",
        "Doors 2 to 6: plates on the divider's RIGHT face, 37 mm back from its front edge. Plate screws 12 mm max in 1/2 ply.",
        "Door 1: plates on a 5/8 packer on the tall cabinet's right side, packer front edge on the TV door plane.",
        "As built the cover is 11/32 to 23/64; the hinge's cover screw takes up the rest.",
    ]),
    "stage05-door-cups.svg": ("Stage 5, steps 5.4 to 5.8: hinge cups", [
        "Door face DOWN on scrap: the hinge edge (left as seen from the room) is on your RIGHT.",
        "Cup centres 7/8 (22.5 mm) in from the hinge edge.",
        "Tall door: five cups at 3-1/2, 22-7/16, 41-3/8, 60-1/4, 79-3/16 from the bottom edge.",
        "TV doors: two cups, 3-1/2 from the top and bottom edges.",
        "35 mm Forstner with a depth stop at 12.5 mm, leaving 3 mm. Go slowly: MDF burns.",
    ]),
    "stage05-divider-plates.svg": ("Stage 5, steps 5.9 and 5.10: plates on the dividers", [
        "On the H (right) face of dividers 1 to 5. Front edge on the left in this view, notch on the right.",
        "Holes 37 mm back from the front edge, 32 mm apart, centred 1-1/2 and 8-7/8 above the divider's bottom edge.",
        "Screws: 5 x 12 mm Euro or #6 x 1/2, pilot 2 mm, glue dab under each plate.",
        "WARNING: the 15 mm screws in the hinge box come through 1/2 ply.",
    ]),
    "stage05-packer.svg": ("Stage 5, steps 5.11 to 5.14: door 1's packer", [
        "On the OUTER face of the tall right side. Front edge on the left in this view.",
        "Packer front edge 8-7/16 back from the side's front edge (the TV door plane, 15-3/8 from the wall).",
        "Bottom 2 above the cabinet's bottom edge (line C), 3 wide toward the wall, 11 tall, stopping 1-1/2 under line E.",
        "Plate holes 37 mm back from the packer's front edge, centred 3-1/2 and 10-7/8 above the cabinet's bottom edge.",
        "Glue and screw it on before painting. The shopping list says #8 x 1-1/4, but that reaches the inside face of the side; a #8 x 1 stays 1/4 short.",
    ]),
    # ---------------- Stage 6
    "stage06-paint-schedule.svg": ("Stage 6: paint", [
        "WARNING: prime both faces of every 5/8 MDF piece in the same session and store flat, or it bows.",
        "Seal cut MDF edges first: brush primer, dry, sand 220. BIN shellac on any edge that still fuzzes.",
        "Doors and tall right side: 2 primer, 2 colour. Kicks, spruce and packer: 1 primer, 1 colour. Slab: primer only until Stage 12.",
        "The 2x2s and 2x4s are not painted. Leave the divider notches bare.",
        "Water-based enamel self-levels: do not go back over a wet area.",
    ]),
    # ---------------- Stage 7
    "06-wall-elevation.svg": ("Stage 7: mark the walls", [
        "Mark stud centres between 4 and 20 off the floor, tape above the panelling line.",
        "Find the left-wall studs and the right-wall stud 15 out for the bay 6 end block.",
        "Find the floor high spot: all heights are from there.",
        "Line F 19-15/16 on both end walls. Level line E 19-7/16 along the rear wall. Mark A 4-15/16 and B 6-7/16 off line E with a tape.",
    ]),
    # ---------------- Stage 8
    "06-sleeper-plan.svg": ("Stages 8 and 9: the 18 sleepers", [
        "2x2 on end, 4-3/4 long, shimmed to line A. Cut from board #8 and the 2x2 leftovers.",
        "Tall cabinet (Stage 8): four, one per corner; front pair's front face 23-13/16 from the wall.",
        "TV run (Stage 9): seven rear sleepers tight to the wall, seven front ones with their front face 12-7/8 from the wall.",
        "TV positions: left end, the five divider centres, right end.",
    ]),
    "06-tall-fixing-section.svg": ("Stages 8 and 9: wall screws", [
        "#10 x 4 into every stud. A 2x4 stud is 3-1/2 deep into the wall.",
        "Tall cabinet rails: rail 1-1/2 + hardboard 1/8 + drywall 1/2 = 2-1/8 stack, 1-7/8 in the stud.",
        "TV rails and the bottom rear stringer: 2 stack, 2 in the stud.",
        "Leaning left wall: shim between the side and the wall at both rail heights (7-5/16 and 85-1/4). Check plumb after each screw.",
    ]),
    # ---------------- Stage 9
    "03-ladder-section.svg": ("Stage 9: the ladder in section", [
        "Rails first, top on line E. The run is only as straight as the rails: string along them, shim to 1/16.",
        "Rear stringer top on line B, tight to the wall, levelled end to end: the datum for the bottom.",
        "Front stringer face 15-3/8 from the wall; front sleepers' face 12-7/8 (the kick screws there).",
        "Dividers stand on the bottoms (line C), notch over the rail, front edge flush with the front stringer.",
        "Top-front stringers: top on line E, front flush with the divider fronts.",
    ]),
    "03-ladder-exploded.svg": ("Stage 9: build order, bottom up", [
        "Rails, rear sleepers, rear stringer, cross blocks, front sleepers and front stringer, bottoms, dividers, top-front stringers.",
        "2x2 into 2x2: two #8 x 2-1/2 per joint, glue on the cross blocks.",
        "Bottoms: #8 x 1-1/4 every 12 into the stringers, two into each cross block.",
        "Dividers: two #8 x 1-1/4 into the rail inside the notch, 1 pocket screws from the H face into the bottom.",
    ]),
    "03-ladder-plan.svg": ("Stage 9, steps 9.8 to 9.22: bottom ladder", [
        "Stringers in three pieces, front and rear: 60-9/16, 60-13/64, 60-15/64. Joints under dividers 2 and 4.",
        "Seven cross blocks 12-3/8: against the tall cabinet, under each divider centre, at the right wall.",
        "Divider centres from the tall cabinet: 30-29/64, 60-9/16, 90-43/64, 120-49/64, 150-7/8.",
        "Bottoms 15-3/8 deep, rear edge to the wall (scribe if it wanders), joints centred over cross blocks 2 and 4.",
    ]),
    "03-ladder-elevation.svg": ("Stage 9: the whole wall, doors off", [
        "TV rails 60-21/64 + 60-11/32 (middle) + 60-21/64, joints at 60-21/64 and 120-43/64 from the tall cabinet, inside dividers 2 and 4.",
        "Divider left faces from the tall cabinet: 30-13/64, 60-5/16, 90-27/64, 120-33/64, 150-5/8. Set them to these; don't recompute.",
        "Top-front stringers: bay 1 30-13/64, bays 2 to 5 29-39/64, bay 6 29-7/8. Bay 1 and bay 6 ends screw to 2x2 end blocks.",
        "Slab joint over the middle of divider 3.",
    ]),
    # ---------------- Stage 10
    "06-kick-plan.svg": ("Stage 10: kicks", [
        "All 5/8 MDF, 4-15/16 tall, #8 x 1-1/4, two per sleeper, heads countersunk and filled in Stage 12.",
        "Tall kick 18-3/8 flush with the tall door face, 24-7/16 from the wall.",
        "TV kick 90-11/16 + 90-5/16, face 13-1/2 from the wall (2-1/2 behind the doors), joint behind cross block 3's sleeper.",
        "Return 10-15/16 joins the two planes at the tall cabinet's right side, on a 2x2 block.",
    ]),
    # ---------------- Stage 12
    "stage12-slab-plan.svg": ("Stage 12: slab", [
        "Left piece 90-43/64 from the tall cabinet to the middle of divider 3. Right piece cut square at the joint, trimmed at the wall last.",
        "Front edge flush with the door faces (16 from the wall). Scribe the rear edge rather than leave a gap at the front.",
        "Glue on every divider top, every top-front stringer and the three rails. At the rear glue is the only fixing.",
        "Three screws up through each top-front stringer, 1 back from the front edge, plus one each side of the joint within 3 (bays 3 and 4).",
        "Clamp a straight 2x4 across the joint while it dries.",
    ]),
    "stage12-slab-screw.svg": ("Stage 12, step 12.7: screw from below", [
        "Counterbore 1/2 diameter, 7/8 deep up into the stringer.",
        "#8 x 1 through the remaining 5/8 of stringer gives 3/8 in the 1/2 slab.",
        "WARNING: anything longer comes through the top. Test one on an offcut first.",
    ]),
    # ---------------- index
    "06-order.svg": ("The 12 stages", [
        "Stages 1 to 6 are in the shop, 7 to 12 on the wall. Each stage is one file in guides/build.",
        "Paint before install: the ladder is built from painted parts.",
        "Wait 2 days after the last coat to build the ladder, 3 to hang doors, a week to load the slab.",
    ]),
}
