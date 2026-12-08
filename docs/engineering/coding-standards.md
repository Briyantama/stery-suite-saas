# Coding Standards

Suite-wide conventions. Source: FSD [section 2.1 STACK-SPEC](../FSD_Stery_Suite.en.md) (normative; SELA is the reference implementation). Each product repo's `CLAUDE.md` and `AGENTS.md` win for repo-local detail. Items tagged `Proposed` are not stated by the repo.

## Pinned versions (read from manifests)

| Item | Pin | Source |
|---|---|---|
| Go | `go 1.27.3` | `SELA/apps/api/go.mod`, `POS-Stery/apps/api/go.mod`, `HRIS-Stery/apps/api/go.mod`, `stery-kit/go/go.mod` |
| PostgreSQL | `postgres:18.6` (CI) | `SELA/.github/workflows/ci.yml`, `POS-Stery/.github/workflows/ci.yml`, `HRIS-Stery/.github/workflows/ci.yml` |
| Web | Svelte ^5.56.1, SvelteKit ^2.63.0, Vite ^8.0.16, TypeScript ^6.0.3, Vitest ^4.1.11, Node >= 20.19 | `stery-kit/web/package.json`, `SELA/apps/web/package.json` |

More in [tech-stack.md](../architecture/tech-stack.md). Never use an API newer than the pin without saying so; never emit an API deprecated for it.

## Layout (per product)

`apps/api` (one Go module), `apps/web` (SvelteKit SPA), `deploy/`, `scripts/`, `docs/`, `Makefile`, `CLAUDE.md`, `AGENTS.md` (STACK-SPEC row 1). Module = Go package `services/<name>`: core `Service` + Postgres repository + HTTP adapter + optional gRPC adapter (row 3).

## Go

| Rule | Source |
|---|---|
| One module per product; boundaries are Go interfaces and proto contracts | STACK-SPEC 3 |
| `net/http` `ServeMux` (`METHOD /path`), no router framework, no gateway tier | STACK-SPEC 4 |
| Raw SQL via pgx/v5; no ORM, no sqlc | STACK-SPEC 5 |
| Config from env, fail-fast validation, secrets never printed, `.env.example` without values | STACK-SPEC 12, FR-SUI-SEC.8 |
| Logging `log/slog` JSON; `x-request-id` propagated across gRPC | STACK-SPEC 11, FR-SUI-08.15 |
| No JWT, no NATS/Kafka, no ORM | BRD 4.4, FSD 2.1 notes |
| Format/lint: `gofmt`, `go vet`, `golangci-lint` | `SELA/scripts/check.sh` |
| Shared code goes into `stery-kit`, never copy-pasted between products | `stery-kit/README.md` |
| Kit stays product-agnostic: no claim names, schemas, routes | `stery-kit/README.md` |

## Web

SvelteKit 2 + Svelte 5, `ssr=false`, `adapter-static`, npm (no pnpm), `apiFetch` as the only API caller, i18n `{id,en}` catalogues with a parity test, Indonesian default, IDR, WIB (STACK-SPEC 15, 19). No tokens in the browser (FR-SUI-SEC.2). Gate: `npm run check && npm run test:unit` (`stery-kit/web/README.md`).

## Python (suite `scripts/` only)

`scripts/build_tracker.py` and the two issue-migration scripts are the only Python. Keep them stdlib + `openpyxl`; the one test is `python -m pytest -q scripts/test_build_tracker.py`.

## Design rules

- OOP/SOLID only where it pays: no interface with one implementation unless it is a real boundary (DB, HTTP, queue, clock, filesystem, platform). See [design-patterns.md](design-patterns.md).
- Deliberate ceilings carry a `ponytail:` comment naming the limit and the upgrade path.
- Standalone mode must not import platform code paths (FR-SUI-08.16).
- Proposed: functions under ~50 lines, files under ~800 lines (user-global rule, not a repo rule).

## Review checklist

- [ ] Matches the pinned versions; no deprecated API
- [ ] Error handled at every level; no swallowed errors
- [ ] Input validated at trust boundaries
- [ ] No secret, token or PII in code, logs, fixtures
- [ ] Tests at the right level; gate green
- [ ] Kit-worthy code lives in `stery-kit`, not duplicated
- [ ] FSD updated with the code when behavior or contract changed (process rule, STACK-SPEC 18)
