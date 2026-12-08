# Scalability and Maintainability

The repos set no SLA, quota or latency target (FSD section 9: all such numbers are `tbd`). This doc records the structural rules and ceilings; numbers are added only when the owner decides.

## Modularity rules

| Rule | Source |
|---|---|
| Platform = one Go process, modules as packages, boundaries as Go interfaces and proto; split later without rewrite | FSD 2.2, STACK-SPEC 3 |
| Workers (ticker, delivery) run in the same process; process split `tbd` | FSD 9 notes |
| Products stay separate deployables with separate DBs; composition not consolidation | D-SUI-01 |
| Shared code only through `stery-kit` (Go module `github.com/Briyantama/stery-kit/go`, npm `@stery/kit`) | `stery-kit/README.md` |
| Kit stays product-agnostic | `stery-kit/README.md` |
| One alignment (kit, POS, HRIS) at a time; each ends at its stabilisation gate | D-SUI-12, RISK-SUI-08 |

## Kit versioning

| Topic | Today (repo state) | Target (FSD, `[INFERENCE]`) |
|---|---|---|
| Wiring | Local `replace => ../../../stery-kit/go` and npm `file:../../../stery-kit/web` | Tagged `kit/vX.Y.Z` + `go.work` locally (OQ-F3) |
| CI | Kit checked out as sibling; SELA pins a commit in `.github/actions/setup-sela`; HRIS/POS use the default branch | semver; products upgrade on their own schedule |
| Packages | `httpx health objstore migrate testdb pgtenant events authn ratelimit` | FSD also plans `tenantdb session outbox audit piicrypt config port contract` |

Drift between the two columns is expected until S1. A breaking kit change on `master` hits HRIS/POS CI immediately; pin the kit in CI before a breaking change (`Proposed`). Synchronisation cost is an accepted weakness of option A; review it if it becomes too expensive (FSD 2.6.3).

## Ceilings (known, deliberate)

| Ceiling | Upgrade path |
|---|---|
| Single platform process; workers in-process | Split by module boundary |
| Postgres outbox, `SKIP LOCKED` polling | Revisit only if delivery latency or volume demands |
| Per-product Dragonfly, no shared cache | n/a, by design |
| Observability = `slog` + `/healthz` | OpenTelemetry/Prometheus as optional kit module (D-SUI-11, OQ-2) |
| Hosting = dev machine + tunnel | Production hosting is open (OQ-5, RISK-SUI-13) |

## Performance rules

- Index `(org_id, ...)` on RLS tables; `deliveries` on `(status, next_attempt_at)`.
- Introspection cache 30 s; `Introspect` only on cache miss.
- Max page size 100.
- No avoidable N+1 or repeated work in hot paths; abstractions must not add hot-path cost.
- Targets (p95, availability) are `tbd`; add measured numbers before claiming one.

## Observability baseline

`slog` JSON, `/healthz`, `x-request-id` across gRPC (FR-SUI-08.15). Secrets and PII never logged ([security-standards.md](security-standards.md)).

## Tech-debt policy

- Deliberate shortcuts carry `ponytail:` naming the ceiling and the upgrade path.
- A ceiling that needs action becomes a GitHub issue, not a TODO.
- Status-vs-code contradictions are recorded in FSD 11.3 (RISK-SUI-09: truth is the code).
- Pin images and versions; no `:latest` in the suite profile (FR-SUI-08.13).

## Definition of Done (maintainability)

- [ ] No copy-paste across products; shared logic moved to `stery-kit`
- [ ] New ceiling marked `ponytail:` with an issue if it needs an upgrade
- [ ] Docs describe the final behavior, not the plan
