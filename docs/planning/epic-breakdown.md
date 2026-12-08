# Epic Breakdown

Work is tracked only on GitHub (Issues + Project #1); this file defines the hierarchy and the epic map. No status here. Stage names and task ids come from the frozen archive [`tracking/tracker.json`](../tracking/tracker.json) (`milestones`, `tasks`) and [analysis section 7](../00_Analisis_Dampak_Risiko.en.md).

## Hierarchy

```mermaid
flowchart TD
  E["Epic [S#] in stery-suite (stage)"] --> S["Story [S#-SUI] (suite platform work)"] --> T["Task [S#.n]"]
  E --> PE["Epic [S#] in product repo (migrated from story [S#-POS] etc.)"] --> PS["Story = FSD module"] --> PT["Task [S#.n]"]
```

| Level | ID | Rule |
|---|---|---|
| Epic | `[S0]`..`[S5]` | Fixed (6 stages). Never renumber. |
| Story (this repo) | `[S#-SUI]` | Suite platform work for the stage. Exists only where the stage has `SUI` tasks. |
| Product-repo epic | `[S#]` in SELA, POS-Stery, HRIS-Stery, stery-kit | Migrated from the suite story `[S#-<code>]`; stays a sub-issue of the suite epic (cross-repo rollup). |
| Task | `[S#.n]` | Keeps the tracker id. One PR. Next free id per stage; never reuse. |

Titles `[ID] Title`; labels and types in [github-workflow.md](../engineering/github-workflow.md). Per-product module stories (`[S2-POS-04]` style) are defined in each product repo; see their FSDs.

## Epic map

| Epic | Stage name (tracker) | Gate (exit) | Contributing repos (tracker tasks) | Suite story |
|---|---|---|---|---|
| `[S0]` | Documents + SELA closed-beta closure | SELA gate (5 checks) | SELA (5), suite (1) | none: only task `[S0.6]` is `SUI` and it is Completed in the archive |
| `[S1]` | stery-kit extraction + platform IAM/ENT | `kit` used by SELA, behavior preserved; `stery.platform.v1` available | stery-kit (1), SELA (1), suite (3) | `[S1-SUI]` |
| `[S2]` | POS alignment | POS gate (8 checks) | POS-Stery (21) | none (all tasks `POS`) |
| `[S3]` | HRIS alignment | HRIS gate (7 checks) | HRIS-Stery (19) | none (all tasks `HRS`) |
| `[S4]` | Suite-mode adapters + billing + console | Org created, package chosen, SSO, entitlement enforced in each product | suite (6), SELA (1), POS (1), HRIS (1) | `[S4-SUI]` |
| `[S5]` | Cross-product integrations + new-product onboarding | INT-1..INT-3 and Product Contract on one trial product | suite (4) | `[S5-SUI]` |

Counts are task counts in the archive at migration time (64 tasks), not live status. `[S0]`, `[S2]`, `[S3]` have no suite story because the archive has no `SUI` task needing one beyond what is noted; add `[S#-SUI]` only when the first suite task for that stage is created.

## Suite-platform tasks (from the archive)

| Task | Title | Module (FSD 4.0x) |
|---|---|---|
| `[S0.6]` | BRD, PRD and FSD set written for the suite | n/a |
| `[S1.3]` | Platform IAM (identity, org, session, RBAC) | 01 IAM |
| `[S1.4]` | Platform ENT (catalogue, entitlements, signed snapshot) | 02 ENT |
| `[S1.5]` | Proto contract `stery.platform.v1` | contracts |
| `[S4.4]` | Platform BIL: billing, checkout, webhook, activation | 03 BIL |
| `[S4.5]` | Platform NTF: notification hub | 04 NTF |
| `[S4.6]` | Platform AUD: audit sink and reader | 05 AUD |
| `[S4.7]` | Platform ADM: admin console | 06 ADM |
| `[S4.8]` | Platform INT: integration links and delivery | 07 INT |
| `[S4.9]` | Suite deployment profile and conformance | 08 DEP |
| `[S5.1]` | INT-1 HRS to POS staff link | 07 INT |
| `[S5.2]` | INT-2 HRS gathering creates a SELA event | 07 INT |
| `[S5.3]` | INT-3 POS store event creates a SELA event | 07 INT |
| `[S5.4]` | Product Contract trial with one new product | 08 DEP |

Product-side tasks (`[S1.1]` kit, `[S1.2]` SELA adopts kit, `[S2.*]`, `[S3.*]`, `[S4.1-S4.3]` adapters, `[S0.1-S0.5]` SELA gates) are listed in the product repos' issues.

## Adding an epic

Stages are fixed by the analysis. A new stage requires an analysis update first, then the next free `[S6]`. A new product repo joins as a product-repo epic under the existing stage epics.

## Definition of Done

Level checklists: [github-workflow.md](../engineering/github-workflow.md#definition-of-done). Requirement coverage (FR to task) is generated later into `traceability.md` from the archive.
