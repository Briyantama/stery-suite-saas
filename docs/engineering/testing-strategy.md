# Testing Strategy

Sources: FSD STACK-SPEC rows 5, 17, 18; FR-SUI-08.14, 08.16; FSD section 9; each repo's `scripts/check.sh` and `.github/workflows/ci.yml`. TDD RED/GREEN is the repo process (STACK-SPEC 18).

## Gates per repo

The parent has **no Makefile and no CI workflow**. Its one check:

```
python -m pytest -q scripts/test_build_tracker.py
python scripts/build_tracker.py --check     # validate tracker archive (needs openpyxl)
```

| Repo | Gate | CI |
|---|---|---|
| SELA | `bash scripts/check.sh` (proto drift, gofmt, vet, golangci-lint, `go test -cover`, svelte-check, vitest coverage, real-stack e2e; `CHECK_STAGES`, `SKIP_E2E=1`) | `.github/workflows/ci.yml` (jobs image, clamav, midtrans, go, web, e2e) |
| POS-Stery | `scripts/check.sh` (`CHECK_STAGES` default `go web`) | `.github/workflows/ci.yml` (image, go, web) |
| HRIS-Stery | `scripts/check.sh` | `ci.yml`, `cd-staging.yml` |
| stery-kit | `cd go && go build ./... && go vet ./... && go test ./...`; `cd web && npm run check && npm run test:unit` | none in repo |

CI checks `Briyantama/stery-kit` out as a sibling before building. Go DB tests need `TEST_DATABASE_URL` (Postgres 18.6); Redis-protocol tests need `TEST_REDIS_ADDR`.

## Pyramid

| Level | Scope | Notes |
|---|---|---|
| Unit | Functions, services | Table-driven; `kit/testdb.NewMigrated` for real Postgres via template cloning |
| Integration | Postgres, Dragonfly, adapters | Real DB, no mocked SQL; cross-tenant tests |
| Contract | `kit/contract` suite run against both adapters of each port | FR-SUI-08.3 (target) |
| E2E | Real stack, Playwright (Chrome channel) | `SELA/apps/web/tests/e2e` |

## Suite-specific required tests (from FSD)

| Test | Requirement |
|---|---|
| Cross-tenant: insert org A, set GUC to org B, expect zero rows and rejected write, per table with `org_id` | FR-SUI-SEC.5, NFR-SUI-04 |
| Migrations up -> down -> up on a fresh DB in CI; app role cannot bypass RLS | FSD 5.5 |
| "No platform" CI job per product: all tests pass in `standalone` | FR-SUI-08.16, NFR-SUI-12 |
| Platform-down e2e: snapshot used, then fail closed for paid features | NFR-SUI-02 |
| Duplicate delivery and crash-mid-claim for outbox consumers | NFR-SUI-07 |
| Interceptor: no token, old token, replay | NFR-SUI-06 |
| Webhook table: valid, forged, different amount, duplicate | NFR-SUI-11 |
| `audit_logs` rejects `UPDATE`/`DELETE` | NFR-SUI-10 |
| i18n catalogue parity | NFR-SUI-13 |
| Proto drift: `scripts/proto-gen.sh --check` | STACK-SPEC 4 |
| Product Contract conformance: `scripts/conformance.sh` (19-item STACK-SPEC) | FR-SUI-08.7 (target) |

## Coverage

FSD sets an **80% floor** and `-race` in CI (FR-SUI-08.14, STACK-SPEC 17); SELA runs `go test $race_flag ./... -cover` with `RACE=1` in CI (`SELA/scripts/check.sh`). Web coverage floor is enforced by each repo's vitest config; read it there. Proposed: apply the same 80% to the platform and `kit`.

## Definition of green

A task needs a GREEN commit hash in the product repo (or `n/a (reason)`) before `Completed` ([github-workflow.md](github-workflow.md), [tracking/README.md](../tracking/README.md)). A Pending Verification task names the open check.

## Flake policy (Proposed)

Rerun a failing stage once alone before suspecting code (SELA `CLAUDE.md` notes load-induced Vitest worker timeouts). A second failure is a real failure; file an issue, never skip a test silently.
