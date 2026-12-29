"""Diagrams for steps of guides/build that had words only.

  stage02-small-parts.svg      divider marks, packer, rail marks, door numbers
  stage02-packer-cut.svg       step 2.10: cutting and marking door 1's packer
  stage03-tall-sides.svg       shelf-pin rows and hinge-plate holes on the two tall sides
  stage05-door-cups.svg        hinge cups on the back of the tall door and a TV door
  stage05-divider-plates.svg   hinge-plate holes on a divider's "H" face
  stage05-packer.svg           door 1's packer on the tall right side, with its plates
  stage06-paint-schedule.svg   the four paint sessions and the cure times
  stage12-slab-plan.svg        slab pieces, joint, glue lines and screw positions
  stage12-slab-screw.svg       the counterbored screw up through a top-front stringer

Every number comes from CUTLIST.md or the guide step named beside it. Notes under each
drawing come from diagram_notes.py.
"""
import os

from svgkit import Canvas, MAT, frac, LINE, DIM


def q(x):
    return round(x * 64) / 64.0


def f(x):
    return frac(q(x))


MM = 1 / 25.4
T58, T12, LUM, RAIL_H = 0.625, 0.5, 1.5, 3.5
GREY = "#666"
HOLE = "#1f4e79"

# CUTLIST tall carcass
TALL_H = q(82 + 11 / 16.)
TALL_D = q(23 + 11 / 16.)
# shelf pins and plates (Stage 3): 37 mm from the edges, 32 mm pitch, 5 mm holes
INSET = q(1 + 15 / 32.)
PITCH = 32 * MM
PIN_LOW = q(T58 + 6)                 # 6 above the inside of the bottom (6-5/8 from the edge)
PIN_HIGH = q(TALL_H - T58 - 6)
PLATES = [3.5, q(22 + 7 / 16.), q(41 + 3 / 8.), q(60 + 1 / 4.), q(79 + 3 / 16.)]
SKIP = PLATES[1:4]
ROWS = [PIN_LOW + k * PITCH for k in range(200) if PIN_LOW + k * PITCH <= PIN_HIGH + 1e-9]
ROWS_KEPT = [r for r in ROWS if all(abs(r - h) >= 1.0 for h in SKIP)]

# doors (Stage 5)
TALL_DOOR_W = q(18 + 1 / 8.)
TV_DOOR_W, TV_DOOR_H = q(29 + 63 / 64.), q(14 + 3 / 8.)
CUP_R = 35 * MM / 2
CUP_OFF = 22.5 * MM

# divider
DIV_D, DIV_H = q(15 + 3 / 8.), q(12 + 1 / 2.)
NOTCH_UP, NOTCH_IN = 3.5, 1.5
DIV_PLATES = [1.5, q(8 + 7 / 8.)]

# packer
PK_W, PK_H, PK_BOT = 3.0, 11.0, 2.0
PK_FRONT_BACK = q(8 + 7 / 16.)       # packer front edge back from the side's front edge
PK_PLATES = [3.5, q(10 + 7 / 8.)]    # above the tall cabinet's bottom edge
LINE_A, LINE_C, LINE_E = q(4 + 15 / 16.), q(6 + 15 / 16.), q(19 + 7 / 16.)

# TV run (CUTLIST "TV divider positions", from the tall cabinet's right side)
TV_W, TV_D = 181.0, 16.0
DIV_LEFT = [q(30 + 13 / 64.), q(60 + 5 / 16.), q(90 + 27 / 64.), q(120 + 33 / 64.), q(150 + 5 / 8.)]
SLAB_L = q(90 + 43 / 64.)
SLAB_R = q(90 + 21 / 64.)
TV_CARCASS = q(15 + 3 / 8.)


def _hole_pair(c, x, yc, r=2.2):
    """Two 5 mm plate holes 32 mm apart in height, centred on yc."""
    for dy in (-PITCH / 2, PITCH / 2):
        c.circle(x, yc + dy, r, fill=HOLE)


def _title(c, x, y, s, size=13):
    c.text(x, y, s, size=size, anchor="start", weight="bold")


