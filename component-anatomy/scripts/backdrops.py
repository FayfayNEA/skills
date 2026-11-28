"""Procedural backdrops for annotated component films.

Six styles, each varied by seed, all generated rather than sourced from photos
so the output is always safe to publish and can be tuned to the exact contrast
the annotation hairlines need.

Three rules are baked into every style, because breaking any one of them is
what makes a backdrop look cheap:

1. BUILD SMALL, THEN UPSCALE. A 160px plate scaled up to 1920 reads as
   genuinely defocused. Blurring a full-resolution image never gets there --
   it looks like a sharp photo with a filter on it.
2. ALWAYS DIM. The subject and the white hairlines have to win. An undimmed
   backdrop competes with both and the annotations stop being readable.
3. ALWAYS DITHER. Smooth dark gradients are exactly what 8-bit yuv420p bands
   on. A little noise removes the cause; raising the bitrate only masks it.

STYLES = sky | aurora | studio | chrome | mesh | void
"""
import numpy as np
from PIL import Image, ImageFilter

STYLES = ["sky", "ocean", "aurora", "studio", "chrome", "mesh", "void"]


def _fbm(w, h, octaves, rng):
    """Fractal noise via successively finer upscaled random grids."""
    acc = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        gw, gh = max(2, w >> (octaves - o)), max(2, h >> (octaves - o))
        n = (rng.random((gh, gw)) * 255).astype(np.uint8)
        acc += np.asarray(Image.fromarray(n).resize((w, h), Image.BICUBIC),
                          np.float32) / 255.0 * amp
        tot += amp
        amp *= 0.55
    return acc / tot


