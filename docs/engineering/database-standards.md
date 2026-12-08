# Database Standards

Suite-level conventions only. Source: FSD [2.4.4, 2.5.3, 2.5.4, 5.1-5.6](../FSD_Stery_Suite.en.md); decisions D-SUI-07, D-SUI-08. Product schemas live in the product FSDs.

## Topology (D-SUI-07)

| Item | Rule |
|---|---|
| Server | One PostgreSQL 18 server per profile (CI pin `postgres:18.6`) |
| Databases | `stery_platform`, `hris`, `pos`, `sela`; one app role per database; one separate migration role per database (name `tbd`) |
| Cross-product | No cross-database FK; references are UUID + `external_ref` columns |
| Dragonfly | One instance per product (6379 SELA, 6380 platform, 6381 HRIS, 6382 POS) |
| Object storage | One RustFS, one bucket and access key per product |

## Access and migrations

| Rule | Source |
|---|---|
| pgx/v5 raw SQL, no ORM, no sqlc | STACK-SPEC 5 |
| Goose, embedded, `cmd/migrate up\|down`, numbered `0001...` per product | STACK-SPEC 5, FSD 5.5 |
| Every migration passes up -> down -> up on a fresh DB in CI | FSD 5.5, FR-SUI-08.14 |
| Link columns are nullable and additive so `standalone` is unchanged | FSD 5.4 |
| `testdb.NewMigrated` (template cloning) for tests | STACK-SPEC 5 |
| Migration runner takes the product's `embed.FS`; products never share migrations | FSD 2.6.2, `stery-kit/go/migrate` |

## Tenancy and RLS (D-SUI-08)

Mandatory for HRS, POS and the platform; SELA does not use RLS and only adds nullable `hosts.org_id`, `hosts.external_subject`.

```sql
ALTER TABLE t ENABLE ROW LEVEL SECURITY;
ALTER TABLE t FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON t
  USING      (org_id = current_setting('app.tenant_id', true)::uuid)
  WITH CHECK (org_id = current_setting('app.tenant_id', true)::uuid);
```

- GUC set per transaction (`set_config(..., true)`) by the tenant helper; POS adds `app.store_id`. Missing GUC means zero rows (fail-closed).
- App role is NOBYPASSRLS; the migration role owns the tables.
- Catalogue tables (`products`, `features`, `skus`, `sku_items`, `prices`, RBAC) are global, no RLS, operator-write only.
- System tables (`outbox`, `deliveries`, `notifications`, `processed_events`) have no RLS because workers cross orgs (`[INFERENCE]` in FSD 5.2).
- Cross-tenant test is mandatory for every table with `org_id` ([testing-strategy.md](testing-strategy.md)).
- Index `(org_id, ...)` on all RLS tables.

## Outbox (kit, same in every product)

| Table | Key | Notes |
|---|---|---|
| `outbox` | `event_id uuid` (`uuidv7()`) | `kind` in `integration, notification, audit`; `status` in `pending, sent, failed, dead`; partial index on `next_attempt_at` where `pending` |
| `processed_events` | `(consumer, event_id)` | Idempotent consumer |

Claim with `FOR UPDATE SKIP LOCKED` and a `next_attempt_at` lease; write the row in the same transaction as the data change. Max attempts and backoff are `tbd` (SELA reference: doubling backoff up to 5 attempts). Dead rows are retried manually (FR-SUI-07.11).

## Platform data model

Tables, keys, RLS and PII class per table: FSD [2.4.4](../FSD_Stery_Suite.en.md). PII class T (encrypted with `piicrypt` + HMAC blind index): `users.email`, `invitations.email`, `notifications.payload`. Never replicate NIK, NPWP, birth date or POS transactions to the platform.

## Definition of Done (schema change)

- [ ] Goose migration with a working `down`; up -> down -> up passes
- [ ] RLS policy with `USING` and `WITH CHECK`, plus cross-tenant test, for new `org_id` tables
- [ ] PII columns encrypted and classified in FSD 5.6
- [ ] Index plan for the new queries (`EXPLAIN` in the PR for hot paths, `Proposed`)
- [ ] FSD 5.x updated in the same PR
