# Game Community Engagement Platform

## Portfolio Summary

This repository is a PM-oriented portfolio case study built from a sanitized Discord community tooling project. It reframes the work as a game community engagement platform designed to improve retention in a live-service game environment.

The public version removes company-specific naming, private integrations, and live operational details. What remains is the product logic: how progression, trust, recognition, rewards, and event cadence can be combined into a retention system rather than a disconnected set of community features.

## Expected Impact (Hypothesis-Based)

- +10~15% improvement in 7-day retention
- +20% increase in daily community participation
- +30% increase in event engagement rate

These estimates are based on common live-service engagement patterns and similar retention loop implementations.

## Problem Definition

Live-service game communities often acquire users effectively during launches, patches, or campaigns, but fail to convert that attention into repeat behavior.

Common failure patterns:

- new members join during a content spike but do not form a return habit
- casual members drift because there is no low-friction reason to re-engage
- high-value contributors are active but under-recognized
- community activity depends too heavily on manual moderator effort
- social and in-community activity are tracked separately, so momentum does not compound

This creates a product problem, not just an operations problem. The system needs to support multiple retention loops across the player lifecycle.

## Product Hypothesis

Retention improves when a community platform turns player actions into:

- visible progression
- stronger trust signals
- recurring return loops
- lightweight social recognition

The system therefore combines role progression, wallet verification, social participation prompts, points, mini-games, and event automation into one engagement layer.

This hypothesis focuses on turning passive community presence into active, repeatable engagement behavior.

## Game Product Context

This project is intentionally framed for game PM rather than generic platform PM.

In a live-service game, community systems support the player lifecycle:

- onboarding: give new players fast orientation and an immediate reason to return
- progression: reinforce identity and status through visible milestones
- retention: create repeatable weekly reasons to engage between major content drops
- reactivation: bring lapsed players back with low-friction events and time-boxed incentives

This is also connected to live-ops reality:

- event cadence matters because community energy drops between game beats
- recognition matters because high-signal players often shape guild or community culture
- operator leverage matters because manual community programming does not scale

The core idea is that community design can support the same goals as game design: habit formation, progression clarity, social stickiness, and repeat engagement.

## How to Evaluate This Project

This project is structured to demonstrate how product decisions are made, not just what was built.

It demonstrates PM thinking through:

- problem definition before feature listing
- user segmentation across different retention stages
- explicit system design instead of isolated utilities
- prioritization logic tied to retention impact
- hypothesis-based success metrics
- tradeoff awareness around what should and should not be exposed publicly

## User Segments And Retention Jobs

| Segment | Retention risk | Core need | Product response |
| --- | --- | --- | --- |
| New members | Day 1 drop-off | Immediate orientation and purpose | Fast progression milestones and starter rewards |
| Casual members | Day 7 inactivity | Low-effort re-entry | Scheduled events, mini-games, time-boxed incentives |
| Trusted members | Stalled commitment | Clear unlock path | Verification-based access and gated value |
| Top contributors | Contribution fatigue | Recognition and status | Roles, visibility, recurring eligibility |
| Community operators | Inconsistent cadence | Reliable execution | Event automation and shared reward logic |

## System Design

This project is built around four retention loops.

### 1. Trust Loop

User problem: "I do not have a reason to commit more deeply."

System response:

- verification acts as a progression milestone, not just a compliance step
- higher-trust users unlock roles, gated participation, and higher-value rewards
- trust becomes a bridge from passive presence to meaningful engagement

### 2. Recognition Loop

User problem: "My effort is not visible."

System response:

- points create a shared scoring layer across multiple activities
- roles convert effort into visible status inside the community
- recognition reinforces identity rather than just accumulation

### 3. Reactivation Loop

User problem: "There is no compelling reason to come back this week."

System response:

- inactivity windows identify members at risk of churn
- lightweight events and mini-games create easy re-entry moments
- automated scheduling reduces dependence on manual moderator effort

### 4. Social Amplification Loop

User problem: "Community energy does not extend beyond the server."

System response:

- social participation tasks connect external activity to internal progression
- social activity supports both retention and top-of-funnel awareness
- the same reward layer keeps external activity tied to community value

## Prioritization Strategy

I would prioritize this system using three lenses:

1. Impact versus complexity
2. Retention stage coverage
3. Behavior loop strength

### What I Would Build First

Phase 1 would focus on the lowest-complexity, highest-retention-leverage systems:

