---
name: weekly-scope
description: Draft a Friday scope proposal to a manager, the doc that says what next week should be, how long each thing takes, what's in scope and what's deliberately out. Use whenever the person says it's Friday, asks what next week should be, pastes an updated roadmap or task list from their manager, asks how to scope or size something they've been assigned, or asks how to push back on a week that's overloaded. Trigger on "scope this," "what should next week be," "they just added," "is this a week," or a pasted list of tickets.
---

# Weekly scope proposal

## Why this exists

The recurring problem: a task gets assigned, the designer interprets it, flags mid-week that it's bigger than a week, the manager narrows it to a smaller piece, and the goal gets rewritten to match after the fact. Then tasks change or get added without being respecified.

The diagnosis that matters: **the person assigning the work often doesn't have the target either.** It gets made in the conversation, and afterwards it feels like it was always obvious. Most people can't reliably generate scope, but they can critique it accurately. So the fix is not to extract requirements. It's to hand over a sized, specific proposal on Friday that can be cut.

This doc is that proposal. It moves the scope negotiation to before the goals are written instead of after.

## What to produce

A short doc, four fields per goal. Nothing else. Do not add sections.

```
Next week (date)

[One or two opening lines. Plain. "Here's what I think next week should be.
Tell me what to change before Monday."]

[N goals, X days of work total]

Goal title
Time: N days
In scope: exactly what gets built, which screens, which states, which files
Out of scope: what this deliberately does not include
```

Rules:

- **Three goals maximum.** More than three is a backlog, not a week. If more were assigned, propose three and list the rest as sequenced follow-ons in one line each.
- **Every goal needs an out-of-scope line.** This is the field that fixes the problem. It turns a mid-week scope change into a visible decision instead of a memory dispute. Never leave it blank, never let it be vague.
- **Total the days out loud.** If the assigned work adds up to twelve days, say so. The number makes the overcommitment arguable without anyone having to argue it.
- **Time estimates come from the person, not from you.** Ask if you don't have them. Never invent a number and present it as theirs.
- **"Done when" belongs inside the in-scope line**, phrased as an artifact or an observable state, so "well, do you like it?" can't become the acceptance test later.
- Frame the whole thing as a draft to be cut, never a plan awaiting approval.

## When the scope hasn't been defined

Asking for a specification usually fails. Give sized options to pick from instead. Three tiers, cheapest first, with a recommendation:

> **A. Consistency pass, 2 days.** Every existing state uses one component and one voice. No new patterns.
> **B. Consistency plus recovery, 4 days.** A, plus every error says what to do next. This is the one that moves completions.
> **C. Full state system, 1.5 weeks.** B, plus success states, edge cases, and a documented pattern every surface inherits.
> Recommending C if we're redoing the main screen anyway, because otherwise we build it twice.

Nobody can move a target they chose from a menu.

## Arguments that work

- **Tie each goal to a named team goal with a date.** A goal that maps to a written priority can be justified against a deadline, not a vague metric. Say plainly when a goal is maintainability rather than progress against one of these, rather than dressing it up.
- **Short clocks are the sharpest lever.** If a written goal has a two-week or four-week deadline and the proposed week doesn't move it forward, name that out loud rather than burying it.
- **Other teams' priorities are not this person's goals**, even when they touch adjacent surfaces. If a task lands in that territory, flag it as cross-team support, not a deliverable.
- **Same-surface work should be one goal, not four.** Split into separate tickets, the same screen gets designed four times and reconciled four times. The argument is cost, not ambition.
- **Ground it in data where someone can pull it.** Where the flow actually fails turns a proposal from an opinion into the funnel's opinion.

## Standing context

Keep the current picture in the conversation or a saved note, not in this file:

- the team's written goals for the quarter, with owners and dates
- which of them this person owns
- what is on their roadmap now, and what is owned by others and so is a blocker rather than a goal
- what is already done

Use the owned goals and their dates as the primary justification in every proposal.

## What to ask for

If it isn't already in the conversation, ask for these together in one message, not one at a time:

1. What shipped this week, and anything that changed their thinking about priorities
2. Anything added or changed since Monday
3. Their own time estimates for whatever they're proposing

Then draft. Don't ask permission to draft.

## Voice

Theirs, not corporate. Direct declarative sentences. No hedging, no throat-clearing, no "I just wanted to check in." Confident about scope, genuinely open about being wrong: the doc should read like someone with a view, not someone asking to be told what to do.

No em dashes. For anything that will be copied and pasted, write each paragraph as one continuous line with a blank line between paragraphs.
