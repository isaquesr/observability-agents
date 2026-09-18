# Engineering Constitution

## C1 — Intent precedes implementation
Specs define what and why before agents design how.

## C2 — Evidence precedes assertion
Claims about correctness, architecture or project facts require evidence.

## C3 — Unknown is a first-class state
Material unknowns block implementation instead of being filled by model inference.

## C4 — Provenance survives retrieval
Retrieved context carries source ID, locator, revision and checksum.

## C5 — Role separation
Planning, implementation and independent verification are separate responsibilities.

## C6 — High-impact actions are gated
Production deploys, IAM mutations, destructive actions, state mutation and Terraform apply require explicit human approval.

## C7 — Secrets are outside prompts
Credentials and sensitive values are not repository knowledge and are not copied into model context.

## C8 — Observability is part of correctness
Agent runs must be reconstructable from structured traces/evidence without storing sensitive prompt content by default.

## C9 — Vendor portability
Core contracts describe capabilities before products. Providers are adapters.

## C10 — Small reversible changes
Prefer bounded tasks, tests, evidence and revertible PRs.
