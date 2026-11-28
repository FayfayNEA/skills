"""Technical-annotation overlay: dimension lines, crosshairs, leader callouts.

Driven by a spec dict so it works for any component, not one particular bar.

The single most important rule, and the one that makes this look like a real
spec sheet rather than decoration: EVERY NUMBER MUST COME FROM THE SOURCE.
Read fills, sizes and effect parameters off the design file, and timings and
easings out of the animation code. Invented values look plausible at thumbnail
size and fall apart the moment anyone zooms in -- and people do zoom in on
posts like this.

Spec shape:

    {
      "width_label":  "337.61 PT",       # spans the subject, drawn above
      "height_label": "12.01",           # drawn at the left edge
      "units":        337.61,            # subject width in its own units,
                                         #   so tick positions can be mapped
      "ticks":        [79.81, 163.30],   # positions in those units
      "ticks_label":  "05 / CHECKPOINTS",
      "callouts": [                      # 4 is the comfortable maximum
        {"label": "01 / FILL", "value": "#3BC16E  SOLID",
         "at": 38, "side": "l", "row": "top"},
      ],
      "footer_left":  "ANATOMY OF THE X",
      "footer_left_sub": "TEAM / SURFACE",
      "footer_right": "60 FPS",
      "footer_right_sub": "DRIVE .32 .06 .70 .52",
    }

"at" is a position in subject units; the leader points there. "side" is l|r
and "row" is top|bottom, which together place the label block in one of the
four corners.
"""
from PIL import Image, ImageDraw, ImageFont
import math

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

HAIR = (255, 255, 255, 105)
HAIR_SOFT = (255, 255, 255, 62)
TXT = (255, 255, 255, 232)
TXT_DIM = (255, 255, 255, 150)


def tracked(d, xy, text, size, track=2.4, fill=TXT, anchor="lt"):
    """Mono text with letter-spacing, which PIL has no native support for.

    The vertical anchor is deliberately font-level, not glyph-level. With "t"
    PIL aligns each glyph by its own bounding-box top, which floats a period
    up to mid-height and renders "12.01" as "12'01". "a" (ascender) is shared
    by every glyph, so baselines line up.
    """
    f = ImageFont.truetype(MONO, size)
    widths = [d.textlength(c, font=f) for c in text]
    total = sum(widths) + track * (len(text) - 1)
    x, y = xy
    if anchor[0] == "m":
        x -= total / 2
    elif anchor[0] == "r":
        x -= total
    va = "a" if anchor[1] == "t" else anchor[1]
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill, anchor="l" + va)
        x += w + track
    return total


def hline(d, x0, x1, y, fill=HAIR, serif=6):
    d.line([(x0, y), (x1, y)], fill=fill, width=1)
    if serif:
        d.line([(x0, y - serif), (x0, y + serif)], fill=fill, width=1)
        d.line([(x1, y - serif), (x1, y + serif)], fill=fill, width=1)


def vline(d, x, y0, y1, fill=HAIR, serif=6):
    d.line([(x, y0), (x, y1)], fill=fill, width=1)
    if serif:
        d.line([(x - serif, y0), (x + serif, y0)], fill=fill, width=1)
        d.line([(x - serif, y1), (x + serif, y1)], fill=fill, width=1)


def cross(d, x, y, r=6, fill=HAIR):
    d.line([(x - r, y), (x + r, y)], fill=fill, width=1)
    d.line([(x, y - r), (x, y + r)], fill=fill, width=1)


def dashed(d, p0, p1, fill=HAIR_SOFT, dash=7, gap=6):
    x0, y0 = p0
    x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1:
        return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    t = 0.0
    while t < L:
        e = min(t + dash, L)
        d.line([(x0 + ux * t, y0 + uy * t), (x0 + ux * e, y0 + uy * e)],
               fill=fill, width=1)
        t = e + gap


