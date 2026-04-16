# PM Case Study

## Framing

This project is presented as a product management case study for a live game community problem: acquisition spikes are common, but durable engagement is harder to sustain.

The original tooling contained operational features used in a real service context. For public portfolio use, I stripped the implementation down to the parts that best communicate product reasoning:

- what user problem existed
- what system I designed to address it
- what loops connected separate features into one strategy
- how I would evaluate success

## Core PM Question

How do you improve community retention without relying on constant manual intervention from moderators or a steady stream of large content beats?

## Product Thesis

Members return when the system gives them one or more of these:

- progress they can see
- trust signals that unlock new value
- social recognition that feels earned
- low-friction re-entry moments after inactivity

That means the product should not optimize only for activity volume. It should optimize for repeatable reasons to return.

## Strategic Choices

### Choice 1: Build loops, not isolated features

I grouped role management, verification, rewards, social participation, mini-games, and event automation into retention loops rather than documenting them as separate capabilities.

Reason:

- isolated features are hard to evaluate
- loops make causality and product intent clearer
- loops are easier to connect to retention metrics

### Choice 2: Treat verification as product infrastructure

Verification is framed as a trust milestone that enables better participation paths, not as a standalone security feature.

Reason:

- it links identity to value
- it creates a meaningful progression step
- it supports segmentation between casual and committed users

### Choice 3: Prioritize operator leverage

Automation is included because community systems often fail operationally before they fail conceptually.

Reason:

- moderator-dependent systems are hard to scale
- inconsistent event cadence reduces member habit formation
- automation increases reliability of the return loop

### Choice 4: Publish the logic, not the secrets

The public version intentionally excludes live authentication flows, internal service wiring, and production-specific APIs.

Reason:

- portfolios should show judgment
- the PM value is in the system design and tradeoffs
- exposing private implementation details would weaken the artifact

## Example Interventions

### At-Risk Members

- Trigger automated reactivation events
- Pair low-friction mini-games with limited-time rewards
- Measure improvement in 7-day return rate

### Socially Active But Unverified Members

- Offer verification-linked unlocks
- Convert casual participation into higher-trust behavior
- Measure verification completion rate

### Top Contributors

- Turn contribution into visible status and recurring eligibility
- Protect against invisible labor and contribution fatigue
- Measure monthly retention of high-contribution members

## Risks And Limitations

- The public version does not prove production impact on its own
- The dummy dataset is illustrative, not statistically meaningful
- Social and verification flows are abstracted, so operational complexity is intentionally hidden

Those are acceptable tradeoffs for a portfolio artifact, but they should be acknowledged directly.

## What This Demonstrates For A PM Role

- problem framing
- segmentation thinking
- systems-level retention design
- prioritization and tradeoff awareness
- metric selection
- ability to translate operational tooling into a product narrative
