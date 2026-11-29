"""Vendor-neutral model adapter boundary (REQ-007, ADR-0002).

The production LLM provider/model is not selected. FACT-007 remains unknown.
`oa-harness run` must not invoke this adapter (REQ-008).
"""
from __future__ import annotations


class NullModelAdapter:
    """Placeholder adapter. It is not a provider choice and is unused by the runner."""

    def complete(self, prompt: str) -> str:
        raise RuntimeError(
            "NullModelAdapter is unused; deterministic harness run must not call a model "
            "(FACT-007 remains unknown)"
        )
