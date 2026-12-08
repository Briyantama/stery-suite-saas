# ADR-0005: Billing (D-SUI-05)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-05`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

Suite subscriptions (HRS, POS, bundles) are billed by the platform using SELA's `payment.Provider` abstraction (Midtrans QRIS). SELA per-event checkout stays inside SELA in both modes (Gratis/Hemat/Standar/Premium packages unchanged). HRS/POS/bundle prices `tbd`.

## Context and consequences

Detail and evidence: FSD 4.03, 7.3; OQ-1, OQ-6. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