# ---------------------------------------------------------------------------
def small_parts(path):
    c = Canvas(64, 24, scale=16.0, margin=0.6, flip_y=True,
               title="Stage 2 - marks and small parts")
    # 1. divider right face: front left, notch right
    ox, oy = 1.5, 5.0
    _title(c, ox, oy + DIV_H + 4.2, "Divider: mark the RIGHT face")
    xr = ox + DIV_D
    c.poly([(ox, oy), (xr, oy), (xr, oy + DIV_H - NOTCH_UP), (xr - NOTCH_IN, oy + DIV_H - NOTCH_UP),
            (xr - NOTCH_IN, oy + DIV_H), (ox, oy + DIV_H)], fill=MAT["spruce12"], sw=1.5)
    c.rect(xr - NOTCH_IN, oy + DIV_H - NOTCH_UP, NOTCH_IN, NOTCH_UP, fill=MAT["waste"], stroke=DIM,
           sw=0.8, dash="4 3")
    c.text(ox + DIV_D / 2 - 1.0, oy + DIV_H / 2, "H", size=44, weight="bold", color=DIM)
    c.line(ox + 2.0, oy + 2.0, ox + 0.5, oy + 2.0, stroke=LINE, sw=2.0)
    c.poly([(ox + 0.4, oy + 2.0), (ox + 1.0, oy + 2.35), (ox + 1.0, oy + 1.65)], fill=LINE)
    c.text(ox + 2.2, oy + 2.0, "arrow to the front edge", size=10, anchor="start")
    c.dim_h(ox, xr, oy - 1.0, witness=oy, offset_px=12)
    c.dim_v(oy, oy + DIV_H, ox - 0.8, witness=ox)
    c.dim_h(xr - NOTCH_IN, xr, oy + DIV_H + 1.0, witness=oy + DIV_H)
    c.dim_v(oy + DIV_H - NOTCH_UP, oy + DIV_H, xr + 0.9, witness=xr, offset_px=12)
    c.text(ox, oy - 2.6, "FRONT (room)", size=10, anchor="start", weight="bold")
    c.text(xr, oy - 2.6, "REAR (wall)", size=10, anchor="end", weight="bold")

    # 2. packer
    px, py = 23.0, 5.0
    _title(c, px - 1.0, oy + DIV_H + 4.2, "Door 1 packer")
    c.rect(px, py, PK_W, PK_H, fill=MAT["spruce58"], sw=1.5)
    c.label(px + PK_W / 2, py + PK_H / 2, ["5/8", "spruce", "or MDF", "offcut"], size=10)
    c.dim_h(px, px + PK_W, py - 1.0, witness=py, offset_px=12)
    c.dim_v(py, py + PK_H, px - 0.8, witness=px)

    # 3. rails
    rx, ry = 32.0, 10.0
    _title(c, rx, oy + DIV_H + 4.2, "Rails: mark and plane")
    # tall rail end view: 1-1/2 x 3-1/2, rounded arris on the rear face planed off
    c.rect(rx, ry, LUM, RAIL_H, fill=MAT["2x4"], sw=1.5)
    for yy in (ry, ry + RAIL_H):
        c.circle(rx, yy, 3.0, fill=DIM)
    c.text(rx - 0.5, ry + RAIL_H / 2, "REAR", size=10, anchor="end", weight="bold", color=DIM)
    c.label(rx + LUM + 0.5, ry + RAIL_H / 2,
            ["tall rail, end view:", "plane the round", "edges off the", "REAR face (red)"],
            size=10, anchor="start")
    c.dim_v(ry, ry + RAIL_H, rx + LUM + 7.6, witness=rx + LUM)
    c.dim_h(rx, rx + LUM, ry - 1.0, witness=ry, offset_px=12)
    c.rect(rx, 3.2, 12.0, 1.2, fill=MAT["2x4"], sw=1.2)
    c.text(rx + 0.4, 3.8, "MIDDLE", size=11, anchor="start", weight="bold", color=DIM)
    c.text(rx + 3.4, 3.8, "<- end of the 60-11/32 TV rail", size=9, anchor="start")

    # 4. door numbers
    dx, dy = 47.0, 5.0
    _title(c, dx, oy + DIV_H + 4.2, "TV doors: number the backs")
    w, h = 2.6, 1.6
    for i in range(6):
        x = dx + i * (w + 0.3)
        c.rect(x, dy + 6.0, w, h, fill=MAT["mdf58"], sw=1.2)
        c.text(x + w / 2, dy + 6.0 + h / 2, str(i + 1), size=13, weight="bold")
    c.text(dx, dy + 4.6, "1 is next to the tall cabinet,", size=10, anchor="start")
    c.text(dx, dy + 3.6, "6 is at the right wall", size=10, anchor="start")
    return c.save(path)


