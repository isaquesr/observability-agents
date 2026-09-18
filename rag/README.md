# RAG Architecture

RAG grounds an agent; it does not decide project truth.

## Retrieval order

1. active spec / acceptance
2. accepted ADR
3. confirmed fact
4. approved plan / bounded task
5. repository code/tests
6. official external documentation
7. exploratory notes

## Required chunk metadata

- `chunk_id`
- `source_id`
- `content`
- `locator`
- `content_sha256`
- `authority`
- `revision`
- `status`
- `tags`

Any chunk missing provenance is rejected.
