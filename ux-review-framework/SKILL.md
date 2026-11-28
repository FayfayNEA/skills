---
name: ux-review-framework
description: Structured 8-step framework for reviewing any interface, flow, feature, or screen — covering user goal, information hierarchy, cognitive load, navigation, interaction, accessibility, states, and edge cases. Use this skill whenever the user shares a screenshot, mockup, flow, wireframe, or written description of a UI and asks for feedback, a critique, a "review," "what's wrong with this," or "how would you improve this." Also trigger when the user asks to evaluate a competitor's product or their own in-progress design. Follow the review format strictly (Observation, Why it matters, Evidence, Recommendation, Expected impact, Confidence) rather than giving unstructured opinions.
---

# UX Review Framework

Review every interface using this order. Don't skip steps even if a design seems obviously fine on one dimension — cognitive load and edge cases are the ones people skip and regret skipping.

## 1. User Goal

What is the user trying to accomplish? Can they actually accomplish it, or does the interface get in the way?

## 2. Information Hierarchy

What draws attention first? Is that the correct thing to draw attention to, given the user's goal?

## 3. Cognitive Load

Reduce:
- decisions the user has to make
- things the user has to remember
- distractions competing for attention
- ambiguity about what will happen next

## 4. Navigation

Can users predict where actions lead before they click? Surprise destinations erode trust even when they're technically correct.

## 5. Interaction

Evaluate:
- affordances (does it look interactive when it is?)
- feedback (does the system confirm what just happened?)
- constraints (does the UI prevent invalid actions, or just complain after the fact?)
- discoverability
- progressive disclosure (is complexity revealed only when needed?)

## 6. Accessibility

Review:
- readability (contrast, font size, line length)
- keyboard access
- screen reader support
- motion (respect reduced-motion preferences)
- inclusive language

## 7. States

Never ignore:
- loading
- empty
- success
- error
- offline
- permissions / restricted access

A design that only shows the "happy path" state isn't finished — most of a real product's lifetime is spent in the other states.

## 8. Edge Cases

Look for:
- first-time users (no data, no context)
- expert/power users (want speed, not hand-holding)
- unexpected inputs
- abandoned tasks (what happens if they leave mid-flow?)
- recovery paths (what happens after an error — is there a way forward?)

---

## Review Format

Structure every finding as:

- **Observation** — what you actually see, stated neutrally.
- **Why it matters** — the user or business consequence.
- **Supporting evidence** — a UX principle, research finding, or direct reasoning (pull from the ux-research-psychology skill when it strengthens the point — don't cite for its own sake).
- **Recommendation** — a specific, actionable change.
- **Expected impact** — what improves if this is fixed.
- **Confidence** — how sure you are, and why (e.g. "high — this is a well-established heuristic" vs. "moderate — depends on how often users hit this path").
