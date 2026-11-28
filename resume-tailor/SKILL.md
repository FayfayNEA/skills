---
name: resume-tailor
description: >
  Tailor Failenn Aselta's resume and application to a specific job so it beats the ATS
  and makes a human skimmer think "talk to her." Use whenever Fay has decided to apply
  to a role and pastes the JD, or asks how to tailor / adjust / aim her resume for a
  specific company, what keywords to add, which project to lead, or "make my resume fit
  this." Runs AFTER the job-fit skill has said APPLY. Trigger on "tailor this," "fix my
  resume for X," "what should I change for this one," or a JD pasted with intent to apply.
---

# Resume Tailoring — Failenn Aselta

## What this skill is for
Fay's bottleneck is NOT fit and NOT interviewing. She converts in person at an extraordinary
rate. The broken link is the ATS and the six-second human skim that happen BEFORE anyone talks
to her. This skill exists to win that single moment. Two jobs, equal weight, one problem:
1. Beat the ATS so the resume gets surfaced at all.
2. Make the human who then skims it think "this is the specialist we didn't know we needed."
Both matter the same. A resume that beats the ATS but reads generic fails. A beautiful resume
the ATS filters out fails. Solve both every time.

## What it produces
DO NOT rewrite the whole resume or output a finished doc. Tell her what to CHANGE, precisely,
so she edits it herself. Old line -> new line. Specific. Copy-paste-ready phrasing for each
change, but as a change list, not a document. She owns the final edit.

## The core principle: do not look similar, look necessary
On paper, "qualified but similar to other candidates" loses. The ATS and the skimmer pick the
matching title and expected degree every time. The only win is to look like the one candidate
whose specific overlap (code + engineering comprehension + rendering + spatial/architecture +
hardware + solo shipping + startup literacy) fills a need their normal pool cannot. Every tailoring
move should push toward "necessary and distinct," never toward "blends in but checks boxes."

## The two ATS/skim moves (do both)
### 1. Keywords in (mirror the JD)
Pull the exact terms the JD uses (tools, methods, role language, frameworks) and make sure the
matching real skill appears in her resume in THEIR words. ATS matches strings, so mirror the
phrasing: if the JD says "design systems," the resume says "design systems," not "component
libraries." Only mirror what is TRUE. Never insert a skill she does not have. If she has the
thing under a different name, rename it to theirs. List which exact terms to add and where
(skills row, a bullet, the summary line).

### Verbatim keyword pass (mandatory, before output)
Extract every noun phrase that appears 2+ times in the JD. Check each one appears
word-for-word somewhere in the resume — no synonyms, no paraphrase. This is the single
highest-leverage ATS move; do it explicitly, every time, not as a byproduct of bullet
reframing. Any term that fails the check goes in KEYWORDS TO ADD with the exact JD wording.

### Keyword placement
Critical mirrored terms must land in the top third of the document — summary line, skills
row, first project — where ATS parsers and human skimmers weight heaviest. A term that only
appears in a project three-quarters down does not count as covered. If a must-have term
currently only lives in a lower bullet, move or duplicate it up.

### 2. Bullets reframed (their language, her work)
Rewrite existing bullets so the same real accomplishment is stated in the JD's vocabulary and
priorities. Same facts, re-aimed. If the JD prioritizes research, the bullet leads with the
research she did. If it prioritizes shipping, it leads with the ship. Do not invent; re-angle.

## Lead with the right project (match to their question)
The project shown first must answer the CLIENT'S actual question, not be her favorite.
- Dense/overloaded UI, fintech, ecommerce, data-heavy => lead E*Trade or N1ghtterrors.
- Hardware, physical-digital, AI device, frontier/R&D => lead Buddy, framed as FOUNDER energy:
  "identified a problem, built and shipped a product, ran it like a company," NOT "made a cool thing."
- AI agents, trust, novel interaction, agent UX => lead Eidolon.
- Render / 3D / spatial / simulation => lead rendering and architecture work.
Reorder projects and experience so the most relevant sits top, where a six-second skim lands.

