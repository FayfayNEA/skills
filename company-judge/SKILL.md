---
name: company-judge
description: >
  Judge a startup or company's long-term success odds like a VC would — a rough,
  explicitly-hypothetical percentage grounded in historical technology-adoption
  patterns (going back to the Industrial Revolution), current and projected market
  trends, fundamentals (revenue, growth, unit economics), adoption signals (who's
  using it, especially age skew), design/product philosophy, founder and investor
  quality, and mass-distributability (can this reach an Apple/Google-sized audience,
  or is it structurally capped to a niche). Use whenever Fay asks to "judge,"
  "rate," "score," or "grade" a company/startup's chances, asks "will this
  succeed," "is this the next big thing," wants a VC-style read on a company,
  or wants to compare multiple companies' long-term odds. Distinct from job-fit
  (which scores whether SHE should work there) — this skill scores whether the
  COMPANY ITSELF will succeed. Can be used for companies she might work at,
  invest in, or is just curious about.
---

# Company Judge

A rough, honest, VC-brain framework for estimating a company's long-term odds of
real success — not "will they raise a Series B" but "will this still matter and
be growing in 10-20 years." This is explicitly a probabilistic, hypothetical
exercise, not a prediction. Say so up front every time, then commit to a real
number anyway — that's the actual discipline VCs and traders practice: imperfect
models, applied consistently, beat vibes.

## When to reach deeper vs. stay light

- Quick gut-check ("is X worth looking at?") → run the framework mentally, give a
  percentage + 3-4 sentence rationale, no need for the full write-up below.
- Real evaluation (deciding whether to work there, invest, or she's asking to
  "really judge this one") → run the full ten-factor breakdown below, produce
  a scored table, and end with one number.
- Comparing multiple companies → always use the full table so factors line up
  side by side.

## The ten factors

Score each 0-100. Show your work — a number with no reasoning is worthless and
she will (rightly) not trust it. Then weight and combine per the formula below.

### 1. Historical macro pattern match (weight: 12%)

Does this company's shape rhyme with prior tech waves that won, or with ones that
died? Pull from the actual history, don't just gesture at it:

- **Industrial Revolution (steam, rail, textiles, 1760s-1840s)**: winners solved
  a real bottleneck in existing production/distribution, not a novelty. Losers
  overbuilt capacity ahead of demonstrated demand (see: railway mania busts).
- **Electrification (1880s-1920s)**: winners built the standard everyone else
  built on top of (Edison/Westinghouse grid standards). Losers had a better
  point-solution but lost the standards war.
- **Automobiles (1900s-1930s)**: hundreds of car companies existed by 1910;
  consolidation to a handful took 20+ years. Being first ≠ being the survivor.
- **Radio/TV (1920s-1950s)**: content/network winners captured value, not
  hardware-only plays, once the device itself commoditized.
- **Mainframes → PCs → internet → mobile → cloud → (now) AI**: recurring
  pattern — infrastructure buildout phase overspends and overshoots, the
  *application layer* built a few years after the infra matures is where
  durable value concentrates (spreadsheets/browsers after PCs, Google/Amazon
  after the dot-com infra glut, app economy after smartphones matured).
- **Telecom bust of the late 1990s**: cautionary tale for today's AI capex —
  massive infra investment, real underlying technology, still a bust for most
  infra-layer investors because buildout outran monetizable demand for years.

### 2. Market trend position (weight: 12%)

Is this riding a real, worsening/growing problem, or a narrative? Check: is the
underlying pain point getting bigger over time (regulatory, technological,
demographic pressure) or is this solving a problem that may resolve itself /
get solved upstream by a platform owner?

### 3. Fundamentals (weight: 15%)

Revenue (disclosed or credibly estimated), growth rate, unit economics, round
size relative to stage, customer concentration risk. Pre-revenue seed-stage
companies score lower here almost by default — that's expected, not a flaw in
the framework.

### 4. Gadget vs. fundamental shift (weight: 12%)

Is the core product a **feature** that an incumbent or well-funded competitor
could bolt on or acquire away (gadget), or is it **infrastructure/a new
category** that becomes the standard others build on top of (fundamental
shift)? Gadgets top out lower and exit via acquisition; fundamental shifts have
a much wider range of outcomes, including generational ones. State which this
reads as, and why — a company can have gadget-like current product with a
fundamental-shift ambition; call out the gap between the two.

### 5. Adoption signal (weight: 10%)

