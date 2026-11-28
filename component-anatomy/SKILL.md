---
name: component-anatomy
description: Turn a UI component or micro-interaction into an annotated "anatomy of" film for posting, meaning a technical spec-sheet overlay (dimension lines, crosshairs, numbered leader callouts, monospace labels) over a generated cinematic backdrop, encoded to platform spec. Use this whenever someone wants to show off a component, interaction, loader, or animation publicly, for example "post this on X", "make a demo of this component", "anatomy of", "breakdown", "spec sheet", "marked up", "add annotations", "make this look cool for Twitter/LinkedIn/Dribbble", or when they ask for a background for a component demo. Also use it when they hand over Figma links or an existing frame sequence and want it dressed up for an audience rather than for engineering handoff. Trigger even if they only say "make this postable" or "give this a nice background", since the backdrop generator and platform encoding are the whole point.
---

# Component anatomy films

Take a component and produce the thing designers actually post: the component
animating, marked up like an engineering drawing, over a backdrop that looks
deliberate, at a size and codec the platform will accept.

The output has three layers, and they are built in this order because each one
constrains the next:

1. **Subject** — the component, rendered with alpha on a transparent canvas
2. **Backdrop** — generated, dimmed, dithered (`scripts/backdrops.py`)
3. **Markup** — dimension lines and callouts (`scripts/markup.py`)

## Workflow

### 1. Get the real values first

Read the component's actual geometry, fills and effects from the source. If
it's Figma, read them off the nodes rather than an SVG export — **exports
flatten effects away.** A flattened SVG of a glass component looks like a flat
rectangle, and the glass parameters that make it interesting are simply gone.

Get timings and easings from the animation code, not by estimating from a
video.

This matters because the markup's entire credibility rests on it. Invented
numbers look fine at thumbnail size and collapse the moment someone zooms in,
which is exactly what people do with posts like this. If a value can't be
found, leave that callout out rather than guessing.

### 2. Render the subject with alpha, once

Render to a transparent RGBA PNG sequence at roughly the width it will occupy
in the final frame — **render it large, never upscale later.** Upscaling a
small raster softens every edge and gradient, and it is very visible against
crisp hairline annotations.

Keep the subject frames separate from any compositing. Backdrop and framing
changes then cost nothing, and people always want several looks.

Long renders exceed a single execution window. Chunk them (a start/end
argument), then verify no frames are missing before moving on. Background
processes do not survive between tool calls in this environment.

### 3. Choose a backdrop

```bash
python scripts/backdrops.py   # module; import backdrop(W, H, style, seed, dim)
```

Styles: `sky`, `aurora`, `studio`, `chrome`, `mesh`, `void`, `horizon`. Each varies by
`seed`, so repeat runs differ without any of them landing somewhere ugly.

Every style is **monochromatic within one hue** (`azure`, `teal`, `indigo`,
`slate`, `violet`, `mint`), chosen from the seed or forced with `--hue`.
Mixing hues within a plate is what produces muddy warm casts, and a warm
horizon under a cool sky reads as a photo filter rather than a considered
backdrop. If a plate ever looks beige, something is blending toward warm
white instead of toward the hue's own pale tint.

**Pick a hue that contrasts with the component**, not one that matches it. A
green component on `mint` or `teal` loses its edges; the same component on
`azure`, `indigo` or `slate` reads cleanly. Complementary or neutral beats
harmonious here, because the subject has to win.

Do not pick blind. Render a contact sheet of several styles and seeds **with
the actual component composited on them**, and show it. A backdrop that looks
great empty can swallow the component completely.

Default `dim` is 0.72. Values up to about 0.9 stay safe and read as a real
lit environment rather than a dark card, which is usually what people want
once they see both. Drop it toward 0.5 only if the annotations stop reading.