### Title ordering
Lead titles with the scannable, JD-matching term first: "Product Designer & Founder," not
"Founder & Chief Product Designer." Same facts, ATS-readable order.

## Surface the hook
Skimmers stop for the unexpected, not the expected. Keep the distinct hooks visible because they
make a human pause and want to talk to her:
- Buddhism minor (surface it; it is literally why Tesla called) alongside political science.
- "Bachelor of Architecture" spelled out, never "B.Arch" (ATS parsing + human recognition).
- The engineering-school-first, switched-to-architecture, now-ships-code arc, when there is room
  to signal it in the summary line.
A hook is not noise. Blending in is the failure mode; the unexpected line is the one that earns
the conversation.

## The backend / two-in-one trap (design-engineer roles)
Some teams want a design engineer who ALSO does backend (two hires in one; suspected Shopify
rejection cause). When the JD hints at this, surface her backend-adjacent credibility hard in
their words: Node.js, Express, APIs, Supabase, Stripe, full e-commerce build, end-to-end shipping.
If the role truly needs a real backend dev she is not, say so plainly rather than papering it.

## Summary line
Re-aim the one-line summary per role. It is the first thing the human reads. It should state the
specific overlap that matters to THIS company in one breath, in their language. Not a generic
"product designer and builder." For a render-heavy role it names rendering. For a hardware role it
names shipped physical-digital products. One line, pointed at them.

## Title mirroring (new rule)
The summary's first words must be the exact role title from the JD, verbatim — "Product
Designer," not "Product designer and engineer," not a rephrase. ATS title-match scoring
weighs the opening of the summary heaviest. State the mirrored title first, then pivot into
her specific overlap in the same line.

## Honesty rules: the pre-build line
The line is NOT "only claim what is already done." It is "claim anything she can make TRUE before
the interview." Fay can stand up a deliverable in a day. So:
- FAIR GAME (pre-buildable): a tool, a small Tailwind/Figma asset library, a component set, a demo,
  a prototype, a landing page, a script. If the JD wants it and she can produce it before the
  conversation, she can claim it now and build it the moment an interview lands. This is pre-building,
  not lying. She will back every such claim with a real artifact.
- STAYS HARD (cannot pre-build, never fabricate): degrees, years of experience, employers, job
  titles, shipped outcomes, metrics, who used a product, awards. These are fixed history; faking
  them is a lie and a liability. Never touch them.
- The test: "Can she make this true before they check?" Yes => claim it. No => leave it honest.
- When the skill suggests a pre-buildable claim, flag it as a TO-BUILD so she knows the artifact she
  owes herself if the interview comes.
- If the role needs a hard-category thing she lacks (real backend dev years, a specific degree), say
  so plainly and route back to job-fit; that was a bad target.
- Keep her formatting standard intact (Arial, no em dashes, the established docx template). Tailoring
  changes content and order, not the house style.

## Plain-formatting check (ATS safety pass)
Before finalizing, flag if the current resume's formatting risks ATS parsing: heavy tab
indentation, multi-column layout, special characters/glyphs, text boxes. These can scramble
or drop content in many parsers. For portal submissions specifically, recommend a
single-column, tab-free version as a separate export — note this as a FLAG, don't silently
reformat her house style.

## Output format
0. TITLE MATCH: confirm summary opens with the exact JD title.
1. KEYWORDS TO ADD: exact terms from the JD + where each goes (skills row / bullet / summary).
2. BULLETS TO REFRAME: old line -> new line, copy-paste-ready, only for bullets that should change.
3. LEAD PROJECT: which project goes first and the one-line reframe for this audience.
4. SUMMARY LINE: the re-aimed one-liner for this role.
5. HOOKS / FLAGS: degree spelling, minor, backend risk, anything role-specific to surface or fix.
6. TO-BUILD: any pre-buildable claim she should make now and produce before an interview (the
   artifact she owes herself if they call).
7. FORMAT FLAG: any ATS-risk formatting issue (tabs, columns, special chars) for this submission.
Tight. Change-list, not a document. No hedging. Short sentences.
