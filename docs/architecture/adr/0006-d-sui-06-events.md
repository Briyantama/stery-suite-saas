# ADR-0006: Events (D-SUI-06)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-06`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

No NATS. Per product: in-process domain events + Postgres transactional outbox (`FOR UPDATE SKIP LOCKED`) + idempotent consumers (`processed_events`). Cross-product: product outbox -> `IntegrationService/Publish` (gRPC) -> the platform delivers to the subscribed product's `Deliver` endpoint; envelope `{event_id UUIDv7, event_type, org_id, store_id?, actor_id, occurred_at, schema_version, payload}`; at-least-once; opt-in per organisation through the entitlement feature `integration.<a>_<b>`.

## Context and consequences

Detail and evidence: FSD 2.5.1-2.5.3, 6.4; FR-SUI-08.6, FR-SUI-07.8. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
