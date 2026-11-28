#!/usr/bin/env python3
"""
Generate a soft, grainy, glistening background in any color theme.

Usage:
    python3 generate_background.py \
        --colors "40,130,120" "50,160,140" "90,190,160" "140,210,180" \
        --sparkle-density subtle \
        --width 2400 --height 1600 \
        --seed 7 \
        --output /path/to/output.png

Colors are RGB triples (0-255), one per corner blob. Provide 3 or 4 colors,
ordered top-left, top-right, bottom-right, bottom-left. If fewer than 4 are
given, the last color repeats for remaining corners.
"""

import argparse
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


SPARKLE_PRESETS = {
    # (count, size_range, alpha_range, star_chance)
    "subtle": (380, (0.4, 1.3), (70, 170), 0.03),
    "medium": (900, (0.6, 2.6), (60, 200), 0.06),
    "sparkly": (1400, (0.8, 3.2), (120, 255), 0.10),
}

CORNER_POSITIONS = [
    (0.15, 0.25, 0.55, 0.55),  # top-left: cx_frac, cy_frac, radius_frac, strength
    (0.85, 0.15, 0.45, 0.45),  # top-right
    (0.75, 0.85, 0.55, 0.40),  # bottom-right
    (0.10, 0.90, 0.40, 0.30),  # bottom-left
]


def parse_color(s):
    parts = [int(p.strip()) for p in s.split(",")]
    assert len(parts) == 3, f"Color must be 'R,G,B', got: {s}"
    return tuple(parts)


def generate(colors, width, height, sparkle_density, seed, output_path):
    random.seed(seed)
    np.random.seed(seed)

    W, H = width, height

    # pad/repeat colors out to 4 corners
    while len(colors) < 4:
        colors.append(colors[-1])
    colors = colors[:4]

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    base = np.ones((H, W, 3), dtype=np.float32) * 255.0
    acc_color = np.zeros((H, W, 3), dtype=np.float32)
    acc_weight = np.zeros((H, W), dtype=np.float32)

    for (cx_f, cy_f, r_f, strength), color in zip(CORNER_POSITIONS, colors):
        cx, cy, r = cx_f * W, cy_f * H, r_f * W
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
        w = np.clip(1.0 - d / r, 0, 1) ** 1.6 * strength
        acc_color += w[..., None] * np.array(color, dtype=np.float32)[None, None, :]
        acc_weight += w

    acc_weight_c = np.clip(acc_weight, 0, 1)[..., None]
    color_layer = np.zeros((H, W, 3), dtype=np.float32)
    mask = acc_weight > 1e-6
    color_layer[mask] = acc_color[mask] / acc_weight[mask, None]

    img = base * (1 - acc_weight_c) + color_layer * acc_weight_c
    img = np.clip(img, 0, 255)

    # fine grain
    grain = np.random.normal(0, 1, (H, W, 1)).astype(np.float32)
    grain = np.repeat(grain, 3, axis=2)
    img = np.clip(img + grain * 10.0, 0, 255)

    im = Image.fromarray(img.astype(np.uint8), mode="RGB")

    # soften blobs with a blurred blend
    im_blurred = im.filter(ImageFilter.GaussianBlur(radius=40))
    im = Image.blend(im, im_blurred, 0.30)

    # sparkle / glisten layer
    count, size_range, alpha_range, star_chance = SPARKLE_PRESETS[sparkle_density]
    draw_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(draw_layer)

    for _ in range(count):
        x = random.uniform(0, W)
        y = random.uniform(0, H)
        size = random.uniform(*size_range)
        alpha = int(random.uniform(*alpha_range))
        brightness = random.uniform(0.9, 1.0)
        col = (int(255 * brightness), int(255 * brightness), 255, alpha)

        if random.random() < star_chance:
            star_size = size * 3.5
            glow_r = star_size * 1.5
            draw.ellipse(
                [x - glow_r, y - glow_r, x + glow_r, y + glow_r],
                fill=(200, 235, 245, int(alpha * 0.2)),
            )
            draw.line([(x - star_size, y), (x + star_size, y)], fill=col, width=1)
            draw.line([(x, y - star_size), (x, y + star_size)], fill=col, width=1)
            draw.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(255, 255, 255, alpha))
        else:
            draw.ellipse([x - size, y - size, x + size, y + size], fill=col)

    sparkle_blur = draw_layer.filter(ImageFilter.GaussianBlur(radius=0.25))
    im = im.convert("RGBA")
    im = Image.alpha_composite(im, sparkle_blur).convert("RGB")

    im.save(output_path, "PNG")
    print(f"Saved: {output_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--colors", nargs="+", required=True, type=parse_color,
                         help="3-4 RGB colors as 'R,G,B', one per corner")
    parser.add_argument("--width", type=int, default=2400)
    parser.add_argument("--height", type=int, default=1600)
    parser.add_argument("--sparkle-density", choices=SPARKLE_PRESETS.keys(),
                         default="subtle")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    generate(list(args.colors), args.width, args.height,
              args.sparkle_density, args.seed, args.output)


if __name__ == "__main__":
    main()