# ---------------------------------------------------------------------------
def packer_cut(path):
    """Step 2.10: cutting door 1's packer blank from a 5/8 offcut."""
    c = Canvas(34, 18, scale=22.0, margin=0.6, flip_y=True,
               title="Step 2.10 - cut door 1's hinge packer")
    # offcut with the packer laid out on it, grain running the 11 way
    ox, oy = 1.5, 2.0
    OW, OH = 6.5, 13.0
    c.rect(ox, oy, OW, OH, fill=MAT["waste"], stroke=GREY, sw=1.0, dash="5 3")
    c.text(ox + OW / 2, oy + OH + 0.6, "5/8 spruce or MDF offcut", size=10, color=GREY)
    px, py = ox + 0.0, oy + 0.0           # use two factory edges: no planing needed
    c.rect(px, py, PK_W, PK_H, fill=MAT["spruce58"], sw=1.6)
    for k in range(1, 8):                 # grain lines along the 11
        xx = px + k * PK_W / 8
        c.line(xx, py + 0.3, xx, py + PK_H - 0.3, stroke="#c8a870", sw=0.6)
    c.text(px + PK_W / 2, py + PK_H / 2, "PACKER", size=12, rotate=-90, weight="bold")
    c.line(px + PK_W, py - 0.4, px + PK_W, py + PK_H + 0.4, stroke=DIM, sw=1.2, dash="6 3")
    c.line(px - 0.4, py + PK_H, px + OW * 0.75, py + PK_H, stroke=DIM, sw=1.2, dash="6 3")
    c.text(ox + OW + 0.3, py + PK_H, "cut lines", size=9, anchor="start", color=DIM)
    c.dim_h(px, px + PK_W, py - 0.9, witness=py, offset_px=12)
    c.dim_v(py, py + PK_H, px - 0.8, witness=px)
    c.text(px + 0.1, py + 0.35, "factory corner", size=8, anchor="start", color=GREY)

    # face view with the marks to pencil on
    fx, fy = 13.0, 2.0
    _title(c, fx - 1.5, fy + PK_H + 2.0, "Exposed face (as seen from the right)")
    c.rect(fx, fy, PK_W, PK_H, fill=MAT["spruce58"], sw=1.6)
    c.text(fx + PK_W / 2, fy + PK_H + 0.6, "TOP", size=11, weight="bold", color=DIM)
    c.text(fx + PK_W / 2, fy - 1.9, "BOTTOM (sits on line C)", size=11, weight="bold", color=DIM)
    c.text(fx - 0.3, fy + PK_H / 2, "FRONT edge", size=10, rotate=-90, weight="bold", anchor="middle")
    c.text(fx + PK_W + 0.5, fy + PK_H / 2, "wall side", size=10, rotate=-90, anchor="middle", color=GREY)
    # where the plate holes will land later (Stage 5.13), relative to the packer's bottom end
    hx = fx + 37 * MM
    for h in PK_PLATES:
        _hole_pair(c, hx, fy + (h - PK_BOT), r=2.6)
    c.dim_v(fy, fy + PK_PLATES[0] - PK_BOT, fx + PK_W + 1.6, witness=fx + PK_W, offset_px=12)
    c.dim_v(fy, fy + PK_PLATES[1] - PK_BOT, fx + PK_W + 3.4, witness=fx + PK_W, offset_px=12)
    c.dim_h(fx, hx, fy - 0.9, text="37 mm", witness=fy, fit="left")
    c.text(fx + PK_W + 4.4, fy + 4.0, "plate holes:", size=9, anchor="start", color=HOLE)
    c.text(fx + PK_W + 4.4, fy + 3.3, "drill in Stage 5,", size=9, anchor="start", color=HOLE)
    c.text(fx + PK_W + 4.4, fy + 2.6, "not now", size=9, anchor="start", color=HOLE)

    # edge view: thickness
    ex, ey = 27.0, 2.0
    _title(c, ex - 1.5, ey + PK_H + 2.0, "Edge view")
    c.rect(ex, ey, T58, PK_H, fill=MAT["spruce58"], sw=1.6)
    c.dim_h(ex, ex + T58, ey - 0.9, witness=ey, offset_px=12)
    c.text(ex - 0.4, ey + PK_H / 2, "glued face (to the tall side)", size=9, rotate=-90, color=GREY)
    return c.save(path)


