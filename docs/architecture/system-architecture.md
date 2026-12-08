# System Architecture

Normative detail: [FSD](../FSD_Stery_Suite.en.md) section 2 (this doc is the map). Principle (D-SUI-01, [ADR 0001](adr/0001-d-sui-01-composition-not-consolidation.md)): composition, not consolidation. Three products stay separate deployables with separate databases; the `stery-suite` platform is the fourth.

## Context

```mermaid
flowchart LR
  subgraph Browser
    CW[Console apps/web]
    HW[HRS web]
    PW[POS web]
    SW[SELA web]
  end
  subgraph Platform[stery-suite platform]
    PAPI[REST /api/v1]
    PG[gRPC stery.platform.v1]
    PDB[(Postgres stery_platform)]
    PDF[(Dragonfly 6380)]
  end
  HA[HRS API] -- Introspect, Check, Publish --> PG
  PA[POS API] -- Introspect, Check, Publish --> PG
  SA[SELA API] -- Introspect, Check, Publish --> PG
  PG -- Deliver --> HA & PA & SA
  CW --> PAPI
  HW --> HA
  PW --> PA
  SW --> SA
  PAPI --> PDB
  PG --> PDB
  PAPI --> PDF
  PAPI -- QRIS --> MT[Midtrans]
  K[stery-kit] -. code .-> HA & PA & SA & Platform
```

Source: FSD 2.2 diagram; `stery-kit` edge added from `stery-kit/README.md`.

## Platform modules (FSD 2.2)

| # | Module | Package (target) | Responsibility | Transport |
|---|---|---|---|---|
| 01 | IAM | `services/iam` | Users, orgs, members, invitations, sessions, platform RBAC, service tokens | REST, gRPC `SessionService`, `LinkService` |
| 02 | ENT | `services/entitlement` | Catalogue, entitlements, signed snapshots, usage | REST, gRPC `EntitlementService` |
| 03 | BIL | `services/billing` | Prices, subscriptions, invoices, `Provider`, webhook, renewal jobs | REST |
| 04 | NTF | `services/notification` | Notification outbox, SMTP worker, templates | gRPC `NotificationService` |
| 05 | AUD | `services/audit` | Append-only `audit_logs`, product audit sink | REST, gRPC `AuditService` |
| 06 | ADM | `services/admin` + `apps/web` | Operator API and console | REST |
| 07 | INT | `services/integration` | Org-tenant links, event publish/deliver, retry, dead-letter | gRPC `IntegrationService`, `LinkService` |
| 08 | DEP | `deploy/`, `scripts/`, `kit/` | Deployment profile, Product Contract, shared kit | n/a |

The platform is one Go process; boundaries are Go interfaces and proto so modules can be split later. These modules are the target; the S1/S4 tasks build them.

## Two modes per product (D-SUI-02)

`STERY_MODE=standalone|suite` (default `standalone`). Product domain code talks to six ports; each has two adapters. See [design-patterns.md](../engineering/design-patterns.md). `standalone` never needs the platform (FR-SUI-08.16).

## Cross-product event flow (D-SUI-06)

```mermaid
sequenceDiagram
  participant A as Product A outbox
  participant P as Platform IntegrationService
  participant B as Product B DeliveryService
  A->>P: Publish(envelope) via ticker worker
  P->>P: validate, opt-in check, deliveries (idempotent per event_id)
  P->>B: Deliver(envelope)
  B->>B: processed_events check, execute
  B-->>P: ack
```

Opt-in per org through entitlement feature `integration.<a>_<b>`. Hypothesis integrations: INT-1 HRS to POS staff link, INT-2 HRS gathering creates a SELA event, INT-3 POS store event creates a SELA event (stage S5, OQ-9).

## Deployment profile (FSD 2.5.4)

| Service | API | gRPC | Web |
|---|---|---|---|
| Platform | 8180 | 9190 | 5273 |
| HRIS | 8280 | 9290 | 5373 |
| POS | 8380 | 9390 | 5473 |
| SELA | 8080 | 9090 | 5173 |

Shared: PostgreSQL 18 on 5432 (4 DBs), Dragonfly 6379/6380/6381/6382, RustFS 9000/9001, ClamAV 3310, Caddy 80/443. Details: [database-standards.md](../engineering/database-standards.md).

## Repo structure

| Repo | Role | Wiring |
|---|---|---|
| `stery-suite` (this) | Specs, tracker archive, `scripts/`; platform code is target (`apps/api`, `apps/web`, `kit/`, `api/proto/v1`, `deploy/` per FSD 2.6.1) | Parent; children are gitlinks without `.gitmodules` |
| SELA, POS-Stery, HRIS-Stery | Products (`apps/api`, `apps/web`) | `replace` to sibling `../../../stery-kit/go`; npm `file:../../../stery-kit/web` |
| stery-kit | Shared Go module + `@stery/kit` | CI checks it out as a sibling |

Children must stay side by side; Docker builds use the suite parent as build context.

## Not decided

Production hosting (OQ-5), cookie parent domain (OQ-3), grace period value (OQ-4), prices (OQ-1): see [risk-register.md](../planning/risk-register.md).
