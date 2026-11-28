"""Encode a composed PNG sequence for posting, and verify the result.

    python encode.py --frames DIR --out BASENAME [--fps 60] [--formats mp4,gif]

Everything here is a lesson learned the hard way. The short version:

MP4 / X and most social
  H.264 High, yuv420p, plus a SILENT AAC TRACK. A video-only MP4 is the usual
  cause of "media could not be processed" on X. CRF 12-14 is far past visually
  lossless for synthetic UI content and still small, which matters because the
  platform re-encodes what you upload -- a pristine source is the only defence
  against generational loss.

GIF
  Build ONE palette across the whole clip with ffmpeg palettegen, then dither
  with BAYER. Quantising per frame (which is what Pillow does) causes banding,
  and error-diffusion dithers like sierra2_4a crawl and shimmer between frames
  because their pattern shifts. Bayer's pattern is fixed, so it stays put.
  GIF alpha is 1-bit, so soft edges must be baked onto a matte or they turn
  into hard jaggies.

Frame rate
  GIF stores durations in CENTISECONDS. 30fps (33.3ms) rounds down to 30ms and
  the whole clip plays ~10% fast. Use an fps whose frame time is a multiple of
  10ms -- 25fps (40ms) or 50fps (20ms). For MP4-only output 60fps is better,
  and worth it whenever the motion has a fast beat: a 60ms impulse peak is
  under two frames at 25fps and four at 60.

Transparency
  Impossible in H.264 -- it has no alpha channel, and X does not accept the
  codecs that do. If transparency is needed, ship WebP or APNG alongside.
"""
import argparse
import json
import os
import subprocess
import sys


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:])
        sys.exit(f"ffmpeg failed: {' '.join(cmd[:6])}...")
    return r


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format",
             "-of", "json", path])
    return json.loads(r.stdout)


def verify_for_x(path):
    """Check a file against X's published limits and report pass/fail."""
    info = probe(path)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    w, h = int(v["width"]), int(v["height"])
    ar = w / h
    dur = float(info["format"]["duration"])
    checks = [
        ("codec h264", v["codec_name"] == "h264"),
        ("pix_fmt yuv420p", v["pix_fmt"] == "yuv420p"),
        ("audio track present (AAC)", a is not None and a["codec_name"] == "aac"),
        ("aspect within 1:3..3:1", (1 / 3) <= ar <= 3),
        ("width <= 1920", w <= 1920),
        ("height <= 1200", h <= 1200),
        ("duration 0.5..140s", 0.5 <= dur <= 140),
        ("size < 512MB", os.path.getsize(path) < 512 * 1024 ** 2),
    ]
    print(f"\n  {os.path.basename(path)}  {w}x{h}  {ar:.2f}:1  {dur:.2f}s  "
          f"{os.path.getsize(path)/1024:.0f} KB")
    for name, ok in checks:
        print(f"    [{'ok' if ok else 'FAIL'}] {name}")
    return all(ok for _, ok in checks)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", required=True)
    p.add_argument("--out", required=True, help="output basename, no extension")
    p.add_argument("--fps", type=int, default=60)
    p.add_argument("--formats", default="mp4")
    p.add_argument("--crf", type=int, default=13)
    a = p.parse_args()

    src = os.path.join(a.frames, "f%04d.png")
    fmts = [f.strip() for f in a.formats.split(",") if f.strip()]

    if "gif" in fmts and (1000 % a.fps):
        print(f"NOTE: {a.fps}fps gives a {1000/a.fps:.1f}ms frame time, which GIF "
              f"rounds to centiseconds -- the GIF will play fast. Use 25 or 50.")

    if "mp4" in fmts:
        out = f"{a.out}.mp4"
        run(["ffmpeg", "-y", "-framerate", str(a.fps), "-i", src,
             "-f", "lavfi", "-i",
             "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
             "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
             "-pix_fmt", "yuv420p", "-crf", str(a.crf), "-preset", "medium",
             "-x264-params", "aq-mode=3:aq-strength=1.0",
             "-r", str(a.fps), "-g", str(a.fps * 2),
             "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out])
        verify_for_x(out)

    if "gif" in fmts:
        out = f"{a.out}.gif"
        run(["ffmpeg", "-y", "-framerate", str(a.fps), "-i", src,
             "-vf", "split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];"
                    "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle",
             "-loop", "0", out])
        print(f"\n  {os.path.basename(out)}  {os.path.getsize(out)/1024:.0f} KB")

    if "webm" in fmts:
        # VP9 does carry alpha, so this is the route if transparency matters
        out = f"{a.out}.webm"
        run(["ffmpeg", "-y", "-framerate", str(a.fps), "-i", src,
             "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "20",
             "-b:v", "0", out])
        print(f"\n  {os.path.basename(out)}  {os.path.getsize(out)/1024:.0f} KB")


if __name__ == "__main__":
    main()
