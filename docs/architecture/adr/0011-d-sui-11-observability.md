# ADR-0011: Observability (D-SUI-11)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-11`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

SELA baseline = `slog` JSON + `/healthz`. OpenTelemetry/Prometheus (present in HRIS and POS) are not in the baseline; recorded as an open owner decision `tbd` (optional `kit` module).

## Context and consequences

Detail and evidence: FSD 9 (Observability); FR-SUI-08.15; OQ-2; RISK-SUI-15. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