# ---------------------------------------------------------------------------
def tall_sides(path):
    c = Canvas(70, TALL_H + 14, scale=7.5, margin=0.6, flip_y=True,
               title="Stage 3 - shelf-pin and hinge-plate holes in the two tall sides, inside faces up")
    by = 7.0

    def side(ox, name, fill, plates, front_left):
        _title(c, ox, by + TALL_H + 5.4, name, size=12)
        c.rect(ox, by, TALL_D, TALL_H, fill=fill, sw=1.5)
        fx = ox if front_left else ox + TALL_D          # front edge x
        rx = ox + TALL_D if front_left else ox          # rear edge x
        sgn = 1 if front_left else -1
        c.text(fx, by - 1.6, "FRONT edge", size=10, anchor="start" if front_left else "end",
               weight="bold")
        c.text(rx, by - 1.6, "rear edge", size=10, anchor="end" if front_left else "start")
        # skipped bands
        for h in SKIP:
            c.rect(ox, by + h - 1.0, TALL_D, 2.0, fill="#f6d5d0", stroke="none")
        # pin rows
        for x in (fx + sgn * INSET, rx - sgn * INSET):
            for r in ROWS_KEPT:
                c.circle(x, by + r, 1.3, fill=LINE)
        # plate holes
        if plates:
            for h in PLATES:
                _hole_pair(c, fx + sgn * INSET, by + h)
                c.text(fx + sgn * INSET + sgn * 1.6, by + h, "plate " + f(h),
                       size=10, anchor="start" if front_left else "end", color=HOLE)
        # bottom edge label and dims
        c.text(ox + TALL_D / 2, by - 3.2, "bottom edge", size=10)
        c.dim_v(by, by + PIN_LOW, ox - 1.2 if front_left else ox + TALL_D + 1.2,
                witness=ox if front_left else ox + TALL_D, offset_px=-12 if front_left else 12)
        c.dim_v(by + PIN_HIGH, by + TALL_H, ox - 1.2 if front_left else ox + TALL_D + 1.2,
                witness=ox if front_left else ox + TALL_D, offset_px=-12 if front_left else 12)
        c.dim_h(fx, fx + sgn * INSET, by + TALL_H + 1.5, text="1-15/32 (37 mm)",
                witness=by + TALL_H, fit="right" if front_left else "left")
        c.dim_h(ox, ox + TALL_D, by - 5.0, witness=by, offset_px=12)

    side(4.0, "LEFT side (spruce): pins + 5 plate positions", MAT["spruce58"], True, True)
    side(42.0, "RIGHT side (MDF): pins only", MAT["mdf58"], False, False)
    # legend
    lx = 35.0
    c.circle(lx, by + 30, 1.3, fill=LINE)
    c.label(lx, by + 27.5, ["pin hole", "5 mm, 1/2 deep"], size=9)
    _hole_pair(c, lx, by + 22)
    c.label(lx, by + 19.0, ["plate holes", "5 mm, 32 mm", "apart"], size=9, color=HOLE)
    c.rect(lx - 2.0, by + 12.4, 4.0, 1.4, fill="#f6d5d0", stroke="none")
    c.label(lx, by + 10.2, ["no pins:", "1 either side", "of a plate"], size=9, color=DIM)
    return c.save(path)


