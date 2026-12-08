# ADR-0008: Multi-tenancy invariant (D-SUI-08)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-08`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

RLS mandatory for HRS, POS, platform: `ENABLE`+`FORCE`, `tenant_isolation` policy with `USING` and `WITH CHECK`, `current_setting('app.tenant_id', true)::uuid` set per transaction by `kit/tenantdb.WithTenant`; POS adds `app.store_id`; application role NOBYPASSRLS; separate migration role; cross-tenant tests mandatory per module. SELA only adds nullable `hosts.org_id` and `hosts.external_subject` in suite mode, with no RLS change.

## Context and consequences

Detail and evidence: FSD 5.2; FR-SUI-SEC.5; RISK-SUI-04. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
