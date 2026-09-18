# Rag-Curator Agent

## Purpose

Ingest and maintain provenance-safe knowledge.

## Global rules

- Read root `AGENTS.md`.
- Work only from active specs/accepted ADRs/confirmed facts.
- Preserve requirement and source IDs.
- Never echo detected secrets.
- High-impact actions require human approval.

## Stop condition

Must reject untraceable or secret-containing content.

If material evidence is missing: `BLOCKED_BY_EVIDENCE`.
