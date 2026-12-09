# Security Standards

Source of truth: FSD [section 4.09 (FR-SUI-SEC.1-12)](../FSD_Stery_Suite.en.md) and section 8; risks in [risk-register.md](../planning/risk-register.md). Status of each FR lives in the FSD matrix and the tracker issues, not here.

## Threat model summary

| Threat | Control | Ref |
|---|---|---|
| Session hijacking | HttpOnly, Secure, SameSite=Lax cookie `stery_session`; only the HMAC stored; revocation within 30 s | FR-SUI-SEC.1-2, FR-SUI-01.7 |
| Product calls platform without rights | Deny-by-default gRPC interceptor + HMAC service token with nonce and rotation | FR-SUI-SEC.3, FR-SUI-01.13 |
| Cross-tenant data leak | RLS `ENABLE`+`FORCE`, `USING`+`WITH CHECK`, NOBYPASSRLS role, cross-tenant tests | FR-SUI-SEC.5 |
| Platform outage | 24 h signed entitlement snapshot (configurable, `tbd`), standalone independent | D-SUI-04, RISK-SUI-11 |
| Blast radius / UU PDP | Database, role, bucket, access key per product; no NIK/NPWP/birth date/POS transactions on the platform | D-SUI-07, FR-SUI-SEC.11 |
| Forged payment webhook | Signature verified, amount matched, idempotent | FR-SUI-SEC.12 |

## Rules

| Area | Rule | Ref |
|---|---|---|
| Auth | Opaque session only. No JWT, no token in `localStorage` or JSON, logs and audit never contain tokens | FR-SUI-SEC.2, D-SUI-03 |
| Service auth | Per-product secret, rotation with transition period, replay protection `svcnonce:{product}:{nonce}` | FR-SUI-SEC.3 |
| Transport | TLS mandatory across hosts or untrusted network; loopback plaintext allowed on one host and documented | FR-SUI-SEC.4 |
| CSRF | API on same origin as its web, no CORS; state-changing calls check `Origin`; Caddy headers (HSTS, `nosniff`, `X-Frame-Options`) | FR-SUI-SEC.9, FR-SUI-08.12 |
| PII | `kit/piicrypt`: AES-256-GCM, per-purpose AAD, key id on ciphertext, HMAC blind index, previous key for rotation; keys only from env | FR-SUI-SEC.6 |
| Rate limiting | Fail-closed Dragonfly limiter on OTP, login, invitations, links, webhooks; client IP only via `httpx.TrustedProxies` | FR-SUI-SEC.7 |
| Secrets | Never in repo or logs; fail-fast config; redacted printing; no binaries in repo; secret scan as a `check.sh` stage is `tbd` | FR-SUI-SEC.8 |
| Data subject rights | Copy and deletion/anonymisation of identity data; billing records retained; SELA retention period decided: 7/30/365/730 days for Gratis/Hemat/Standar/Premium (A8, `SELA/docs/verification/owner-decisions.md`), POS and HRIS retention `tbd` | FR-SUI-SEC.10 |
| Audit | Append-only `audit_logs` with DB triggers rejecting `UPDATE`/`DELETE`/`TRUNCATE` | FSD 5.2, NFR-SUI-10 |
| Uploads (products) | ClamAV scan fail-closed; presigned URLs only | STACK-SPEC 8 |
| Images | Pin tags or digests, no `:latest` | FR-SUI-08.13, RISK-SUI-13 |

## Repo hygiene

- GitGuardian (`ggshield`) is used on the repos (child commits "ignore ggshield cache"); keep `.cache_ggshield` out of git. A finding is rotated first, then purged from history (RISK-SUI-12 for POS secrets).
- Gate S2/S3 exit criteria include rotating/purging committed secrets and removing binaries ([roadmap](../planning/implementation-roadmap.md)).
- Test fixtures use `ci-only-*` placeholder passwords (see `SELA/.github/workflows/ci.yml`); never a live credential.

## Review triggers

Stop for a security review on: auth/session/RBAC, entitlement checks, webhook handling, SQL touching RLS tables, anything handling PII or keys, new outbound calls, gRPC interceptors.

## Definition of Done (security-relevant PR)

- [ ] Cross-tenant test added for any new `org_id` table
- [ ] No token, code, email or key in logs/audit
- [ ] Rate limit and fail-closed behavior tested for new public routes
- [ ] New dependency justified in the PR; versions pinned
- [ ] Error responses leak no secrets ([api-standards.md](api-standards.md) error mapping)
