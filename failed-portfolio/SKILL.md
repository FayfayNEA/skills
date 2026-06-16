---
name: failed-portfolio
description: >
  Standing context and design direction for failennaselta.com. Use whenever working
  on the portfolio site (Next.js / TypeScript / Tailwind / Framer Motion). Covers
  the tech stack, visual aesthetic rules, voice guidelines, project summaries, and
  what requires Failenn's sign-off before proceeding.
---

# Portfolio Site — failennaselta.com

This file gives AI agents standing context and design direction for failennaselta.com. Read this before touching any file.

---

## Who this site is for

Failenn Aselta — **Product Designer who codes.** This is the site's positioning and it should never be changed without explicit instruction. The site is both a portfolio and a live proof of craft. It needs to look like someone who codes at the component level and thinks at the systems level built it. Not a template. Not a Framer export.

Do not rewrite the hero tagline, about copy, or any self-description to say "design engineer," "creative technologist," or any other title. The positioning is Product Designer who codes. Full stop.

Target audience: hiring managers and design leads at AI-native startups, fintech, consumer brands, and creative tech companies. Junior-to-mid level roles: Product Designer, Design Engineer, Creative Technologist.

---

## Stack

- **Framework**: Next.js (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Animation**: Framer Motion
- **Content**: MDX (case studies and writing)
- **3D**: Three.js
- **Deployment**: Vercel

Do not introduce new dependencies without a clear reason. If you need a utility that doesn't exist, write it.

---

## Design direction

### Voice

- Direct. Short declarative sentences. No hedging, no hollow superlatives.
- Conviction without preamble. Forward-facing.
- No em dashes anywhere in copy.
- No apologetic framing of the non-traditional background.

### Visual aesthetic

The site is **light, not dark**. The background is a warm light gray — close to paper or linen, not white, not beige. There is a subtle dot grid texture on the background. This is the retro computer reference: think early terminal UI structure, not neon or phosphor green.

The Apple reference is in the UI chrome: clean, restrained, precise. Pill-shaped buttons, system-weight iconography, generous padding, nothing extraneous. The surrealism lives in the content (collage, selective color, 3D), not in the interface layer itself.

**Color**: Near-neutral base. Selective color pops used sparingly — muted green and muted purple are the accent palette. Grayscale photography with isolated color objects is a visual motif. Never use color just to fill space.

**Typography**: Monospace lowercase for navigation, breadcrumbs, and UI labels. This is the retro computer half of the aesthetic. Body and case study copy can use a clean sans. No decorative display fonts. Type should feel like it belongs on a terminal that got a Jony Ive redesign.

**Texture**: The dot grid background is load-bearing for the aesthetic. Don't remove it. Don't swap it for a noise texture or gradient mesh.

**Motion**: Considered, not decorative. Framer Motion variants should have purposeful easing. Nothing bounces. Transitions feel like a well-made native app, not a Webflow template.

**Layouts**: Clean grid with intentional breaks for the hero/collage elements. The surreal 3D island scene is the expressive moment — the rest of the UI stays composed around it.

No dark mode default. No purple gradients. No generic AI aesthetics.

### Component conventions

- Components are in `/components`. New components go there.
- If a component is used in one place, it can live closer to where it's used. Don't over-abstract.
- Tailwind utility classes only — no inline styles unless Framer Motion requires them for animation values.
- Responsive by default. Mobile layout gets designed first, desktop is the enhancement.
- Accessibility is not optional. All interactive elements need keyboard focus states. Images need alt text.

### Case studies (MDX)

- Case study MDX files live in `/content/work/`.
- Each case study has: challenge, process, outcome, conclusion.
- Conclusion format: lessons learned + next iteration. Written in Failenn's voice: direct, no hedging.
- Don't rewrite existing copy unless explicitly asked. Copy is intentional.

---

## What you can do autonomously

These tasks don't require design direction input:

- Fix TypeScript errors, lint errors, build failures
- Improve performance (lazy loading, image optimization, bundle splitting)
- Accessibility audits and fixes (ARIA labels, focus management, contrast)
- SEO: metadata, og:image, structured data, sitemap
- New MDX case study scaffold (use the existing template structure)
- Refactor components for readability without changing behavior
- Write or improve tests
- Update dependencies (check for breaking changes first)
- Add or fix responsive breakpoints that are clearly broken

---

## What requires Failenn's input before proceeding

Stop and ask if the task involves:

- Any visual change that isn't a bug fix (layout, color, type, spacing)
- Adding a new section or page that doesn't already exist
- Changing animation timing, easing, or behavior
- Removing or reordering content
- Anything that changes what a visitor sees on first load
- New third-party integrations

If you're not sure which category something falls into, ask.

---

## Projects on the site

Listed here so agents have context. Do not invent details not listed.

**BUDDY** — AI hardware device. Raspberry Pi + Whisper + GPT-4o + Fal.ai + React frontend. 3D-printed enclosure. Built in two weeks. In live user testing.

**Eidolon** — AI trust UX research. 4 user tests. Lo to hi wireframes. Dual-agent ethical framework. Figma prototype with agent state UI.

**E*Trade redesign** — Trading dashboard redesign. "Display Disorder to Systemic Clarity." Used MIT AgeLab research and F-pattern gaze data. Full Figma spec with redlines.

**N1ghtterrors** — Clothing and media brand. 6 years. Node.js + Stripe in production. Sold over 50% of inventory in first week of launch.

**JAHN** — Architecture practice. Custom WordPress theme. Minimalist typographic system. Published during Google Thompson Center renovation.

**Fither** — Dithering playground. Real-time parameter manipulation. AI dither generator. Built from screenprinting practice. Prototyped in Processing, built in Cursor.

**Iris's World** — Browser-based first-person game. Three.js + WebGL. Fully procedural textures, custom AABB physics, retro pixel-art post-processing. Play as Iris the dog.

---

## Venice Biennale

Credited on the Cloud9/unEarthed net-zero installation. 25-person team. $100K partnership secured. Top 11 Curatorial Event. Credited by name in D5 Magazine. This was a collaborative project, not a solo one — frame it accordingly.

---

## What this site is not

- Not a Framer template
- Not a developer portfolio (it's a designer-who-codes portfolio)
- Not an architecture portfolio
- Not a resume in website form

The site demonstrates taste, craft, and range. Every decision should serve that.
