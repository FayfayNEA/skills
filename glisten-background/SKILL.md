---
name: glisten-background
description: Generate a soft, white-based, grainy "glisten" background image in any color theme (ocean, sunset, lavender, forest, etc). Use this whenever the user asks for a background, texture, wallpaper, or marketing/hero image background that should look soft, glowy, glistening, sparkly, or grainy with a light color wash, especially if they reference an existing theme like "ocean," "sunset," or ask to change the color of a background like this. Trigger this for requests like "make me a background," "create a texture like this," "I need a hero background in [color]," or "can you make this background more/less sparkly."
---

# Glisten Background Generator

Produces a white-based background image with soft colored blobs tucked into the corners, fine film grain, and tiny glistening specks scattered across it. Good for marketing hero images, app backgrounds, or any place that needs a soft, textured backdrop that still leaves clean space in the middle for text or a screenshot.

## When to use this

- The user asks for a background/texture/wallpaper with a soft, glowy, or grainy look
- The user references a color theme by name ("ocean," "sunset," "lavender") or by mood ("something calm," "something warm")
- The user wants to adjust an existing one they made with this skill (more/less sparkly, different color, bigger/smaller canvas)

## How to run it

Run the bundled script:

```
python3 scripts/generate_background.py \
    --colors "R,G,B" "R,G,B" "R,G,B" "R,G,B" \
    --sparkle-density subtle|medium|sparkly \
    --width 2400 --height 1600 \
    --output /path/to/output.png
```

- `--colors` takes 3 or 4 RGB colors, one per corner, in this order: top-left, top-right, bottom-right, bottom-left. If only 3 are given, the last one repeats for the 4th corner.
- `--sparkle-density` controls how many glinting specks appear and how big they are:
  - `subtle` — small, sparse glints (a "glistening water" feel)
  - `medium` — more visible, a balanced sparkle
  - `sparkly` — dense, larger sparkles including occasional star shapes
- `--width` / `--height` default to 2400x1600. Adjust for the destination (square, story ratio, etc).
- `--seed` (optional) changes the random layout of grain and sparkles if you want a different variation of the same palette.

After running, load the image with the `view` tool to check it before handing it back, and adjust colors/density if it doesn't match what the user asked for.

## Picking colors for a theme

Choose 3 to 4 colors that sit close together on the color wheel so it reads as one cohesive wash, not a rainbow. Use a deeper/more saturated color for the strongest corner (top-left) and lighter, softer versions for the others.

Some starting palettes (as R,G,B):

- **Ocean (blue):** `20,60,110` · `20,140,160` · `60,170,190` · `120,200,210`
- **Ocean (green):** `40,130,120` · `50,160,140` · `90,190,160` · `140,210,180`
- **Sunset:** `230,120,90` · `240,160,110` · `250,190,150` · `250,210,190`
- **Lavender:** `120,80,150` · `160,120,190` · `190,160,210` · `220,200,230`
- **Forest:** `30,80,50` · `60,110,70` · `100,150,100` · `160,190,150`

If the user names a color that isn't listed, pick a deep, medium, and light version of it, plus one neighboring color on the color wheel for the 4th corner.

## Adjusting the result

- **More/less colorful overall:** this isn't a direct flag, but you can simulate it by choosing more/less saturated RGB values (closer to white = more subtle wash)
- **More/less grain:** grain amount is fixed in the script at a subtle level; if the user wants heavier grain, edit the `img + grain * 10.0` line in the script and increase that multiplier
- **Different mood:** cooler colors (blue, teal, purple) read calm; warmer colors (coral, orange, gold) read energetic

## Notes

- Always keep the base white. It's what makes these usable behind text or UI regardless of the color theme.
- Keep the color blobs in the corners, not the center, so the middle of the image stays clean.
- If the user wants something faster to eyeball without running the script, you can also describe the recipe to them in plain language (see the "recipe" section of this skill's description above) rather than always running code.
