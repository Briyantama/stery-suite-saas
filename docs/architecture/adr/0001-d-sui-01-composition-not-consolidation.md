# ADR-0001: Composition, not consolidation (D-SUI-01)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-01`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

The three products remain separate deployables with separate databases. A fourth deployable, the `stery-suite` platform, holds organisation/identity, entitlement, billing, notification hub, audit sink, and console. Shared Go code in `stery-suite/kit` (lifted from SELA `internal/{httpx,config,db,testdb,audit,piicrypt,objstore,health}`, plus `tenantdb`, `session`, `outbox`).

## Context and consequences

Detail and evidence: FSD 2.2, 2.6; analysis section 5 (option A chosen, B not chosen, C rejected). Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
