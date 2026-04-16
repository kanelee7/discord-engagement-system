# System Design

## Objective

This public portfolio version frames the product as a game community engagement platform designed to improve retention. The system is not centered on isolated commands. It is centered on converting participation signals into repeat reasons to return.

## Design Principles

1. Reduce drop-off after onboarding.
2. Create multiple return loops instead of relying on one feature.
3. Reward identity, participation, and social proof in different ways.
4. Keep sensitive integrations behind interfaces or remove them entirely from the public build.

## Core Loops

### 1. Trust Loop

- User verifies identity through a safe abstracted verification step.
- The system unlocks gated roles and higher-value participation paths.
- The user receives clearer status and stronger incentives to stay engaged.

### 2. Recognition Loop

- User earns points through recurring actions.
- The platform converts contributions into visible roles and event access.
- Recognition increases both retention and social signaling inside the community.

### 3. Reactivation Loop

- The system detects inactivity windows.
- Automated events and mini-games create low-friction return opportunities.
- Returning members are funneled back into the points and recognition loops.

## Public-Safe Architecture

- `domain`: business entities and repository contracts
- `use_cases`: retention decisions and campaign logic
- `interface_adapters`: controller and presenter boundaries
- `infrastructure`: mock repositories and seed data only

## Why The Public Version Is Smaller

The production bot included live service integrations, operational automations, and implementation details that should not be published. This version keeps the product thinking, architecture, and retention model while removing operational secrets and company-specific workflows.
