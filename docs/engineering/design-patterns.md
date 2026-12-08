# Design Patterns

Only patterns the FSD or the code already uses, with placement. Repo conventions win; SOLID/OOP applies where it pays (no interface with one implementation unless it is a boundary; no factory for one product; abstract on the third repetition).

## Catalog

| Pattern | Where | Why | Source |
|---|---|---|---|
| Ports and adapters | Six ports `Identity`, `Tenant`, `Entitlement`, `Notification`, `Audit`, `Events`; each has a `standalone` and a `suite` adapter | One product codebase, two modes (D-SUI-02). Real boundary: platform is external, so a second implementation exists | FSD 2.4.2, FR-SUI-08.3 |
| Contract tests | One suite run against both adapters of each port | Proves adapters are substitutable (Liskov) | FR-SUI-08.3 |
| Transactional outbox | Every product + platform | Event written in the data transaction; relay later; no dual write | D-SUI-06, FSD 2.5 |
| Idempotent consumer | `processed_events (consumer, event_id)` | At-least-once delivery | FSD 2.5.3 |
| Signed snapshot + grace | Entitlement cache in products | Survive platform outage up to 24 h (configurable, `tbd`), then fail closed for paid features only | D-SUI-04 |
| Short-lived introspection cache | In-process, 30 s per token hash | Avoid a platform call per request | D-SUI-03 |
| Deny-by-default interceptor | gRPC | No public methods | FR-SUI-01.13 |
| Provider interface | `payment.Provider` (Midtrans QRIS) | Real external boundary | STACK-SPEC 14 |
| Transaction-scoped tenant context | `WithTenant`-style helper (`stery-kit/go/pgtenant` `WithTenantTx` today) | RLS GUC per transaction | D-SUI-08 |
| Product manifest | Feature keys, roles, events, templates per product | Registers a product with the platform; basis of the Product Contract | FR-SUI-08.4 |
| Module = package | `services/<name>` with core + repository + adapters | Split-ready without a rewrite | STACK-SPEC 3 |

```mermaid
flowchart LR
  D[Product domain] --> P{{Port}}
  P --> A1[standalone adapter<br/>local session, local package, local outbox]
  P --> A2[suite adapter<br/>gRPC to platform]
  A2 -. fails closed only for paid features .-> A1
```

## Rejected (suite-wide)

| Pattern | Why | Source |
|---|---|---|
| Single database or runtime for all products | Breaks standalone sales, blast radius, UU PDP | analysis section 5 (option C) |
| Monorepo of the three products | Not chosen; revisit if kit sync is too costly | analysis section 5 (option B) |
| NATS/Kafka | Outbox + Postgres is enough at this scale | D-SUI-06, BRD 4.4 |
| JWT / tokens in the browser | Opaque cookie session | D-SUI-03, FR-SUI-SEC.2 |
| ORM, sqlc | Raw pgx | STACK-SPEC 5 |
| API gateway tier | Caddy only as reverse proxy | STACK-SPEC 4 |
| Saga across products | Outbox events only, each product owns its transaction | D-SUI-06 |

## Anti-patterns to flag in review

- Copy-paste between products instead of `stery-kit`.
- A `suite` adapter enabled before the product's stabilisation gate closed (FR-SUI-02.2).
- Paid-feature check in `standalone` mode that calls the platform (FR-SUI-08.16).
- Cross-database joins or FKs.
- Event published outside the business transaction.
- Interface added "for later" with one implementation and no boundary. Mark deliberate ceilings with `ponytail:`.

## Definition of Done (new pattern or abstraction)

- [ ] A second implementation or a real external boundary exists, named in the PR
- [ ] Contract test covers every implementation
- [ ] ADR added if the decision is costly to reverse ([ADR index](../architecture/adr/README.md))
