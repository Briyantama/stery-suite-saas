# Dependencies

An arrow `A --> B` means B depends on A. Stage order is D-SUI-12; task edges come from the archive (`tracker.json`) and FSD module dependencies (2.2). On GitHub they are "blocked by" links.

## Stage dependency

```mermaid
flowchart LR
  S0 --> S1 --> S2 --> S3 --> S4 --> S5
```

Sequential by decision (one alignment at a time, RISK-SUI-08). S2 and S3 only need S1 technically (kit + proto), but run one at a time because of team size.

## Repo dependency

```mermaid
flowchart TD
  KIT[stery-kit] --> SEL[SELA]
  KIT --> POS[POS-Stery]
  KIT --> HRS[HRIS-Stery]
  KIT --> PLAT[stery-suite platform]
  PLAT -. suite mode only .-> SEL
  PLAT -. suite mode only .-> POS
  PLAT -. suite mode only .-> HRS
```

- Solid: code dependency (local `replace`/`file:` path to the sibling kit; CI checks the kit out as a sibling).
- Dotted: runtime, only in `suite` mode, and only after the product's gate. `standalone` has no platform dependency.
- A kit change merges in `stery-kit` first; products then bump (SELA pins a kit commit in `.github/actions/setup-sela`; HRIS/POS CI use the default branch).

## Task dependencies (suite platform)

```mermaid
flowchart TD
  S11["S1.1 kit extracted"] --> S12["S1.2 SELA adopts kit"]
  S11 --> S13["S1.3 IAM"]
  S11 --> S14["S1.4 ENT"]
  S15["S1.5 proto stery.platform.v1"] --> S13
  S15 --> S14
  S13 --> S14
  S13 & S14 --> S4x["S4.1-S4.3 product adapters"]
  S14 --> S44["S4.4 BIL"]
  S44 --> S45["S4.5 NTF"]
  S13 --> S45
  S44 & S13 --> S47["S4.7 ADM"]
  S13 & S14 --> S48["S4.8 INT"]
  S48 --> S51["S5.1-S5.3 INT-1..3"]
  S4x --> S49["S4.9 deploy + conformance"]
  S49 --> S54["S5.4 trial product"]
```

Edges follow FSD 2.2 "Depends on" (IAM: NTF; ENT: BIL events, IAM; BIL: ENT, NTF; INT: ENT, IAM) and the stage gates. Confirm each edge as a "blocked by" link when the issue is created; this graph is a planning aid, not a status.

## External dependencies

| Dependency | Needed for | Note |
|---|---|---|
| Midtrans (QRIS) | `[S0.1]`, `[S4.4]` | Only proven in sandbox (RISK-SUI-14) |
| SMTP | NTF, email OTP | `tbd` provider |
| Production hosting | Release | OQ-5 |
| Owner decisions OQ-1..10 | See [roadmap](implementation-roadmap.md) | [analysis section 8](../00_Analisis_Dampak_Risiko.en.md) |
| `gh` + Project scope token | Issue/Project administration | [github-workflow.md](../engineering/github-workflow.md#provenance) |

## Ordering rules

- Never enable a `suite` adapter before that product's stabilisation gate (FR-SUI-02.2).
- Product alignment tasks do not start while another product's alignment is open (D-SUI-12).
- A task is blocked by any task that produces a contract it consumes (proto, kit package, migration).
- Cross-repo links: a product-repo epic stays a sub-issue of the suite epic; story/task blocked-by links may cross repos.
