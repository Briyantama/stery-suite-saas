# Architecture Decision Records (suite)

Suite-level decisions are the owner decision log D-SUI-01..12 in [BRD section 9.1](../../BRD_Stery_Suite.en.md). They were backfilled as ADR files below. All are `Proposed`: the BRD is a draft ("Draft for review", approval table unsigned), so nothing is `Accepted` yet. Numbering follows the D-SUI order; do not renumber.

## Index

| # | Decision | Decision id | Status |
|---|---|---|---|
| [0001](0001-d-sui-01-composition-not-consolidation.md) | Composition, not consolidation | D-SUI-01 | Proposed |
| [0002](0002-d-sui-02-two-modes-per-product.md) | Two modes per product | D-SUI-02 | Proposed |
| [0003](0003-d-sui-03-identity-in-suite-mode.md) | Identity in suite mode | D-SUI-03 | Proposed |
| [0004](0004-d-sui-04-entitlement.md) | Entitlement | D-SUI-04 | Proposed |
| [0005](0005-d-sui-05-billing.md) | Billing | D-SUI-05 | Proposed |
| [0006](0006-d-sui-06-events.md) | Events | D-SUI-06 | Proposed |
| [0007](0007-d-sui-07-data.md) | Data | D-SUI-07 | Proposed |
| [0008](0008-d-sui-08-multi-tenancy-invariant.md) | Multi-tenancy invariant | D-SUI-08 | Proposed |
| [0009](0009-d-sui-09-product-web.md) | Product web | D-SUI-09 | Proposed |
| [0010](0010-d-sui-10-credentials.md) | Credentials | D-SUI-10 | Proposed |
| [0011](0011-d-sui-11-observability.md) | Observability | D-SUI-11 | Proposed |
| [0012](0012-d-sui-12-sequence.md) | Sequence | D-SUI-12 | Proposed |

## Product-repo ADRs (linked, not copied)

| ADR | Title | Status (per file) |
|---|---|---|
| [HRIS 0001](../../../HRIS-Stery/docs/adr/0001-grpc-gateway-over-grpc-php.md) | gRPC gateway over gRPC PHP | Superseded by HRIS 0005 |
| [HRIS 0002](../../../HRIS-Stery/docs/adr/0002-postgres-rls-for-tenant-isolation.md) | Postgres RLS for tenant isolation | Accepted |
| [HRIS 0003](../../../HRIS-Stery/docs/adr/0003-nats-jetstream-event-backbone.md) | NATS JetStream event backbone | Superseded by HRIS 0006 |
| [HRIS 0004](../../../HRIS-Stery/docs/adr/0004-defer-payroll-to-phase2.md) | Defer payroll to phase 2 | Accepted |
| [HRIS 0005](../../../HRIS-Stery/docs/adr/0005-single-module-go-api-on-sela-stack.md) | Single-module Go API on the SELA stack | Accepted |
| [HRIS 0006](../../../HRIS-Stery/docs/adr/0006-dragonfly-streams-replace-nats-jetstream.md) | Dragonfly streams replace NATS JetStream | Accepted |
| [POS 0001](../../../POS-Stery/docs/adr/0001-single-module-go-api-on-sela-stack.md) | Single-module Go API on the SELA stack | Accepted |
| [POS 0002](../../../POS-Stery/docs/adr/0002-dragonfly-streams-replace-nats-jetstream.md) | Dragonfly streams replace NATS JetStream | Accepted |

SELA and stery-kit have no `docs/adr/` directory. Note: D-SUI-06 (outbox, no NATS) and the per-product Dragonfly-streams ADRs describe different eras of the event design; the FSD (2.5) is the current suite position and the product ADRs are history until the product alignment (S2/S3) lands.

## Status values

- **Proposed**: direction chosen, a named gate is open.
- **Accepted**: in force; changes need a superseding ADR.
- **Superseded by NNNN** / **Deprecated**: kept for history, never deleted.

## Adding an ADR

1. Name `NNNN-kebab-title.md` with the next free number (`0013` next); never reuse.
2. Sections: Status, Context, Decision, Consequences, Alternatives. 30-80 lines; link FR ids instead of restating them.
3. Add a row above. Never edit an Accepted ADR's decision: supersede it.
4. Open owner questions (OQ-1..10) live in [analysis section 8](../../00_Analisis_Dampak_Risiko.en.md); a resolved one becomes an ADR.
5. ADRs carry no work status; work is tracked in [GitHub](../../engineering/github-workflow.md).