def _blob(w, h, cx, cy, sx, sy, gamma=2.2):
    """Soft elliptical falloff, centre given in 0..1 of the canvas."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - cx * w) / (w * sx)) ** 2 + ((yy - cy * h) / (h * sy)) ** 2)
    return np.clip(1.0 - d, 0, 1) ** gamma


def _vgrad(w, h, stops):
    """Vertical gradient. stops = [(pos 0..1, (r,g,b)), ...] ascending."""
    t = np.linspace(0, 1, h, np.float32)
    out = np.zeros((h, 3), np.float32)
    for i in range(len(stops) - 1):
        p0, c0 = stops[i]
        p1, c1 = stops[i + 1]
        m = (t >= p0) & (t <= p1)
        if not m.any():
            continue
        k = ((t[m] - p0) / max(1e-6, p1 - p0))[:, None]
        out[m] = np.array(c0, np.float32) * (1 - k) + np.array(c1, np.float32) * k
    out[t < stops[0][0]] = stops[0][1]
    out[t > stops[-1][0]] = stops[-1][1]
    return np.repeat(out[:, None, :], w, axis=1)


# One hue per seed, varied only in value and saturation. Mixing hues is what
# produced muddy warm casts in earlier versions -- a beige horizon under a blue
# sky reads as a photo filter rather than a considered plate. Every ramp below
# runs deep -> mid -> pale within a single hue family, so the result is
# monochromatic by construction and cannot drift warm.
HUES = {
    "azure":  [(18, 44, 92),  (78, 140, 206), (198, 224, 246)],
    "cobalt": [(10, 30, 86),  (44, 96, 200),  (170, 200, 246)],
    "ice":    [(28, 62, 84),  (104, 168, 196), (214, 238, 248)],
    "denim":  [(22, 38, 66),  (86, 122, 168), (196, 214, 236)],
    "teal":   [(12, 52, 60),  (56, 146, 152), (196, 236, 238)],
    "indigo": [(26, 28, 78),  (92, 96, 186),  (208, 210, 244)],
    "slate":  [(24, 30, 40),  (96, 112, 136), (206, 216, 230)],
    "violet": [(38, 26, 72),  (122, 96, 192), (226, 214, 246)],
    "mint":   [(14, 48, 38),  (68, 158, 124), (206, 240, 226)],
}
HUE_NAMES = list(HUES)


def ramp(seed, hue=None):
    """Pick a hue family by seed (or by name) and return its deep/mid/pale ramp."""
    if hue is None:
        hue = HUE_NAMES[seed % len(HUE_NAMES)]
    if hue not in HUES:
        raise ValueError(f"unknown hue {hue!r}; expected one of {HUE_NAMES}")
    return hue, HUES[hue]


def backdrop(W, H, style="sky", seed=0, dim=0.72, dither=1.5, hue=None):
    """Return an (H, W, 3) uint8 plate.

    dim is the single most important knob. Lower it if the annotation
    hairlines or the component stop reading; check with mean_luma().

    hue picks a colour family by name (see HUE_NAMES). Left as None it is
    chosen from the seed. Every style is monochromatic within its hue, so the
    plate never drifts warm or muddy.
    """
    rng = np.random.default_rng(seed)
    w = 160
    h = max(2, int(round(160 * H / W)))

    if style == "sky":
        _, (deep, mid, pale) = ramp(seed, hue)
        img = _vgrad(w, h, [(0.0, deep), (0.58, mid), (1.0, pale)])
        t = np.linspace(0, 1, h, np.float32)[:, None]
        c = _fbm(w, h, 4, rng)
        # cloud mass, thickening toward the horizon. Blended toward the hue's
        # own pale tint rather than warm white, which is what kept the old
        # version looking beige.
        c = np.clip((c - 0.42) / 0.38, 0, 1) ** 1.4 * np.clip((t - 0.10) / 0.75, 0, 1)
        img += (np.array(pale, np.float32) - img) * (c[..., None] * 0.72)
        # off-centre bloom for light direction, same hue, no warm cast
        img += np.array(pale, np.float32) * \
            _blob(w, h, 0.30 + 0.5 * rng.random(), 0.28, 0.42, 0.42, 2.4)[..., None] * 0.30

    elif style == "ocean":
        # Inverted from "sky": pale above, deep below, with a bright horizon
        # band. Reads as sky over water rather than sky alone.
        _, (deep, mid, pale) = ramp(seed, hue)
        near_white = tuple(min(255, int(c + (255 - c) * 0.72)) for c in pale)
        img = _vgrad(w, h, [(0.0, near_white), (0.34, pale),
                            (0.62, mid), (1.0, deep)])
        t = np.linspace(0, 1, h, np.float32)[:, None]
        # horizon glow, sitting just above where a centred subject lands
        glow = np.exp(-0.5 * ((t - 0.46) / 0.10) ** 2)
        img += (np.array(near_white, np.float32) - img) * (glow[..., None] * 0.42)
        # faint cloud texture in the upper half only
        c = _fbm(w, h, 4, rng)
        c = np.clip((c - 0.46) / 0.36, 0, 1) ** 1.5 * np.clip((0.52 - t) / 0.5, 0, 1)
        img += (np.array(near_white, np.float32) - img) * (c[..., None] * 0.35)

    elif style == "aurora":
        _, (deep, mid, pale) = ramp(seed, hue)
        img = np.zeros((h, w, 3), np.float32) + np.array(deep, np.float32) * 0.45
        n = _fbm(w, h, 3, rng)
        for i, tint in enumerate((mid, pale)):
            band = np.clip(1 - np.abs(n - (0.42 + 0.16 * i)) / 0.20, 0, 1) ** 1.6
            img += np.array(tint, np.float32) * band[..., None] * 0.70
        img += np.array(mid, np.float32) * \
            _blob(w, h, 0.3 + 0.4 * rng.random(), 0.4, 0.5, 0.4)[..., None] * 0.25

    elif style == "studio":
        _, (deep, mid, pale) = ramp(seed, hue)
        img = np.zeros((h, w, 3), np.float32) + np.array(deep, np.float32) * 0.35
        img += np.array(pale, np.float32) * \
            _blob(w, h, 0.25 + 0.5 * rng.random(), 0.06, 0.58, 0.80, 2.6)[..., None] * 0.80

    elif style == "chrome":
        _, (deep, mid, pale) = ramp(seed, hue)
        tint = pale
        img = np.zeros((h, w, 3), np.float32) + np.array(deep, np.float32) * 0.5
        yy = np.linspace(0, 1, h, np.float32)[:, None]
        n = _fbm(w, h, 3, rng)
        sweep = (0.5 + 0.5 * np.sin((yy * 5.0 + n * 2.2) * np.pi)) ** 2.2
        img += np.array(tint, np.float32) * sweep[..., None] * 0.62

    elif style == "mesh":
        _, (deep, mid, pale) = ramp(seed, hue)
        img = np.zeros((h, w, 3), np.float32) + np.array(deep, np.float32) * 0.4
        for k in range(4):
            # lerp within the one hue instead of drawing a random colour per
            # blob, which is what made this style look like a lava lamp
            f = rng.random()
            tint = np.array(mid, np.float32) * (1 - f) + np.array(pale, np.float32) * f
            img += tint * _blob(w, h, rng.random(), rng.random(),
                                0.28 + 0.3 * rng.random(),
                                0.28 + 0.3 * rng.random())[..., None] * 0.42

    elif style == "void":
        _, (deep, _mid, _pale) = ramp(seed, hue)
        img = np.zeros((h, w, 3), np.float32) + np.array(deep, np.float32) * 0.55

    elif style == "horizon":
        # Reversed from "sky" on purpose: pale/near-white at the top, the
        # hue's own deep tone pooling at the bottom, like a sky-into-ocean
        # horizon rather than a sky lit from above. White + one blue, not
        # white + warm haze, which is what kept earlier versions from
        # reading as clean.
        _, (deep, mid, pale) = ramp(seed, hue)
        near_white = tuple(0.55 * c + 0.45 * 255 for c in pale)
        img = _vgrad(w, h, [(0.0, near_white), (0.55, mid), (1.0, deep)])
        t = np.linspace(0, 1, h, np.float32)[:, None]
        # soft haze in the upper "sky" band only -- the lower band has to
        # stay clear and rich for the ocean read
        c = _fbm(w, h, 4, rng)
        sky_band = np.exp(-0.5 * ((t - 0.28) / 0.22) ** 2)
        img += (np.array(near_white, np.float32) - img) * \
            (np.clip(c - 0.45, 0, 1)[:, :, None] * sky_band[..., None] * 0.9)
        # a faint horizontal sheen where sky meets ocean
        sheen = np.exp(-0.5 * ((t - 0.58) / 0.05) ** 2)
        img += np.array(pale, np.float32) * sheen[..., None] * 0.35

    else:
        raise ValueError(f"unknown style {style!r}; expected one of {STYLES}")

    small = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    big = small.resize((W, H), Image.BICUBIC)
    if style != "void":
        big = big.filter(ImageFilter.GaussianBlur(radius=W * 0.028))

    a = np.asarray(big, np.float32) * dim

    # corner falloff, so the eye settles on the subject
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.clip(np.sqrt(((xx - W / 2) / (W / 2)) ** 2 +
                        ((yy - H / 2) / (H / 2)) ** 2), 0, 1)
    a *= np.clip(1 - 0.20 * d ** 1.8, 0, 1)[..., None]

    if dither:
        a += rng.normal(0, dither, a.shape)
    return np.clip(a, 0, 255).astype(np.uint8)


def mean_luma(plate):
    """Rec.709 luma average. Keep backdrops roughly 20-70 for white hairlines
    and a mid-tone subject to stay legible on top."""
    a = np.asarray(plate, np.float32)
    return float((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]).mean())


def contrast_ok(plate, box, min_luma=14.0, max_luma=140.0):
    """Check the region the subject will sit in is neither crushed nor blown.

    Returns (ok, luma). The upper bound is set where a low-opacity white
    stroke actually stops reading, which is much brighter than intuition
    suggests -- a #FFFFFF 10% track is perfectly legible on a mid-blue plate
    around luma 110, and only disappears as the plate approaches white. An
    earlier ceiling of 95 flagged plates that looked fine, which trains
    people to ignore the warning.
    """
    x0, y0, x1, y1 = box
    region = np.asarray(plate, np.float32)[int(y0):int(y1), int(x0):int(x1)]
    lum = float((0.2126 * region[..., 0] + 0.7152 * region[..., 1] +
                 0.0722 * region[..., 2]).mean())
    return (min_luma <= lum <= max_luma), lum