- points and reward framework
- role progression
- automated recurring events

Why first:

- they create immediate Day 1 to Day 7 retention value
- they support multiple user segments at once
- they establish the core engagement loop before adding specialized layers

Phase 2 would add:

- mini-games
- inactivity-based reactivation triggers
- basic social participation prompts

Why second:

- they improve re-entry and weekly habit formation
- they are most valuable after a base progression loop already exists

Phase 3 would add:

- verification-based unlocks
- more advanced segmentation
- higher-value event gating and recognition logic

Why third:

- these features are more powerful for committed users than for new users
- they depend on an already functioning progression system
- they are useful once there is enough engagement to justify deeper segmentation

In PM terms, the prioritization principle is: build the broadest retention loop first, then layer trust and segmentation once user behavior data exists.

## Features Mapped To User Problems

| User problem | System feature | Why it matters |
| --- | --- | --- |
| "I joined, but I do not know why I should stay." | Role progression | Gives members visible status and momentum |
| "I do not trust this community enough to do more." | Wallet verification | Creates a trust milestone and unlock path |
| "There is nothing to do this week." | Mini-games and scheduled events | Reduces re-entry effort |
| "My effort is invisible." | Points and rewards | Converts actions into recognition |
| "The community feels quiet between game beats." | Social participation prompts | Extends activity beyond the server |
| "Everything depends on moderators being online." | Event automation | Makes engagement loops repeatable and scalable |

## Expected Impact

This public repository does not claim production outcomes. The estimates below are hypothesis-based and reflect realistic directional targets for a system like this if validated in a live-service environment.

Hypothesis-based expected impact:

- 5-15% improvement in Day 7 return rate after introducing recurring event and progression loops
- 10-20% increase in weekly participation among casual members when low-friction mini-games and time-boxed incentives are added
- 5-10% increase in repeat event participation after moving from manually run events to a predictable cadence
- 10-25% improvement in verification completion among socially active members when verification is connected to clear unlock value
- 20-30% reduction in moderator coordination effort for recurring engagement programs through automation

These are not presented as historical results. They are working targets that would guide roadmap decisions and experiment design.

## Experimentation Approach

I would validate the system through lightweight live-ops style experimentation rather than assuming the loops work by default.

Example approaches:

- A/B test different onboarding reward structures for Day 1 to Day 7 retention
- cohort analysis for members exposed to recurring events versus manually scheduled events
- segmented analysis for verified versus unverified members after unlock incentives are introduced
- participation funnel analysis across event announcement, join, repeat join, and reward redemption

Success would look like:

- directional lift in Day 7 and Day 30 returning member rate
- stronger repeat participation across consecutive event cycles
- higher conversion from casual participation to trust-based actions
- lower moderator effort per recurring event launched

## Trade-Offs And Next Improvements

Trade-offs in this portfolio version:

- private service integrations are removed, so operational complexity is intentionally abstracted
- the demo uses seeded data, so it shows decision logic rather than production evidence
- the current version emphasizes retention systems over full live-ops tooling depth

What I would improve next:

- add a sample roadmap showing phased rollout by quarter or release cycle
- add a mock KPI dashboard to show how a PM would review outcomes over time
- add example experiment briefs for one onboarding test and one reactivation test
- add a clearer guild or clan layer to make the multiplayer social context even more game-specific

## Project Structure

```text
config/
  settings.py
domain/
  entities/
  repositories/
use_cases/
  community_retention_use_cases.py
interface_adapters/
  controllers/
  presenters/
infrastructure/
  repositories/
  sample_data/
docs/
  metrics-framework.md
  pm-case-study.md
  system-design.md
main.py
```

## How To Review This Portfolio

1. Read this README for the product framing and decision logic.
2. Read `docs/pm-case-study.md` for the strategic rationale.
3. Read `use_cases/community_retention_use_cases.py` to see how user problems map to interventions.
4. Run `python main.py` to view the mock retention report.

## Running The Demo

```bash
python main.py
```

The script prints a deterministic retention snapshot and recommended interventions based on seeded dummy data.

## What This Demonstrates

This case study is designed to show that the candidate can:

- define a retention problem clearly
- connect user behavior to product systems
- prioritize features based on leverage, not novelty
- frame success in measurable terms
- think in live-service game loops rather than isolated tools

## Public-Safe Scope

- all names and sample users are fictional
- all data is mock data
- live authentication and private API workflows were removed
- no company-specific identifiers remain in the active project structure
