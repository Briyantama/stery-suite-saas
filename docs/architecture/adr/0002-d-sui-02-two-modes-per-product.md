# ADR-0002: Two modes per product (D-SUI-02)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-02`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

Env `STERY_MODE=standalone\|suite`, default `standalone`. `standalone` = current behaviour (own users, sessions, packages). `suite` = the product delegates identity, entitlement, billing, notification, audit to the platform through the Go ports `Identity`, `Tenant`, `Entitlement`, `Notification`, `Audit`, `Events` with two adapters each.

## Context and consequences

Detail and evidence: FSD 2.4.2 (ports), FR-SUI-08.1-08.3. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