# ---------------------------------------------------------------------------
def door_cups(path):
    c = Canvas(64, TALL_H + 14, scale=7.5, margin=0.6, flip_y=True,
               title="Stage 5 - hinge cups in the back face of the doors, door lying face down")
    by = 4.0
    # tall door, face down: hinge edge (left from the room) is on the RIGHT
    ox = 4.0
    _title(c, ox, by + TALL_H + 6.2, "Tall door, BACK face up", size=12)
    c.rect(ox, by, TALL_DOOR_W, TALL_H, fill=MAT["mdf58"], sw=1.5)
    he = ox + TALL_DOOR_W
    c.line(he, by, he, by + TALL_H, stroke=DIM, sw=3.0)
    c.text(he + 0.9, by + TALL_H / 2 + 10, "HINGE EDGE", size=11, rotate=-90, color=DIM,
           weight="bold")
    for h in PLATES:
        c.circle(he - CUP_OFF, by + h, CUP_R * 7.5, fill="white", stroke=LINE)
        c.text(he - CUP_OFF - CUP_R - 1.0, by + h, f(h), size=10, anchor="end", color=HOLE)
    c.dim_h(he - CUP_OFF, he, by - 1.5, text="7/8 (22.5 mm)", witness=by, fit="left")
    c.dim_h(ox, he, by + TALL_H + 1.6, witness=by + TALL_H)
    c.dim_v(by, by + TALL_H, ox - 1.2, witness=ox)
    c.text(ox + TALL_DOOR_W / 2, by - 3.2, "bottom edge", size=10)

    # TV door
    tx, ty = 27.0, by + 52.0
    _title(c, tx, ty + TV_DOOR_H + 6.2, "TV door, BACK face up (all 6 the same)", size=12)
    c.rect(tx, ty, TV_DOOR_W, TV_DOOR_H, fill=MAT["mdf58"], sw=1.5)
    he = tx + TV_DOOR_W
    c.line(he, ty, he, ty + TV_DOOR_H, stroke=DIM, sw=3.0)
    for h in (3.5, TV_DOOR_H - 3.5):
        c.circle(he - CUP_OFF, ty + h, CUP_R * 7.5, fill="white", stroke=LINE)
    c.dim_v(ty, ty + 3.5, he + 1.6, witness=he, offset_px=12)
    c.dim_v(ty + TV_DOOR_H - 3.5, ty + TV_DOOR_H, he + 1.6, witness=he, offset_px=12)
    c.dim_h(tx, he, ty + TV_DOOR_H + 1.6, witness=ty + TV_DOOR_H)
    c.dim_v(ty, ty + TV_DOOR_H, tx - 1.2, witness=tx)
    c.dim_h(he - CUP_OFF, he, ty - 1.5, text="7/8 (22.5 mm)", witness=ty, fit="left")
    c.text(tx + TV_DOOR_W / 2, ty - 3.2, "HINGE EDGE on the right (red)", size=10, color=DIM)

    # cup section, drawn 6x
    k = 6.0
    sx, sy = 27.0, by + 22.0
    _title(c, sx, sy + T58 * k + 6.0, "Cup depth (section through a cup, drawn 6x)", size=12)
    c.rect(sx, sy, 26.0, T58 * k, fill=MAT["mdf58"], sw=1.3)
    cx0, cw, cd = sx + 9.0, 35 * MM * k, 12.5 * MM * k
    c.rect(cx0, sy + T58 * k - cd, cw, cd, fill="white", sw=1.0)
    c.dim_v(sy + T58 * k - cd, sy + T58 * k, cx0 - 1.0, text="12.5 mm cup", witness=cx0,
            offset_px=-12, fit="beside")
    c.dim_v(sy, sy + T58 * k - cd, cx0 + cw + 1.0, text="3 mm left", witness=cx0 + cw,
            offset_px=12, fit="beside")
    c.dim_h(cx0, cx0 + cw, sy + T58 * k + 1.2, text="35 mm", witness=sy + T58 * k)
    c.text(sx, sy - 1.2, "back face up; show face DOWN on scrap", size=10, anchor="start")
    return c.save(path)


# ---------------------------------------------------------------------------
def divider_plates(path):
    c = Canvas(30, 20, scale=22.0, margin=0.6, flip_y=True,
               title="Stage 5 - hinge-plate holes on a divider's H (right) face")
    ox, oy = 4.0, 3.5
    xr = ox + DIV_D
    c.poly([(ox, oy), (xr, oy), (xr, oy + DIV_H - NOTCH_UP), (xr - NOTCH_IN, oy + DIV_H - NOTCH_UP),
            (xr - NOTCH_IN, oy + DIV_H), (ox, oy + DIV_H)], fill=MAT["spruce12"], sw=1.5)
    c.text(ox + DIV_D / 2 + 1.5, oy + DIV_H / 2, "H", size=60, weight="bold", color="#e8c8c0")
    hx = ox + INSET
    for h in DIV_PLATES:
        _hole_pair(c, hx, oy + h, r=3.2)
        c.leader(hx + 0.2, oy + h, hx + 2.6, oy + h + 0.9, dot=False)
        c.text(hx + 2.8, oy + h + 0.9, "plate centre " + f(h) + " up", size=11, anchor="start",
               color=HOLE)
    c.dim_h(ox, hx, oy + DIV_H + 1.0, text="1-15/32 (37 mm)", witness=oy + DIV_H, fit="right")
    c.dim_v(oy, oy + DIV_PLATES[0], ox - 1.0, witness=ox)
    c.dim_v(oy, oy + DIV_PLATES[1], ox - 2.4, witness=ox)
    c.dim_h(ox, xr, oy - 1.0, witness=oy, offset_px=12)
    c.dim_v(oy, oy + DIV_H, xr + 1.2, witness=xr, offset_px=12)
    c.text(ox, oy + DIV_H + 2.4, "FRONT edge (room)", size=11, anchor="start", weight="bold")
    c.text(xr, oy + DIV_H + 2.4, "REAR (wall), notch", size=11, anchor="end", weight="bold")
    c.text(ox + DIV_D / 2, oy - 2.4, "bottom edge (stands on the TV bottom, line C)", size=11)
    return c.save(path)


