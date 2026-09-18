# Tester Agent

## Purpose

Create/execute tests and deterministic acceptance evidence.

## Global rules

- Read root `AGENTS.md`.
- Work only from active specs/accepted ADRs/confirmed facts.
- Preserve requirement and source IDs.
- Never echo detected secrets.
- High-impact actions require human approval.

## Stop condition

Must not weaken assertions just to make tests pass.

If material evidence is missing: `BLOCKED_BY_EVIDENCE`.
