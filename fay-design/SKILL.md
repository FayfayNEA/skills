---
name: fay-design
description: Fay's personal design playbook for creating, auditing, and refining websites, product UI, prototypes, decks, and diagrams. Use when Fay asks for design help, visual polish, motion, an interface review, or an authorized design rebuild. Ground the work in the product, use its design system, and verify the rendered result.
---

# Fay Design

## Start with the job

- Identify the audience, what they came to do, the main action or decision, and the deliverable. Use the brief, the actual product, and existing screens to answer those questions. Ask only when a missing decision would materially change the result.
- Read the project’s existing design guidance and inspect its tokens, components, and shipped screens. For a refinement, preserve the identity, working behavior, and factual copy outside the requested change. For a new direction, name the visual choices that will serve this product and audience.
- Match the design to the surface. A marketing page needs a clear reason to care and something real to show. A work screen needs fast scanning, clear status, and predictable actions. A reading surface needs an easy-to-follow hierarchy. A demo needs a single path worth showing.
- Match the fidelity to the decision. Use a rough layout to test structure, a working prototype to test interaction, and a polished artifact for presentation or handoff. Keep prototypes editable when the user needs to iterate on them.

## Build the interface

- Start with the strongest material available. Show the feature doing its job, use the real product screenshot or approved visual, or lead with the clearest fact. Spend the visual emphasis there. Use the brand’s actual icons, photography, and tokens where available.
- Give every label, divider, badge, and container a job. Group related content through spacing and alignment first. Reserve cards, borders, and color changes for meaningful boundaries or states. Use typography to show the reading order, and test long titles, narrow columns, and important numbers in the rendered layout.
- Use existing components and semantic tokens before creating new ones. Check their behavior and contrast where they will appear. Record a local exception beside the screen that needs it. If the exception keeps repeating, consider adding it to the shared system.
- Prefer the project’s approved content. Make action labels describe what happens. Give empty and error states a useful next step, and put permission explanations where a person needs them. Use real or clearly marked sample data. Ask for missing proof before adding figures, reviews, logos, or claims.
- Design loading, empty, success, error, and restricted states that can actually occur. Keep the main action and progress cues consistent across related states where that helps people stay oriented. Try realistic long text and dense data before tightening spacing or shrinking type.

## Motion and interaction

- Give each movement a purpose, such as showing a state change, maintaining orientation, or confirming an action. Keep frequent interactions quick. Use a longer sequence only when it helps the audience follow a meaningful transition or demo.
- Use simple CSS transitions for straightforward changes and the project’s motion tools for gestures or transitions that need to be interrupted. Preserve the current position when a gesture reverses. Prefer transform and opacity where they produce the desired result. Measure jank before adding performance workarounds.
- Check repeated presses, reverse transitions, keyboard focus, touch input, and reduced motion. In reduced motion, keep the task and state change clear without relying on movement.

## Diagrams and decks

- Start a diagram with the question it answers. Use a sequence for who calls whom and in what order, a flow for decisions, a state diagram for what can change, and an architecture view for how parts connect. For code-backed diagrams, trace the relationship to source evidence and label anything proposed or uncertain.
- Make the reading direction and relationship labels obvious. Separate overview from detail when one view gets crowded. Use color consistently for roles or status and also label the distinction. Choose an editable or exportable format that fits how the audience will use it.
- For decks, settle the audience, takeaway, and sequence before styling. When direction is open, show a few clearly different samples with the same real content. Give each slide a distinct point. Split crowded slides before shrinking the text, and check the final export at presentation size. Preserve supplied claims and keep slides editable when requested.

## Rebuilds and verification

- For an authorized rebuild, document the requested routes and the behavior to preserve. Capture the reference at matching widths, scroll positions, and interaction states. Compare typography, content, layout, and actions in the browser. Use only assets that can be reused for the project, and disclose material differences.
- Test the main task in the actual interface. Check narrow and wide views and both sides of any breakpoint that changes the layout. Look for clipping, overflow, unreadable labels, and content that shifts when data arrives. For a keyboard and screen-reader check, walk the task, check focus order and return, and confirm control names and changing states. Measure required contrast on the rendered colors.
- For tricky components, isolate the smallest set of states that can expose a problem. Use a temporary preview when it helps, and verify the same behavior again in the integrated screen. Use screenshots, logs, or exact viewport and state details to make findings reproducible.
- Review the result against the brief. When reviewing a change, distinguish regressions from pre-existing issues; report actual task impact before visual preferences. For each important finding, give the observation, evidence, and practical fix. Say what could not be verified when working from a static design or limited preview.
- Deliver the requested artifact where Fay can use it. Give a direct preview or file link when available and name the checks that support the result. Keep source or supporting notes only where they help a future change.

## Inspiration

This playbook combines ideas from [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design), [Impeccable](https://github.com/pbakaus/impeccable), [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [Taste Skill](https://github.com/Leonxlnx/taste-skill), and [Hallmark](https://github.com/Nutlope/hallmark) for design direction, plus [Open Design](https://github.com/nexu-io/open-design) for editable artifacts. [Emil Kowalski’s skills](https://github.com/emilkowalski/skills) inform motion, [Diagram Design](https://github.com/cathrynlavery/diagram-design) and [Archify](https://github.com/tt-a1i/archify) inform diagrams, [Frontend Slides](https://github.com/zarazhangrui/frontend-slides) informs decks, and the [website rebuild workflow](https://github.com/JCodesMore/ai-website-cloner-template) and [Jakub Krehel’s skills](https://github.com/jakubkrehel/skills) inform practical verification.
