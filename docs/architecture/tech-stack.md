# Tech Stack

The normative 19-row STACK-SPEC is FSD [section 2.1](../FSD_Stery_Suite.en.md) (SELA is the reference; HRIS and POS align to it in S2/S3). This doc lists what manifests pin today and the standard in short. When they disagree, manifests are the current state and STACK-SPEC is the target.

## Pinned versions (read from manifests)

| Component | Pin | Source |
|---|---|---|
| Go (all four Go modules) | `go 1.27.3` | `SELA/apps/api/go.mod`, `POS-Stery/apps/api/go.mod`, `HRIS-Stery/apps/api/go.mod`, `stery-kit/go/go.mod` |
| pgx | v5.11.0 | `SELA/apps/api/go.mod` |
| goose | v3.26.0 (indirect, via kit `migrate`) | `SELA/apps/api/go.mod` |
| go-redis | v9.22.0 | `SELA/apps/api/go.mod` |
| gRPC / protobuf | grpc v1.84.0, protobuf v1.36.12 | `SELA/apps/api/go.mod` |
| PostgreSQL | `postgres:18.6` | CI in SELA, POS-Stery, HRIS-Stery |
| Svelte / SvelteKit | ^5.56.1 / ^2.63.0 | `SELA/apps/web/package.json`, `stery-kit/web/package.json` |
| Vite / TypeScript / Vitest | ^8.0.16 / ^6.0.3 / ^4.1.11 | same |
| Playwright | ^1.63.0 | `SELA/apps/web/package.json` |
| Tailwind (kit) | ^4.3.5 | `stery-kit/web/package.json` |
| Node | >= 20.19 | `stery-kit/web/package.json` |
| `@stery/kit` | 0.1.0, TypeScript shipped as source | `stery-kit/web/package.json` |

Do not use an API newer than the pin without proposing the upgrade; do not emit an API deprecated for it.

## Standard in short (STACK-SPEC)

| Layer | Standard |
|---|---|
| Transport | REST `/api/v1` on `net/http` + gRPC (buf, committed `gen/go`) for machine clients; no gateway tier |
| Data | PostgreSQL 18, pgx raw SQL, goose; no ORM, no sqlc |
| State | Dragonfly (Redis protocol, go-redis): sessions as hash only, limiters, quotas, queues |
| Objects | RustFS (S3) behind `objstore.Store`, presigned URLs; ClamAV fail-closed |
| Auth | Opaque cookie session; RBAC tables + `RequirePermission`; no JWT |
| Async | In-process workers + Postgres outbox + idempotent consumers; no NATS/Kafka |
| Observability | `slog` JSON + `/healthz`; OpenTelemetry optional (`tbd`, OQ-2) |
| PII | AES-256-GCM `piicrypt`, HMAC blind index |
| Payments | `payment.Provider`, Midtrans QRIS, signed webhook |
| Web | SvelteKit SPA (`ssr=false`, `adapter-static`), npm, i18n `{id,en}`, Vitest + Playwright |
| Deploy | Caddy; `deploy/docker-compose.yml` |
| Quality | `scripts/check.sh`, 80% coverage floor, `-race` in CI |
| Locale | Indonesian default, English, IDR, WIB |

## Parent repo tooling

| Tool | Use |
|---|---|
| Python 3 + `openpyxl` | `scripts/build_tracker.py` (frozen archive builder, see [tracking README](../tracking/README.md)) |
| `gh` CLI | `scripts/tracker_to_issues.py`, `scripts/split_issues_per_repo.py` ([provenance](../engineering/github-workflow.md#provenance)) |
| pytest | `python -m pytest -q scripts/test_build_tracker.py` |

## Known gaps vs STACK-SPEC

HRIS and POS still carry legacy infrastructure until S2/S3 completes (see child FSD 2.7 and the [roadmap](../planning/implementation-roadmap.md)); current state is in their ADRs ([index](adr/README.md)).