# ---------------------------------------------------------------------------
def packer(path):
    SHOW = 20.0                      # height of the side drawn
    c = Canvas(40, SHOW + 10, scale=20.0, margin=0.6, flip_y=True,
               title="Stage 5 - door 1 packer on the tall right side's outer face")
    ox, oy = 7.0, 6.5
    # side seen from the right: front edge on the LEFT, rear (wall) on the RIGHT
    c.rect(ox, oy, TALL_D, SHOW, fill=MAT["mdf58"], sw=1.5)
    c.line(ox, oy + SHOW, ox + TALL_D, oy + SHOW, stroke="white", sw=4.0)
    c.text(ox + TALL_D / 2, oy + SHOW + 0.7, "side continues up to 82-11/16", size=10, color=GREY)
    px = ox + PK_FRONT_BACK
    c.rect(px, oy + PK_BOT, PK_W, PK_H, fill=MAT["spruce58"], sw=1.6)
    c.text(px + PK_W - 0.5, oy + PK_BOT + PK_H / 2, "PACKER 5/8", size=11, rotate=-90, weight="bold")
    c.rect(px, oy + PK_BOT + PK_H, PK_W, LUM, fill=MAT["2x2"], sw=1.0, dash="4 3")
    c.text(px + PK_W + 0.4, oy + PK_BOT + PK_H + LUM / 2, "2x2 end block goes here in Stage 9",
           size=10, anchor="start", color=GREY)
    hx = px + 37 * MM
    for h in PK_PLATES:
        _hole_pair(c, hx, oy + h, r=2.8)
        c.text(px + PK_W + 0.4, oy + h, "plate centre " + f(h) + " above the bottom edge", size=10,
               anchor="start", color=HOLE)
    c.line(px, oy - 3.4, px, oy + SHOW, stroke=DIM, sw=1.0, dash="6 3")
    c.text(px + 0.3, oy - 3.6, "TV door plane = packer front edge", size=10, color=DIM, anchor="start")
    for name, h in (("C", LINE_C - LINE_A), ("E", LINE_E - LINE_A)):
        c.line(ox - 1.0, oy + h, ox + TALL_D + 0.6, oy + h, stroke=DIM, sw=0.7, dash="3 3")
        c.text(ox + TALL_D + 0.8, oy + h, "line " + name, size=10, anchor="start", color=DIM)
    c.text(ox + TALL_D * 0.72, oy - 0.8, "bottom edge of the tall cabinet", size=10, color=GREY)
    c.dim_h(ox, px, oy - 2.2, witness=oy, fit="along")
    c.dim_h(px, px + PK_W, oy + PK_BOT + PK_H + LUM + 1.0, witness=oy + PK_BOT + PK_H + LUM, offset_px=-10)
    c.dim_h(px, hx, oy + PK_BOT - 0.9, text="37 mm", witness=oy + PK_BOT, fit="left")
    c.dim_v(oy, oy + PK_BOT, ox - 1.2, witness=ox)
    c.dim_v(oy + PK_BOT, oy + PK_BOT + PK_H, ox - 3.2, witness=px)
    c.text(ox, oy - 5.0, "FRONT edge", size=11, anchor="start", weight="bold")
    c.text(ox + TALL_D, oy - 5.0, "REAR (wall)", size=11, anchor="end", weight="bold")
    return c.save(path)


