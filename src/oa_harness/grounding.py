from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class GroundedClaim:
    claim: str
    source_ids: tuple[str, ...]
    authority: str

def validate_claim(claim: GroundedClaim) -> list[str]:
    errors: list[str] = []
    if not claim.claim.strip():
        errors.append("claim is empty")
    if not claim.source_ids:
        errors.append("claim has no source IDs")
    if not claim.authority.strip():
        errors.append("claim has no authority")
    return errors