Who is actually using this right now? Real usage data if available, otherwise
credible press-reported user/customer numbers. Note the demographic/segment
skew — early crypto-native or extremely online first-mover users are a weaker
signal than mainstream adoption, since the former doesn't reliably predict the
latter.

### 6. Design/product philosophy (weight: 8%)

Is there a coherent point of view about how the product should feel and what
it's optimizing for (privacy, frictionlessness, trust, etc.), or is it a bag of
features chasing a trend? Coherent philosophy is a weak-but-real signal of
founder clarity.

### 7. Founder track record (weight: 12%)

Real operating experience at relevant scale (not just "worked at a big
company" — did they actually build/scale something comparable), first-time vs.
repeat founder, and where possible, evidence of how they behave under
pressure/crisis (public statements, how they've handled a setback). Do not
over-credit pedigree alone; look for evidence of judgment.

### 8. Investor quality (weight: 10%)

Not just "did they raise money" — weigh WHO. Tier-1 generalist funds
(Sequoia, a16z, Founders Fund, Benchmark, etc.) signal broader conviction than
sector-specific or narrow-network funds, which signal strong conviction within
a niche but weaker outside validation. Notable operator-angels are a positive
signal. Accelerators: YC is a moderate-strength signal on its own (survival
rates are genuinely good vs. peers, but it funds hundreds of companies a batch,
so "went through YC" alone is weak-to-moderate, not strong). Other
accelerators weigh less unless paired with strong follow-on investors.

### 9. Public reputation / social (weight: 8%)

Trade press coverage breadth, awards, founder/company social following and
engagement quality, and how the company or founder has handled any public
criticism or controversy. Concentrated coverage in one niche trade press
ecosystem (e.g. only crypto press) is a weaker signal than crossover into
mainstream coverage.

### 10. Distributability ceiling (weight: 11%)

Is there a structural reason this is capped to a niche (regulatory, hardware
dependency, cultural specificity, requires a network effect that's hard to
bootstrap), or could this genuinely reach an Apple/Google-sized mainstream
audience if execution goes well? Score the ceiling, not the current size.

## Scoring formula

```
Score = (Macro × 0.12) + (Market Trend × 0.12) + (Fundamentals × 0.15)
      + (Gadget vs. Shift × 0.12) + (Adoption × 0.10) + (Design/Philosophy × 0.08)
      + (Founder Track Record × 0.12) + (Investor Quality × 0.10)
      + (Public Reputation × 0.08) + (Distributability × 0.11)
```

(Weights sum to 1.00.)

Output as a single percentage (e.g., "62%"), always followed by:
- The one or two factors that most dragged the score down (the actual risk)
- The one or two factors that most drove it up (the actual thesis)
- Whether this reads as a **gadget** (likely-acquisition outcome) or a
  **fundamental shift** (likely-independent outcome) bet, stated plainly
- What data point, if it existed, would most change this score (i.e., what to
  watch for)

## Research approach

Always search for current data before scoring — do not rely on memory for
funding rounds, revenue, valuation, or user numbers, since these move fast and
stale numbers make the whole exercise worthless. At minimum, search for:
funding history, most recent valuation/round, revenue if disclosed or estimated
by press, notable investors, recent user-growth or adoption reporting, and
current social/follower numbers plus any recent public controversy or crisis
response. For the macro/historical factor, no search is needed — reason from
the patterns above.

## Output format

For a single company:

```
## [Company Name] — Company Judge

**Verdict: XX%** (rough, hypothetical, not a prediction)
**Bet type: [Gadget / Fundamental Shift]** — one line on why

| Factor | Score | Notes |
|---|---|---|
| Historical macro match | XX | one line |
| Market trend position | XX | one line |
| Fundamentals | XX | one line |
| Gadget vs. fundamental shift | XX | one line |
| Adoption signal | XX | one line |
| Design/philosophy | XX | one line |
| Founder track record | XX | one line |
| Investor quality | XX | one line |
| Public reputation/social | XX | one line |
| Distributability ceiling | XX | one line |

**The bull case:** [1-2 sentences]
**The bear case:** [1-2 sentences]
**Watch for:** [the one data point that would most move this number]
```

For comparing multiple companies, use one combined table with companies as rows
and factors as columns, final verdict column on the right, sorted highest to
lowest.

## Tone

Same directness as her other skills. No hedging on the final number — commit to
it. Long shots get called long shots. A hyped company with real structural
problems gets told plainly, even if she's excited about it.