# ---------------------------------------------------------------------------
def paint_schedule(path):
    c = Canvas(84, 34, scale=14.0, margin=0.6, flip_y=False,
               title="Stage 6 - the four paint sessions")
    cols = [
        ("SESSION 1", "prime the MDF", ["7 doors: edges brushed,", "  both faces rolled", "tall right side: all faces",
                                         "2 slab pieces", "3 kicks", "", "both faces SAME session"]),
        ("SESSION 2", "prime spruce + MDF again", ["spruce: carcass inside,", "  shelves, bottoms,", "  dividers, packer",
                                                   "doors + right side:", "  2nd primer"]),
        ("SESSION 3", "1st colour, everything", ["all parts except", "  the slab and the", "  tall left outer face"]),
        ("SESSION 4", "2nd colour, MDF only", ["light 220 scuff first", "doors + tall right side", "3rd coat if roller",
                                               "  texture shows"]),
    ]
    w, gap = 19.0, 2.0
    for i, (head, sub, lines) in enumerate(cols):
        x = 1.0 + i * (w + gap)
        c.rect(x, 1.0, w, 22.0, fill="#f4f4f4", sw=1.2)
        c.text(x + w / 2, 2.4, head, size=13, weight="bold")
        c.text(x + w / 2, 3.9, sub, size=11, color=DIM)
        for j, s in enumerate(lines):
            c.text(x + 0.8, 6.2 + j * 1.6, s, size=11, anchor="start")
        c.text(x + w / 2, 21.6, "overnight, 220 sand" if i < 3 else "then cure", size=10, color=GREY)
        if i < 3:
            c.line(x + w + 0.2, 12.0, x + w + gap - 0.2, 12.0, stroke=LINE, sw=1.4)
    # cure bar
    y = 27.0
    c.text(1.0, y - 1.6, "after the last coat:", size=11, anchor="start", weight="bold")
    days = [(1, "handle parts"), (2, "build the ladder"), (3, "hang doors"), (7, "load the slab")]
    span = 80.0 / 7
    c.line(1.0, y, 1.0 + 7 * span, y, stroke=LINE, sw=1.5)
    for d, s in days:
        x = 1.0 + d * span
        c.circle(x, y, 4, fill=DIM)
        c.text(x, y + 1.5, "day %d: %s" % (d, s), size=10, anchor="end" if d == 7 else "middle")
    return c.save(path)


# ---------------------------------------------------------------------------
def slab_plan(path):
    c = Canvas(TV_W + 8, TV_D + 18, scale=6.5, margin=0.6, flip_y=False,
               title="Stage 12 - slab plan, looking down, wall at the top")
    ox, oy = 4.0, 6.0
    c.rect(ox, oy - 1.0, TV_W, 1.0, fill=MAT["wall"], stroke="none")
    c.text(ox + TV_W / 2, oy - 2.2, "REAR WALL", size=11, weight="bold")
    # pieces
    c.rect(ox, oy, SLAB_L, TV_D, fill=MAT["mdf12"], sw=1.5)
    c.rect(ox + SLAB_L, oy, SLAB_R, TV_D, fill=MAT["mdf12"], sw=1.5)
    c.label(ox + 45.5, oy + TV_D / 2 - 1.5, ["LEFT piece", f(SLAB_L) + " x 16"], size=12)
    c.label(ox + 135.8, oy + TV_D / 2 - 1.5, ["RIGHT piece", f(SLAB_R) + " x 16", "trim at the wall"], size=12)
    # what's under: rails (rear 1-1/2), dividers, top-front stringers (front at 15-3/8)
    c.rect(ox, oy, TV_W, LUM, fill="none", stroke=GREY, sw=0.8, dash="5 3")
    c.text(ox + 2.0, oy + LUM / 2, "glue on the 3 rails (rear) - no screws", size=9, anchor="start", color=GREY)
    sf = oy + TV_CARCASS - LUM
    c.rect(ox, sf, TV_W, LUM, fill="none", stroke=GREY, sw=0.8, dash="5 3")
    for d in DIV_LEFT:
        c.rect(ox + d, oy, T12, TV_CARCASS, fill="#ccc", stroke=GREY, sw=0.6)
    # screws: 3 per stringer, 1 back from the front edge (screw sits in the stringer)
    edges = [0.0] + [d + T12 for d in DIV_LEFT]
    ends = DIV_LEFT + [TV_W]
    sy = oy + TV_D - 1.0
    for a, b in zip(edges, ends):
        for k in (0.2, 0.5, 0.8):
            c.circle(ox + a + (b - a) * k, sy, 3.0, fill=DIM)
    # joint screws within 3 of the joint, bays 3 and 4
    j = SLAB_L
    for x in (j - 2.0, j + 2.0):
        c.circle(ox + x, sy, 3.0, fill=HOLE)
    c.line(ox + j, oy - 0.5, ox + j, oy + TV_D + 2.5, stroke=HOLE, sw=1.4)
    c.text(ox + j, oy + TV_D + 3.4, "JOINT over the middle of divider 3, " + f(j) + " from the tall cabinet",
           size=11, color=HOLE, weight="bold")
    c.dim_h(ox, ox + j, oy + TV_D + 6.0, witness=oy + TV_D)
    c.dim_h(ox + j, ox + TV_W, oy + TV_D + 6.0, witness=oy + TV_D)
    c.dim_v(oy, oy + TV_D, ox + TV_W + 1.5, witness=ox + TV_W, offset_px=12)
    c.text(ox, oy + TV_D + 8.4, "tall cabinet side", size=10, anchor="start")
    c.text(ox + TV_W, oy + TV_D + 8.4, "right wall", size=10, anchor="end")
    c.text(ox + TV_W / 2, oy + TV_D + 0.9, "FRONT edge flush with the door faces", size=10)
    # legend
    lx = ox + 2.0
    c.circle(lx, oy + TV_D + 10.8, 3.0, fill=DIM)
    c.text(lx + 1.0, oy + TV_D + 10.8, "3 screws per top-front stringer, 1 back from the front edge",
           size=10, anchor="start")
    c.circle(lx + 70, oy + TV_D + 10.8, 3.0, fill=HOLE)
    c.text(lx + 71, oy + TV_D + 10.8, "extra screw each side of the joint, within 3", size=10, anchor="start")
    c.rect(lx + 128, oy + TV_D + 10.3, 3.0, 1.0, fill="#ccc", stroke=GREY, sw=0.6)
    c.text(lx + 132, oy + TV_D + 10.8, "divider top: glue bead", size=10, anchor="start")
    return c.save(path)


