# Data Flow

1. Human or CI establishes a bounded task envelope.
2. Context builder retrieves only authorized project knowledge.
3. Retrieved chunks retain source/provenance metadata.
4. Model receives task + bounded context, not unrestricted secrets.
5. Proposed tool calls pass through policy classification.
6. High-impact calls require explicit approval.
7. Tool responses are treated as untrusted data.
8. Implementation/test output is verified deterministically where possible.
9. Verifier independently inspects change + evidence.
10. Sanitized run metadata is emitted as observability/evidence.
