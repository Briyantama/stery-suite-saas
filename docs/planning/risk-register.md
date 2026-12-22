# Risk Register and Open Questions

No status here; decisions go to ADRs ([index](../architecture/adr/README.md)) and issues. Source: [analysis section 4](../00_Analisis_Dampak_Risiko.en.md) (definitions, evidence paths, triggers) and section 8; likelihood/impact (H/M/L) are the analysis's own `[INFERENCE]` ratings. Stage column = where the mitigation lands ([roadmap](implementation-roadmap.md)).

## Risks

| ID | Risk | P | I | Mitigation | Stage |
|---|---|---|---|---|---|
| RISK-SUI-01 | No shared tenancy/identity/entitlement/billing foundation | H | H | Build the platform; products delegate through ports | S1, S4 |
| RISK-SUI-02 | SELA has no tenant concept; org model may break the host model | H | M | Only nullable `hosts.org_id`, `hosts.external_subject`; no RLS | S4 |
| RISK-SUI-03 | HRIS/POS alignment is an infrastructure rewrite | H | H | Keep domain/application; phased S2 then S3 with gates | S2, S3 |
| RISK-SUI-04 | RLS regression moving to the tenant helper | M | H | `ENABLE`+`FORCE`, `USING`+`WITH CHECK`, NOBYPASSRLS, cross-tenant tests per module | S2, S3, S1 |
| RISK-SUI-05 | HRIS/POS web SSR to static SPA | M | M | One `apps/web` per product; POS route groups | S2, S3 |
| RISK-SUI-06 | NATS to Postgres outbox semantics change | M | M | `SKIP LOCKED`, idempotent consumers, at-least-once | S2, S3 |
| RISK-SUI-07 | Blast radius and UU PDP (SELA uploads vs HRIS NIK/NPWP) | M | H | DB, role, bucket, key per product; `piicrypt`; legal review | S3, S4 |
| RISK-SUI-08 | Small team: too much WIP | H | H | One alignment at a time | all |
| RISK-SUI-09 | Status documents drift from code | H | M | Truth = code; evidence column mandatory; FSD 11.3 | all |
| RISK-SUI-10 | Prices not set | H | M | Owner decision OQ-1; docs use `tbd` | S4 |
| RISK-SUI-11 | Platform is a single point of failure for suite mode | M | H | Signed snapshot + grace; 30 s cache; standalone independent | S1, S4 |
| RISK-SUI-12 | Secrets and binaries committed | H | H | Rotate and purge POS secrets; remove HRIS binaries | S2, S3 |
| RISK-SUI-13 | `:latest` images, dev-machine hosting | H | M | Pin tags/digests; choose hosting (OQ-5) | S4 |
| RISK-SUI-14 | Midtrans only proven in sandbox | H | H | S0 gate 1 | S0 |
| RISK-SUI-15 | Observability gap vs HRIS/POS OTel | M | M | Optional kit module (OQ-2) | S4 |

Process risks (Proposed, not in the analysis):

| ID | Risk | Mitigation |
|---|---|---|
| PROC-01 | Issue types `Epic`/`Story` unavailable | Use `Feature` plus `type:*` labels (already the model) |
| PROC-02 | Gitlinks without `.gitmodules`: a fresh clone has empty child dirs | Owner decision pending (add `.gitmodules` or vendor); runbook item C9 |
| PROC-03 | Kit pin drift (SELA pins a commit, HRIS/POS track default branch) | Pin in CI before a breaking kit change |

## Open owner decisions

| ID | Question | Default used | Needed by |
|---|---|---|---|
| OQ-1 | Prices, cycle, trial, bundle discounts | `tbd` | S4 |
| OQ-2 | OTel/Prometheus in baseline or optional | `slog` + `/healthz` | S4 |
| OQ-3 | `stery_session` cookie parent domain | `tbd` | S4 |
| OQ-4 | Entitlement grace period | 24 h, `tbd` | S1 |
| OQ-5 | Production hosting | `tbd` | before release |
| OQ-6 | Bundle rules, proration | `tbd` | S4 |
| OQ-7 | Go module owner handle for new repos | `Briyantama` | S1 |
| OQ-8 | SELA retention (K-2), POS PPN/receipt | SELA retention decided 7/30/365/730 days (A8, `SELA/docs/verification/owner-decisions.md`); POS PPN decided: per-merchant setting, price inclusive or exclusive of PPN, shown on receipt (2026-12-09); rate and rounding `tbd` (accountant) | S0, S2 |
| OQ-9 | Are INT-1..3 actually requested | hypothesis | S5 |
| OQ-10 | Target customer segment | `tbd` | BRD/PRD |
| OQ-F1..F10 | FSD-specific (session TTL, `kit/port` location, kit tag scheme, password policy, Provider extraction, PPN on invoices, audit retention vs erasure, gRPC TLS, RLS system tables, link cancel) | See [FSD 12.3](../FSD_Stery_Suite.en.md) | S1-S4 |

A resolved question becomes an ADR; a resolved risk is closed in its issue, never deleted here.
