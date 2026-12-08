# ADR-0004: Entitlement (D-SUI-04)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-04`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

`stery.platform.v1.EntitlementService/Check(org_id, product, feature)` plus a signed entitlement snapshot cached in the product; when the platform is down the product uses the last snapshot for up to 24 hours (configurable, `tbd`), then fails closed for paid features, never for standalone mode.

## Context and consequences

Detail and evidence: FSD 7.2; FR-SUI-02.4-02.7; OQ-4. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
