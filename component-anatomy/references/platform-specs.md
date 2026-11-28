# Platform specs and format traps

Read before targeting a platform, choosing a frame rate, or promising
transparency. Specs drift — verify current requirements with a web search when
the stakes are high, and treat this as the shape of what to check rather than
gospel.

## Contents
- [X / Twitter](#x--twitter)
- [Other platforms](#other-platforms)
- [Frame rate and GIF timing](#frame-rate-and-gif-timing)
- [Transparency, format by format](#transparency-format-by-format)
- [GIF quality](#gif-quality)
- [Chroma subsampling and banding](#chroma-subsampling-and-banding)

## X / Twitter

| Requirement | Value |
|---|---|
| Container | MP4 (or MOV) |
| Video codec | H.264 — **H.265/HEVC is not accepted** |
| Pixel format | yuv420p |
| Audio codec | AAC — include a **silent track** if there's no sound |
| Frame rate | 30 or 60fps recommended, 60 max |
| Resolution | 1280×720 min recommended, 1920×1200 max |
| Aspect ratio | **1:3 to 3:1** — outside this is rejected or letterboxed |
| Duration | 0.5s to 140s |
| File size | under 512MB |
| Bitrate | up to ~25 Mbps |

The two that actually cause failures:

**Missing audio track.** A video-only MP4 is the most common cause of "media
could not be processed". Add `anullsrc` as a silent AAC stream.

**Aspect ratio.** Single UI components are frequently far outside 1:3–3:1 on
their own. A 337×12 progress bar is 28:1; even generously padded it's 7:1.
It must be composited into a supported frame. 16:9 is the safe default; 2:1
is still inside the window and wastes much less space on wide components.

X re-encodes every upload, so a near-lossless source is the only defence
against generational loss. That's why CRF 12–14 is worth it even though the
file is already visually lossless — the headroom is for their encoder, not
for the viewer.

GIFs upload (15MB limit on web) but X transcodes them to video anyway, so
posting a GIF means taking the 256-colour palette hit *and* a video re-encode.
Post the MP4 instead.

## Other platforms

- **LinkedIn** — MP4 H.264, 3s–10min, up to 5GB. Ratios 1:2.4 to 2.4:1, which
  is tighter than X on the wide side.
- **Dribbble** — accepts MP4/WebM; shots are 4:3 by convention (e.g.
  1600×1200), which is a poor fit for wide components. Consider stacking the
  component with markup to fill the height.
- **Slack / Notion** — MP4 plays reliably. Animated WebP and APNG often do
  not animate, so don't rely on them for docs.

## Frame rate and GIF timing

**GIF stores frame durations in centiseconds.** A 30fps clip (33.3ms/frame)
rounds down to 30ms and plays roughly 10% fast. Pick a frame time that's a
multiple of 10ms:

| fps | frame time | GIF-safe |
|---|---|---|
| 25 | 40ms | yes |
| 50 | 20ms | yes |
| 30 | 33.3ms | no — plays ~10% fast |
| 60 | 16.7ms | no — plays fast |

For MP4-only output, prefer 60fps whenever the motion has a fast beat. An
impulse that peaks 60ms after impact is under two frames at 25fps and four at
60 — the difference between a bounce reading and not.

If both GIF and MP4 are needed, either render at 50fps (safe for both) or
render twice.

## Transparency, format by format

| Format | Alpha | Animates | Notes |
|---|---|---|---|
| H.264 MP4 | **no** | yes | No alpha channel exists in the codec |
| VP9 WebM | yes | yes | `yuva420p`; browsers yes, social mostly no |
| HEVC MOV | yes | yes | Apple ecosystem; **X rejects HEVC** |
| Animated WebP | yes, 8-bit | yes | Best quality-per-byte with alpha |
| APNG | yes, 8-bit | yes | Lossless; poor support in doc tools |
| GIF | 1-bit only | yes | Soft edges become hard jaggies |

When someone asks for a transparent video for social, the answer is that it
cannot be done — say so directly rather than matting to a guessed background
colour and hoping it blends. Offer WebP/APNG alongside the MP4 instead.

## GIF quality

Use ffmpeg, not per-frame quantisation:

```bash
ffmpeg -framerate 25 -i f%04d.png \
  -vf "split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];\
[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" \
  -loop 0 out.gif
```

- **One palette across the whole clip** (`stats_mode=full`) keeps colours
  stable frame to frame. Quantising each frame independently, which is what
  Pillow's default does, causes visible banding.
- **Bayer dithering, not error diffusion.** Bayer's pattern is fixed, so it
  stays put. `sierra2_4a` and friends shift their pattern between frames and
  the result crawls and shimmers on animation.

Measured on a real clip, switching from per-frame Pillow quantisation to this:
mean colour error 3.0 → 0.84, worst case 50 → 18, file size 357KB → 83KB.

Because GIF alpha is 1-bit, composite onto the intended background first so
soft edges are baked into colour.

## Chroma subsampling and banding

yuv420p is 8-bit with subsampled chroma, and smooth dark gradients are exactly
what it bands on. Two mitigations, in order of effectiveness:

1. **Dither the gradient at render time.** A little noise removes the cause.
   `backdrops.py` does this for every style.
2. **`-x264-params aq-mode=3`** pushes bits toward the smooth regions that
   need them.

Raising the overall bitrate alone mostly masks banding rather than fixing it.
Note that adding dither *lowers* measured PSNR, because noise is genuinely
harder to encode — that's expected and not a regression.
