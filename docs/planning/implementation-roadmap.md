# Implementation Roadmap

Stages from [analysis section 7](../00_Analisis_Dampak_Risiko.en.md) and decision D-SUI-12 ([ADR 0012](../architecture/adr/0012-d-sui-12-sequence.md)). **No dates:** the repos hold no estimates ([BRD section 12](../BRD_Stery_Suite.en.md): durations `tbd`, set by the owner). Progress lives only on GitHub Project #1. Epics: [epic-breakdown.md](epic-breakdown.md).

```mermaid
flowchart LR
  S0["S0 Docs + SELA closed beta"] --> S1["S1 kit + platform IAM/ENT"] --> S2["S2 POS alignment"] --> S3["S3 HRIS alignment"] --> S4["S4 Suite-mode + billing + console"] --> S5["S5 Integrations + new product"]
```

Rules: one alignment at a time; each alignment ends at its product's stabilisation gate (RISK-SUI-08). `standalone` mode passes all product tests without the platform throughout S1-S5 (FR-SUI-08.16). No `suite` adapter is enabled before that product's gate closes (FR-SUI-02.2).

## Stages

| Stage | Content | Exit gate |
|---|---|---|
| S0 | Suite BRD/PRD/FSD set; SELA closed-beta closure | SELA: (1) Midtrans webhook proven on a public URL; (2) default retention decision recorded; (3) 20 Pending Verification tasks closed or deferred; (4) media origin separation verified; (5) `guest_cap`, `video`, `zip_full_resolution` enforcement verified |
| S1 | `kit` extraction; platform IAM and ENT | `kit` used by SELA with behavior preserved; `stery.platform.v1` proto available |
| S2 | POS alignment (one Go module, outbox, opaque session, one `apps/web`) | POS: (1) loyalty in-process after sale commit; (2) REST parity; (3) CI green with the `check.sh` pattern; (4) RLS `WITH CHECK` on every policy; (5) committed secrets rotated and purged; (6) Postgres integration tests run; (7) fake dashboard data removed; (8) PPN/receipt decision recorded |
| S3 | HRIS alignment (one Go module, REST, goose, encrypted PII) | HRIS: (1) migrations up->down->up on fresh DB in CI; (2) real login through the API; (3) employee update and org chart; (4) document presign/rollback with tests; (5) NIK/NPWP/birth_date encrypted with `kit/piicrypt`; (6) rate limits enforced; (7) secrets and binaries removed |
| S4 | Suite-mode adapters in three products, billing, console, deployment profile | An org can be created, choose a package, log in via SSO, and entitlements are enforced in each product |
| S5 | Cross-product integrations, new-product onboarding | INT-1..INT-3 (hypothesis, validate demand, OQ-9) and the Product Contract tested with one trial product |

Entry for each stage is the previous stage's gate. Gate checks map one-to-one to tasks in the archive (`[S0.1]`-`[S0.5]`, `[S2.1]`-`[S2.8]`, `[S3.1]`-`[S3.7]`).

## Critical path

`S0 gate` -> `[S1.1]` kit extracted -> `[S1.2]` SELA adopts kit -> `[S1.3]`/`[S1.4]`/`[S1.5]` platform IAM, ENT, proto -> S2 -> S3 -> S4 (`[S4.1]`-`[S4.9]`) -> S5. Billing (`[S4.4]`) also needs a real Midtrans proof from S0 gate 1 (RISK-SUI-14).

## Open owner decisions that can move a stage

| Decision | Blocks |
|---|---|
| OQ-1 prices | First sale; `prices` rows (S4 billing) |
| OQ-3 cookie parent domain | SSO flow and Caddy (S4) |
| OQ-4 grace period | Availability behavior (S1 ENT) |
| OQ-5 production hosting | Release to real users |
| OQ-8 SELA retention, POS PPN | Gates S0, S2 |
| OQ-9 customer demand for INT-1..3 | Scope of S5 |

Full list: [analysis section 8](../00_Analisis_Dampak_Risiko.en.md) and [risk-register.md](risk-register.md).
