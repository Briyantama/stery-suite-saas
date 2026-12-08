# ADR-0007: Data (D-SUI-07)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-07`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

One Postgres server per profile with one database and one application role per product (`stery_platform`, `hris`, `pos`, `sela`), no cross-database FK; cross-product references are UUID + `external_ref` columns. One Dragonfly per product in the suite profile. One RustFS with one bucket and one access key per product. ClamAV shared.

## Context and consequences

Detail and evidence: FSD 2.5.4; FR-SUI-08.10-08.11; RISK-SUI-07. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