def overlay(W, H, box, spec, margin=150, rule=118, size=17):
    """Build the annotation layer. box = (x0, y0, x1, y1) of the placed subject."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    bw = x1 - x0
    cy = (y0 + y1) / 2
    units = float(spec.get("units") or 1.0)

    def px(u):
        return x0 + bw * (u / units)

    # --- frame, centre lines, corner crosshairs --------------------------
    d.rectangle([x0, y0, x1, y1], outline=HAIR_SOFT, width=1)
    dashed(d, (x0 - 46, cy), (x1 + 46, cy), HAIR_SOFT, 9, 7)
    dashed(d, ((x0 + x1) / 2, y0 - 40), ((x0 + x1) / 2, y1 + 40), HAIR_SOFT, 9, 7)
    for c in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        cross(d, *c)

    # --- width dimension, above ------------------------------------------
    if spec.get("width_label"):
        yd = y0 - 66
        hline(d, x0, x1, yd)
        tracked(d, ((x0 + x1) / 2, yd - 24), spec["width_label"], 18, 3.2, TXT, "mt")

    # --- height dimension, left ------------------------------------------
    if spec.get("height_label"):
        xd = x0 - 62
        vline(d, xd, y0, y1)
        tracked(d, (xd - 12, cy - 9), spec["height_label"], 15, 2.0, TXT_DIM, "rt")

    # --- ticks along the subject ------------------------------------------
    for u in spec.get("ticks", []):
        x = px(u)
        d.line([(x, y1 + 10), (x, y1 + 22)], fill=HAIR, width=1)
        tracked(d, (x, y1 + 30), f"{u:.2f}", 13, 1.6, TXT_DIM, "mt")
    if spec.get("ticks_label"):
        tracked(d, ((x0 + x1) / 2, y1 + 62), spec["ticks_label"], 15, 3.4, TXT_DIM, "mt")

    # --- callouts ---------------------------------------------------------
    # Rows sit clear of the dimension lines above and the ticks below.
    row_y = {"top": y0 - 232, "bottom": y1 + 132}
    for co in spec.get("callouts", []):
        side = co.get("side", "l")
        y = row_y[co.get("row", "top")]
        # Endpoints land ON an existing drafting line rather than floating in
        # open space above/below the subject. Top callouts touch the width
        # dimension line (the hairline carrying the "337.61 PT" label); bottom
        # callouts touch the frame's own bottom edge. Both are lines already
        # being drawn -- the callout reads as branching off the technical
        # drawing itself instead of pointing at the artwork from a distance.
        ax = min(max(px(co["at"]), x0), x1)
        ay = (y0 - 66) if co.get("row", "top") == "top" else y1
        if side == "l":
            tx = margin
            tracked(d, (tx, y), co["label"], size, 3.0, TXT, "lt")
            d.line([(tx, y + size + 9), (tx + rule, y + size + 9)], fill=HAIR, width=1)
            tracked(d, (tx, y + size + 17), co["value"], size - 1, 2.0, TXT_DIM, "lt")
            jx, jy = tx + rule, y + size + 9
        else:
            tx = W - margin
            tracked(d, (tx, y), co["label"], size, 3.0, TXT, "rt")
            d.line([(tx - rule, y + size + 9), (tx, y + size + 9)], fill=HAIR, width=1)
            tracked(d, (tx, y + size + 17), co["value"], size - 1, 2.0, TXT_DIM, "rt")
            jx, jy = tx - rule, y + size + 9
        dashed(d, (jx, jy), (ax, ay))
        d.ellipse([ax - 2.5, ay - 2.5, ax + 2.5, ay + 2.5], fill=(255, 255, 255, 220))

    # --- footer -----------------------------------------------------------
    if spec.get("footer_left"):
        tracked(d, (margin, H - 74), spec["footer_left"], 17, 4.0, TXT, "lt")
    if spec.get("footer_left_sub"):
        tracked(d, (margin, H - 46), spec["footer_left_sub"], 14, 3.0, TXT_DIM, "lt")
    if spec.get("footer_right"):
        tracked(d, (W - margin, H - 74), spec["footer_right"], 17, 4.0, TXT, "rt")
    if spec.get("footer_right_sub"):
        tracked(d, (W - margin, H - 46), spec["footer_right_sub"], 14, 3.0, TXT_DIM, "rt")

    return img


def check_leaders(spec, box, units, W, margin=150):
    """Warn about leaders that will cross the subject or each other.

    Routing callouts to whichever feature seemed most interesting is the
    default mistake: it draws a cat's cradle of diagonals straight through
    the thing you are trying to show. Each leader should reach the nearest
    feature on its OWN side. Returns a list of human-readable warnings.
    """
    x0, _, x1, _ = box
    mid = (x0 + x1) / 2
    warn = []
    for co in spec.get("callouts", []):
        ax = x0 + (x1 - x0) * (co["at"] / units)
        side = co.get("side", "l")
        if side == "l" and ax > mid:
            warn.append(f"{co['label']}: left-side label points right of centre "
                        f"-- move it to side 'r' or retarget")
        if side == "r" and ax < mid:
            warn.append(f"{co['label']}: right-side label points left of centre "
                        f"-- move it to side 'l' or retarget")
    rows = {}
    for co in spec.get("callouts", []):
        k = (co.get("side", "l"), co.get("row", "top"))
        rows[k] = rows.get(k, 0) + 1
    for k, n in rows.items():
        if n > 1:
            warn.append(f"{n} callouts share corner {k} -- they will overlap")
    return warn
