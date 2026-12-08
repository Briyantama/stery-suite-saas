# ADR-0009: Product web (D-SUI-09)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-09`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

Each product has one `apps/web` (SvelteKit SPA); POS merges admin and cashier into the route groups `(admin)` and `(cashier)`; PWA service worker scope per area that needs offline (POS cashier `/cashier/`, SELA guest `/e/`). Suite console = `stery-suite/apps/web`.

## Context and consequences

Detail and evidence: FSD 10; RISK-SUI-05. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
