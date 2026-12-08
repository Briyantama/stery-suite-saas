# API Standards

Suite-level conventions only. Source: FSD [6.1-6.5](../FSD_Stery_Suite.en.md) and 2.4.3, 2.5.2. Per-product routes and messages: `SELA/docs/FSD_Sela.md`, `POS-Stery/docs/FSD_POS.en.md`, `HRIS-Stery/docs/FSD_HRIS.en.md`. The platform routes are a target; none exist yet except the SELA `GET /healthz` pattern (FSD 6.2).

## REST

| Rule | Detail |
|---|---|
| Base | `/api/v1` on `net/http` `ServeMux`, `METHOD /path` patterns |
| Envelope | `{success, data, error}`; `error` = `{code, message}`; shared via `httpx` (`stery-kit/go/httpx`) |
| Auth | Cookie `stery_session` (opaque); every user route guarded by `RequirePermission(<code>)` |
| Public routes | Only login, OTP verify, invitation accept, webhook, `healthz` |
| CSRF | Same origin as web, no CORS; mutating calls check `Origin` (FR-SUI-SEC.9) |
| IDs | UUIDv7 (`uuidv7()` in PG 18) |
| Pagination | Cursor pagination on list reads; max page size 100 (`[INFERENCE]` in FSD) |
| Time | UTC `timestamptz`; WIB display on the client |
| Errors | Stable `snake_case` codes (table below) |

```json
{ "success": false, "data": null, "error": { "code": "forbidden", "message": "Akses ditolak" } }
```

### Error mapping (FSD 6.5)

| Condition | HTTP | Code |
|---|---|---|
| No session | 401 | `unauthorized` |
| No permission | 403 | `forbidden` |
| Feature not entitled | 403 | `entitlement_required` |
| Dimension limit exceeded | 409 | `limit_exceeded` |
| Not found or other org (RLS masks existence) | 404 | `not_found` |
| Too frequent | 429 | `rate_limited` (+ `Retry-After`) |
| Payment provider not configured | 503 | `payment_unavailable` |
| Invalid webhook | 401 | `invalid_signature` (no key details) |

## gRPC

| Rule | Detail |
|---|---|
| Packages | `stery.platform.v1`, `stery.product.v1` in `api/proto/v1` (target repo structure, FSD 2.6.1) |
| Tooling | `buf`, committed `gen/go`, `scripts/proto-gen.sh --check` in CI (SELA pattern) |
| Security | Deny-by-default interceptor, service HMAC token, no public methods (FR-SUI-01.13) |
| Compatibility | `buf breaking` in CI (`Proposed`; FSD marks it `[INFERENCE]`) |
| Request id | `x-request-id` propagated across calls (FR-SUI-08.15) |

| Service | Methods | Caller |
|---|---|---|
| `stery.platform.v1.SessionService` | `Introspect`, `SetAttribute`, `Revoke` | Product |
| `stery.platform.v1.EntitlementService` | `Check`, `GetSnapshot`, `ReportUsage` | Product |
| `stery.platform.v1.IntegrationService` | `Publish` | Product |
| `stery.platform.v1.NotificationService` | `Send` | Product |
| `stery.platform.v1.AuditService` | `Record` (batch, idempotent per `event_id`) | Product |
| `stery.platform.v1.LinkService` | `Confirm`, `GetStatus` | Product |
| `stery.product.v1.DeliveryService` | `Deliver` | Platform |

## Event envelope (D-SUI-06)

`{event_id (UUIDv7), event_type, org_id, store_id?, actor_id, occurred_at, schema_version, payload}`

- At-least-once; consumers idempotent via `processed_events (consumer, event_id)`.
- `event_type` names are product-owned and routed by exact string; control events: `platform.tenant.provision_requested`, `platform.link.finalized`, `platform.entitlement.changed`.
- Payloads carry identifiers, never NIK/NPWP/birth date/transaction data (FR-SUI-SEC.11).
- Envelope and manifest are versioned (`schema_version`, FR-SUI-07.12); additive changes only within a version (`Proposed`).

## Definition of Done (contract change)

- [ ] FSD section 6 updated in the same PR
- [ ] Proto regenerated; `scripts/proto-gen.sh --check` clean
- [ ] Contract test (`kit/contract`) passes for both adapters of the affected port
- [ ] Every product consuming the contract is listed in the PR and has a linked issue
- [ ] New error code added to the mapping table
