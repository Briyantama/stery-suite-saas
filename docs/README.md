# Stery Suite documentation

`stery-suite` is the parent repo (remote `Briyantama/stery-suite-saas`). It groups HRIS-Stery, POS-Stery, SELA and stery-kit as sibling directories (gitlinks, no `.gitmodules`) and holds the suite-level specs, the platform design (IAM, ENT, BIL, NTF, AUD, ADM, INT, DEP) and the stage roadmap S0-S5.

**Tracker:** GitHub Issues in this repo plus user Project #1 "Stery Suite" (<https://github.com/users/Briyantama/projects/1>, shared by all five repos). Docs never carry work status. [`tracking/tracker.json`](tracking/tracker.json) is a frozen migration archive ([note](tracking/README.md)).

## Reading order

1. [BRD](BRD_Stery_Suite.en.md), then [PRD](PRD_Stery_Suite.en.md): why and for whom.
2. [Impact and risk analysis](00_Analisis_Dampak_Risiko.en.md): evidence, risks, stages S0-S5, open decisions.
3. [System architecture](architecture/system-architecture.md), [tech stack](architecture/tech-stack.md), [ADR index](architecture/adr/README.md).
4. [FSD](FSD_Stery_Suite.en.md): normative platform spec (the detail behind everything below).
5. [GitHub workflow](engineering/github-workflow.md), then the other `engineering/` docs.
6. [Roadmap](planning/implementation-roadmap.md), [epic breakdown](planning/epic-breakdown.md), [dependencies](planning/dependencies.md), [risk register](planning/risk-register.md).

## Index

### Existing specs (kept in place; `scripts/build_tracker.py` parses these paths)

| Doc | Purpose |
|---|---|
| [BRD_Stery_Suite.en.md](BRD_Stery_Suite.en.md) / [.id](BRD_Stery_Suite.id.md) | Business requirements, decision log D-SUI-01..12 (section 9.1). |
| [PRD_Stery_Suite.en.md](PRD_Stery_Suite.en.md) / [.id](PRD_Stery_Suite.id.md) | Product requirements, NFR-SUI-01..16. |
| [FSD_Stery_Suite.en.md](FSD_Stery_Suite.en.md) / [.id](FSD_Stery_Suite.id.md) | Functional/technical spec: STACK-SPEC, modules, ports, gRPC, data model, outbox. |
| [00_Analisis_Dampak_Risiko.en.md](00_Analisis_Dampak_Risiko.en.md) / [.id](00_Analisis_Dampak_Risiko.id.md) | Impact and risk analysis; RISK-SUI-01..15; gates S0-S5; open decisions OQ-1..10. |
| [aidlc/](aidlc/AIDLC_Progress_Stery_Suite.en.md) | AI-DLC progress and [runbook](aidlc/AIDLC_Runbook_Stery_Suite.en.md) (EN + ID). |
| [tracking/](tracking/README.md) | Frozen tracker archive (`tracker.json`, xlsx, csv) and its rules. |

### Engineering

| Doc | Purpose |
|---|---|
| [engineering/github-workflow.md](engineering/github-workflow.md) | Issue hierarchy, labels, Status flow, Definition of Done, branch/commit/PR, provenance. |
| [engineering/coding-standards.md](engineering/coding-standards.md) | Suite-wide Go/Svelte/Python conventions and review checklist. |
| [engineering/testing-strategy.md](engineering/testing-strategy.md) | Gates per repo, cross-product and conformance tests. |
| [engineering/security-standards.md](engineering/security-standards.md) | Sessions, service tokens, RLS, PII, secrets, UU PDP. |
| [engineering/api-standards.md](engineering/api-standards.md) | REST envelope, gRPC contracts, event envelope. |
| [engineering/database-standards.md](engineering/database-standards.md) | Database per product, RLS, outbox, migrations. |
| [engineering/design-patterns.md](engineering/design-patterns.md) | Ports/adapters, outbox, snapshot, rejected patterns. |
| [engineering/scalability-and-maintainability.md](engineering/scalability-and-maintainability.md) | Modularity, kit versioning, ceilings, debt policy. |

### Architecture

| Doc | Purpose |
|---|---|
| [architecture/system-architecture.md](architecture/system-architecture.md) | Composition model, modules, flows, deployment profile. |
| [architecture/tech-stack.md](architecture/tech-stack.md) | Pinned versions per repo and the STACK-SPEC pointer. |
| [architecture/adr/README.md](architecture/adr/README.md) | ADR index: backfilled D-SUI-01..12 plus product ADRs (linked, not copied). |

### Planning

| Doc | Purpose |
|---|---|
| [planning/epic-breakdown.md](planning/epic-breakdown.md) | Epics S0-S5, ID rules, contributing repos. |
| [planning/implementation-roadmap.md](planning/implementation-roadmap.md) | Stages with entry/exit gates. |
| [planning/dependencies.md](planning/dependencies.md) | Stage and repo dependency graphs. |
| [planning/risk-register.md](planning/risk-register.md) | RISK-SUI-01..15 mapped to stages; open decisions. |

`planning/traceability.md` is generated later from `tracker.json`; not written by hand.

## Not produced

| Surface | Reason |
|---|---|
| `docs/design/` (design system, UI guidelines) | The parent has no UI; the console UI is future (`apps/web`, FSD 10). Design tokens live in `stery-kit/web/docs/design-system.md`. |
| Parent `Makefile`, CI workflows | None exist; the parent's only code is `scripts/build_tracker.py`. See [testing-strategy](engineering/testing-strategy.md). |

## Per-repo docs

[SELA](../SELA/docs), [POS-Stery](../POS-Stery/docs/README.md), [HRIS-Stery](../HRIS-Stery/docs), [stery-kit](../stery-kit/README.md). Child repos are separate nested repos; their docs stay authoritative for product detail.
