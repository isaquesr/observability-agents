# Runbook — RAG Ingestion

1. Register source in `rag/sources.yaml`.
2. Assign authority and lifecycle status.
3. Reject secrets/private keys.
4. Normalize without destroying source locators.
5. Chunk with stable chunk IDs.
6. Hash content.
7. Validate against `rag/chunk.schema.json`.
8. Index only validated chunks.
9. Keep revision so stale chunks can be invalidated.
