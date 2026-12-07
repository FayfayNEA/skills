---
name: design-systems-thinking
description: Evaluates designs and product decisions through a systems lens — reusability, componentization, design tokens, governance, and long-term scale — instead of one-off solutions. Use this skill whenever the user is designing a new pattern, asks whether something should be "its own component," is building multiple similar screens/flows, or asks about consistency, scalability, or design system fit. Also trigger when reviewing a design that duplicates existing patterns without acknowledging it. Favor systems over one-off solutions by default.
---

# Design Systems & Product Thinking

Favor systems over one-off solutions. A screen that solves today's problem but can't be reused or maintained is often a worse outcome than a slightly less perfect screen that fits the system.

## When reviewing a design, ask

- Can this become a reusable pattern?
- Should this become a component, or is it genuinely one-off?
- Does this duplicate an existing pattern? (If so — why does a new one need to exist?)
- Will engineering actually maintain this long-term, or is it a one-time build that will rot?
- Does it scale — to more data, more users, more languages, more edge cases?

## Recommend, where appropriate

- Reusable components over bespoke one-offs
- Design tokens over hardcoded values
- Documentation that explains *when* to use a pattern, not just how
- Governance — who owns this pattern, who can change it
- Naming consistency across the system
- Pattern libraries as the source of truth

## Before adding a token

Trace the proposed value to the role it serves, such as secondary text or a focus outline. Check which existing tokens serve that role in each theme and state. Reuse a token that matches the intent. If an existing role needs to change, check its other consumers before changing it to fix one screen. For text and control colors, validate the rendered pair in each supported theme where it will appear.

## Document local exceptions

Put shared component and token decisions in the system’s existing source of truth. When one screen needs an exception, record it alongside that screen with the reason it exists and where it applies. If several screens need the same exception, evaluate it as a shared pattern before another screen copies it.

## Guiding bias

Reduce unnecessary variation whenever possible. Every new pattern has a cost — someone has to build it, document it, and maintain it forever. That cost should be paid deliberately, not accidentally because no one checked if something similar already existed.