`void` (near-black with a faint hue wash) is the honest default when the
component should be the only thing in frame. `horizon` inverts `sky`'s
gradient direction on purpose -- pale, near-white at the top, the hue's own
deep tone pooling at the bottom, like a sky meeting an ocean rather than a
sky lit from above. It reads as lighter and cleaner than the other styles even
at the same `dim`, because most of the frame is the pale end of the ramp. `sky` and `studio` read the most premium. `aurora` and
`mesh` are the most decorative — use them when the component is simple enough
to survive the competition.

Watch for one specific failure: **light backdrops erase components built from
low-opacity white strokes.** A track drawn at `#FFFFFF` 10% is designed to sit
on a camera feed and vanishes on anything pale. `compose.py` warns when the
luma behind the subject leaves the safe range, but check it visually too. If a
light backdrop is genuinely wanted, the component itself has to be adjusted for
the film, which is a deviation from the design file worth naming out loud.

### 4. Write the spec and compose

Spec format and callout placement rules are documented at the top of
`scripts/markup.py`. Four callouts is the comfortable maximum; more and the
corners collide.

**Anchor leaders to a real drafting line, not open space.** `overlay()` lands
each callout's endpoint dot on the width-dimension hairline (top row) or the
frame's own bottom edge (bottom row) -- both are lines already being drawn.
Terminating a dashed leader in empty space between the label and the subject
reads as disconnected, even when the diagonal is aimed correctly.

**Route every leader to the nearest feature on its own side.** Pointing each
callout at whichever feature seemed most interesting draws a cat's cradle of
diagonals straight through the subject. `check_leaders()` catches the common
cases and `compose.py` prints its warnings.

```bash
python scripts/compose.py --frames out/rgba --spec spec.json --out out/comp \
  --style sky --seed 2 --size 1920x1080 --subject-width 1150 --start 0 --end 110
```

Downsampling the subject to fit is fine; upscaling is not.

**Size for the feed, not for the canvas.** These get watched small, on a phone,
while scrolling. A subject at 60% of frame width with generous empty space
looks composed at full size and illegible in a timeline. Push to roughly
70-75% and tighten the aspect ratio so less of the frame is dead space: for a
wide component, 2:1 or around 2.1:1 beats 16:9 and is still comfortably inside
the platform's ratio window.

Scaling the subject up eats the room the callouts live in, so `--margin` moves
the label blocks outward as `--subject-width` grows. `compose.py` warns when
the gap between the label blocks and the height dimension line drops below
8px, which is the collision that actually happens. Around 20px reads clean.
Past roughly 76% of frame width the two cannot coexist and the callouts have
to move above and below the subject instead of beside it.

### 5. Encode and verify

```bash
python scripts/encode.py --frames out/comp --out out/my-component --fps 60 --formats mp4
```

`encode.py` checks the result against X's limits and prints a pass/fail line
per requirement. Read `references/platform-specs.md` before targeting anything
other than X, and before choosing a frame rate or promising transparency.

Two things that will otherwise bite:

- **Aspect ratio.** X rejects anything outside 1:3–3:1. A wide component like a
  progress bar is often 7:1 on its own and must be composited into a supported
  frame. 16:9 is safest; 2:1 wastes far less of the frame on wide components.
- **Transparency is impossible in H.264.** Ship WebP, APNG, or VP9 WebM
  alongside if it's needed. Say so plainly rather than approximating it with a
  matte and hoping.

### 6. Judge quality by measurement, not vibes

When someone asks for "higher quality", find out what's actually limiting it
before changing anything:

```bash
ffmpeg -i comp/f%04d.png -i out.mp4 -lavfi psnr -f null -
```

Above ~50 dB the encode is visually lossless and raising the bitrate buys
nothing — the limit is elsewhere (render resolution, or the platform's own
re-encode). Test supersampling on a single frame and diff it before committing
to a 4x render; on analytic vector-ish content the difference is often
invisible.

## Extensions worth offering

- **Progressive callouts** — reveal each annotation as the animation reaches
  that feature, instead of all of them from frame one. Suits longer clips.
- **Square 1080×1080** — the subject reads larger in a mobile feed.
- **Stills** — the same composite as a PNG for slides or a case study.