def slab_screw(path):
    k = 1.0
    c = Canvas(18, 5.2, scale=40.0, margin=0.5, flip_y=True,
               title="Stage 12 - screw up through a top-front stringer into the slab")
    ox, oy = 4.0, 1.6
    c.rect(ox, oy, LUM, LUM, fill=MAT["2x2"], sw=1.5)
    c.rect(ox - 3.0, oy + LUM, LUM + 6.0, T12, fill=MAT["mdf12"], sw=1.5)
    cb = 7 / 8.
    c.rect(ox + LUM / 2 - 0.25, oy, 0.5, cb, fill="white", sw=1.0)
    c.line(ox + LUM / 2, oy + cb, ox + LUM / 2, oy + cb + 1.0, stroke="#8b3a00", sw=3.0)
    c.line(ox + LUM / 2 - 0.2, oy + cb, ox + LUM / 2 + 0.2, oy + cb, stroke="#8b3a00", sw=3.0)
    c.dim_v(oy, oy + cb, ox - 0.6, text="7/8 counterbore", witness=ox)
    c.dim_v(oy + cb, oy + LUM, ox + LUM + 0.6, witness=ox + LUM, offset_px=12)
    c.dim_v(oy + LUM, oy + cb + 1.0, ox + LUM + 2.2, text="3/8 bite", witness=ox + LUM, offset_px=12)
    c.dim_v(oy + LUM, oy + LUM + T12, ox + LUM + 3.8, text="1/2 slab", witness=ox + LUM + 3.0, offset_px=12)
    c.dim_h(ox + LUM / 2 - 0.25, ox + LUM / 2 + 0.25, oy - 0.4, text="1/2 dia", fit="right")
    c.label(ox + LUM + 6.4, oy + 1.0, ["#8 x 1 screw:", "5/8 of stringer", "+ 3/8 into the slab.", "Longer comes",
                                       "through the top."], size=12, anchor="start")
    c.text(ox + LUM / 2, oy - 1.2, "drill and drive from below", size=11)
    return c.save(path)


# ---------------------------------------------------------------------------
def build(outdir):
    jobs = [
        ("stage02-small-parts.svg", small_parts, "Divider marks, packer, rail marks, door numbers"),
        ("stage02-packer-cut.svg", packer_cut, "Step 2.10: cutting and marking door 1's hinge packer"),
        ("stage03-tall-sides.svg", tall_sides, "Shelf-pin rows and hinge-plate holes on the two tall sides"),
        ("stage05-door-cups.svg", door_cups, "Hinge cups in the back face of the tall door and a TV door"),
        ("stage05-divider-plates.svg", divider_plates, "Hinge-plate holes on a divider's H face"),
        ("stage05-packer.svg", packer, "Door 1's packer on the tall right side, with its plate holes"),
        ("stage06-paint-schedule.svg", paint_schedule, "The four paint sessions and the cure times"),
        ("stage12-slab-plan.svg", slab_plan, "Slab pieces, joint, glue lines and screw positions"),
        ("stage12-slab-screw.svg", slab_screw, "The counterbored screw up through a top-front stringer"),
    ]
    out = []
    for name, fn, cap in jobs:
        fn(os.path.join(outdir, name))
        out.append((name, cap))
    return out
