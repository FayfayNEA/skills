"""Composite backdrop + markup + animated subject into a PNG sequence.

    python compose.py --frames DIR --spec spec.json --out DIR \
                      [--style sky] [--seed 0] [--size 1920x1080] \
                      [--subject-width 1150] [--dim 0.56] \
                      [--start 0] [--end 99999]

The backdrop and markup are built ONCE and reused for every frame, since only
the subject changes. That is what makes iterating on a backdrop essentially
free once the subject frames exist.

--start/--end exist because a full-length composite of a 60fps 1920x1080 clip
routinely exceeds a single execution window. Run it in chunks of ~110 frames
and check the count afterwards.
"""
import argparse
import json
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from backdrops import backdrop, contrast_ok          # noqa: E402
from markup import overlay, check_leaders            # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", required=True, help="dir of RGBA subject frames")
    p.add_argument("--spec", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--style", default="sky")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--hue", default=None,
                   help="azure|teal|indigo|slate|violet|mint; default from seed")
    p.add_argument("--size", default="1920x1080")
    p.add_argument("--subject-width", type=int, default=0,
                   help="target width; default leaves ~40%% margin for callouts")
    p.add_argument("--dim", type=float, default=0.72)
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--end", type=int, default=10 ** 9)
    p.add_argument("--margin", type=int, default=150,
                   help="label block inset from frame edge; reduce when "
                        "the subject is scaled up for feed legibility")
    p.add_argument("--no-markup", action="store_true")
    a = p.parse_args()

    W, H = (int(v) for v in a.size.lower().split("x"))
    spec = json.load(open(a.spec))
    files = sorted(f for f in os.listdir(a.frames) if f.endswith(".png"))
    if not files:
        sys.exit(f"no PNG frames in {a.frames}")

    src0 = Image.open(os.path.join(a.frames, files[0]))
    target = a.subject_width or int(W * 0.60)
    if target > src0.width:
        print(f"NOTE: subject frames are {src0.width}px but target is {target}px. "
              f"Upscaling softens everything -- re-render the subject larger "
              f"instead. Clamping to {src0.width}.")
        target = src0.width
    sh = max(1, round(src0.height * target / src0.width))
    x0, y0 = (W - target) // 2, (H - sh) // 2
    box = (x0, y0, x0 + target, y0 + sh)

    plate = Image.fromarray(
        backdrop(W, H, a.style, a.seed, a.dim, hue=a.hue)).convert("RGBA")

    ok, lum = contrast_ok(plate, box)
    if not ok:
        print(f"WARNING: backdrop luma {lum:.0f} behind the subject is outside "
              f"18-95. Light plates in particular erase components drawn with "
              f"low-opacity white strokes. Lower --dim or pick a darker style.")

    if not a.no_markup:
        gap = (x0 - 62) - (a.margin + 118)
        if gap < 8:
            print(f"WARNING: only {gap}px between the callout label blocks and "
                  f"the height dimension line. Lower --margin or --subject-width.")
        for w in check_leaders(spec, box, float(spec.get("units") or 1.0), W):
            print(f"LEADER WARNING: {w}")
        plate.alpha_composite(overlay(W, H, box, spec, margin=a.margin))

    os.makedirs(a.out, exist_ok=True)
    lo, hi = a.start, min(a.end, len(files))
    for i in range(lo, hi):
        sub = Image.open(os.path.join(a.frames, files[i]))
        if sub.size != (target, sh):
            sub = sub.resize((target, sh), Image.LANCZOS)
        f = plate.copy()
        f.alpha_composite(sub, (x0, y0))
        f.convert("RGB").save(os.path.join(a.out, f"f{i:04d}.png"), compress_level=1)

    print(f"composed {lo}-{hi - 1} of {len(files)} | {W}x{H} | "
          f"subject {target}x{sh} at {x0},{y0} | {a.style} "
          f"seed {a.seed} hue {a.hue or 'auto'} | luma {lum:.0f}")


if __name__ == "__main__":
    main()
