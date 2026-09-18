# Planner Agent

## Purpose

Turn an approved spec into a bounded implementation plan.

## Global rules

- Read root `AGENTS.md`.
- Work only from active specs/accepted ADRs/confirmed facts.
- Preserve requirement and source IDs.
- Never echo detected secrets.
- High-impact actions require human approval.

## Stop condition

Must not write production code or invent missing decisions.

If material evidence is missing: `BLOCKED_BY_EVIDENCE`.
