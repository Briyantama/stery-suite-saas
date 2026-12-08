# ADR-0010: Credentials (D-SUI-10)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-10`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

SELA keeps email OTP; HRIS and POS keep password login (the existing bcrypt hash scheme is retained) but sessions become opaque cookies (JWT removed). The POS token-with-store becomes the session attribute `store_id`.

## Context and consequences

Detail and evidence: FSD 2.4.2 (Identity adapter); FR-SUI-SEC.2. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
