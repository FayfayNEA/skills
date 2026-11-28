---
name: proposal-pdf-generator
description: Generate a clean, minimal-editorial-style discussion-draft PDF (black-on-white, serif body, numbered circle steps, bordered tables) for design/product proposals, RFCs, or "thinking out loud" write-ups meant to be shared before a meeting. Use this whenever the user wants a proposal, discussion draft, one-pager, or write-up turned into a polished PDF, especially if they mention wanting it to look like a real doc rather than a plain text export, or reference "the usual style," "the proposal template," or a black/editorial theme. Also use when asked to convert an existing HTML/markdown proposal into this specific PDF look.
---

# Proposal PDF Generator

Turns a proposal, RFC, or discussion-draft write-up into a polished PDF using a specific black-on-white editorial style: serif body text, sans-serif headings, boxed section numbers, numbered circle steps for sequences, and bordered tables. Built from a real proposal doc and refined against actual PDF-rendering bugs, so follow the sizing and layout rules below closely rather than improvising — they exist because the naive version broke.

## When to use this

- The user wants a proposal / one-pager / discussion draft as a PDF, and either references this style directly or just wants something that reads as a real, considered document (not a plain markdown export).
- The user wants to convert an existing draft (markdown, Google Doc text, rough notes) into this look.
- The user asks for tweaks to a PDF already built with this skill (spacing, emphasis, section styling, etc.) — reuse the same template rather than starting over.

## Workflow

1. **Get the content structured first.** Before touching HTML, organize the source material into these pieces (not every doc needs all of them):
   - Title + one-sentence subhead
   - "The short version" — a tight, numbered summary (2–4 points) up top, with an optional italic caveat/note below it, visually separated
   - Numbered sections (01, 02, 03...) with short, direct titles
   - Within sections, use whichever fits the content: plain paragraphs, a `sub-list` (label + one line, left-rule style) for naming a couple of consequences/factors, a `circle-list` (numbered circles) for sequential steps or a list of open questions, or a bordered `table` for any state/behavior/mapping data
   - Bold (`<strong>`) on the single most important sentence or clause per section only — not every paragraph. Overusing bold defeats the hierarchy.


3. **Tone**: if the user indicates this is a pre-discussion draft (not a final decision), write in tentative language throughout — "one option," "could," "might," "worth asking" — rather than declarative statements. Don't editorialize this into every skill use, but check with the user if the doc reads as more settled than they intend.

4. **Convert to PDF** with wkhtmltopdf (already available in this environment), using small margins — the default margins are too large for this layout:

   ```bash
   wkhtmltopdf --enable-local-file-access \
     --margin-top 12 --margin-bottom 12 --margin-left 14 --margin-right 14 \
     input.html output.pdf
   ```

5. **Always visually check the rendered PDF before delivering it.** wkhtmltopdf's rendering engine is old (QtWebKit) and silently mangles certain modern CSS — the check below is not optional.

   ```bash
   pip install pdf2image --break-system-packages -q
   python3 -c "
   from pdf2image import convert_from_path
   imgs = convert_from_path('output.pdf', dpi=100)
   for i, img in enumerate(imgs):
       img.save(f'/tmp/page_{i+1}.png')
   "
   ```
   Then view each `/tmp/page_N.png`. Look specifically for: section numbers overlapping headings, tables cut across page breaks, paragraphs split awkwardly at page boundaries, and inconsistent spacing. If any of these show up, see Known Rendering Pitfalls below before re-running.

## Known Rendering Pitfalls (why the CSS looks the way it does)

wkhtmltopdf's engine is old and doesn't reliably support some CSS that would work fine in a browser. These are all things that broke in earlier passes on this doc — don't reintroduce them:

- **No flexbox for layout that must not overlap.** A `display: flex` row (e.g. section number badge + heading) can collapse and overlap in wkhtmltopdf even though it renders correctly in a real browser. Use `float: left` on the badge with a fixed `margin-right`, and `overflow: hidden` on the sibling, instead.
- **Tables need explicit column widths and `table-layout: fixed`,** or columns can overflow the page and get cut off at the margin. Set widths as percentages via `th:nth-child(n)` / `td:nth-child(n)`.
- **Page breaks land mid-element by default.** Add `page-break-inside: avoid` to anything that shouldn't split: `section, table, tr, .short-version, .callout, .flow-steps li, .sub-list li, .circle-list li`. Add `page-break-after: avoid` to `h1, .section-head` so a heading doesn't end up orphaned at the bottom of a page.
- **Default `@page` margins are large.** Set `@page { margin: 14mm 16mm; }` in CSS *and* pass `--margin-*` flags to wkhtmltopdf — belt and suspenders, since which one wins can vary.
- **Uniform font sizes read as flat/hard to scan in a print layout**, more so than on screen. Keep a real type scale: title ~42px, section titles ~24px, body 16px, secondary/table text 13–15.5px. Don't let more than two levels sit within a couple px of each other.

## Style Reference (do not deviate without reason)

- **Palette**: pure black text (`#111111`) on white, with a mid-grey (`#3f3f3f`) for de-emphasized/secondary text and a faint grey (`#6b6b6b`) for eyebrows/labels. Lines and borders in near-black (`#1a1a1a`), not grey — keep borders crisp, not soft.
- **Type**: serif (Georgia) for body copy, sans-serif (Helvetica Neue/Arial) for headings, labels, and anything structural (section numbers, table headers, step titles). This pairing is deliberate — don't collapse to one family.
- **Section numbering**: only use numbered sections (01, 02...) if the content is genuinely sequential/structural. If it's a flat set of considerations, skip numbering the top-level sections and rely on plain headings instead.
- **One method for "1, 2, 3" throughout the doc.** If part of the doc uses numbered circles for steps, reuse the exact same `circle-list` component for other numbered groupings elsewhere in the doc (e.g. open questions), rather than switching to horizontal-rule separators or a different numbering style. Visual consistency across sections matters more than optimizing each section in isolation.
- **Tables**: bordered cells (not zebra-striped), uppercase small-caps-style header row on a very light grey background, generous cell padding (~11px/12px), and real margin above and below the table (at least ~24-28px) so it doesn't feel cramped against surrounding paragraphs.
- **Spacing**: err generous between distinct ideas (e.g. the last numbered point in a list and a following italic note need at least ~30px, not the same spacing used between two numbered points in the same list) — cramped spacing between conceptually different lines is a common note to get back from users.

## Files

- `assets/template.html` — blank starting template with the full CSS and placeholder structure for every component described above.
