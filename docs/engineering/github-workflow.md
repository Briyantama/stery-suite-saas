# GitHub Workflow

GitHub Issues in `Briyantama/stery-suite-saas` and user Project #1 "Stery Suite" (<https://github.com/users/Briyantama/projects/1>, shared by all five repos) are the only work tracker. Docs never carry work status. Epic map: [epic-breakdown.md](../planning/epic-breakdown.md). `docs/tracking/tracker.json` (+xlsx/csv) is a **frozen migration archive**, see [tracking/README.md](../tracking/README.md).

## 1. Hierarchy and IDs

```mermaid
flowchart TD
  E["Epic  [S4]"] --> S["Story  [S4-SUI]"] --> T["Task  [S4.4]"]
  E --> PE["Product-repo epic  (other repo, e.g. POS [S4])"]
```

| Level | ID | Meaning | Issue type | Labels |
|---|---|---|---|---|
| Epic | `[S0]`..`[S5]` | Stage from [analysis section 7](../00_Analisis_Dampak_Risiko.en.md) | `Feature` | `type:epic`, `stage:S#` |
| Story | `[S#-SUI]` | Suite platform work in this repo for that stage | `Feature` | `type:story`, `stage:S#`, `product:SUI` |
| Task | `[S#.n]` | One PR-sized unit; keeps its tracker id (e.g. `[S1.2]`) | `Task` | `type:task`, `stage:S#`, `product:<code>`, optional `status:*` |
| Bug | free | Defect found after merge | `Bug` | link to the affected story |

- Product codes: `SEL` SELA, `POS` POS-Stery, `HRS` HRIS-Stery, `KIT` stery-kit, `SUI` suite platform.
- Stories `[S2-POS]` etc. were **migrated into each product repo as that repo's epic**. They stay sub-issues of the suite epic (cross-repo rollup). Inside a product repo: Epic `[S#]`, Story = FSD module, Task = `[S#.n]`.
- Hierarchy uses native sub-issues. Dependencies use "blocked by", not prose.
- IDs are never reused or renumbered. Titles are `[ID] Title`.

## 2. Labels and Project fields

| Label | Meaning |
|---|---|
| `type:epic` / `type:story` / `type:task` | Level (needed because Epic and Story share type `Feature`) |
| `stage:S0`..`stage:S5` | Stage |
| `product:SEL\|POS\|HRS\|KIT\|SUI` | Owning product |
| `status:in-progress` | Mirrors Project `In Progress` |
| `status:pending-verification` | Implemented, a stated check is open; issue stays open |

| Project `Status` | Meaning |
|---|---|
| `Todo` | Not started |
| `In Progress` | Branch or draft PR exists |
| `Done` | Issue closed (DoD met) |

`Pending Verification` is not a Project value: use label `status:pending-verification` and keep the issue open.

## Definition of Done

### Epic
- [ ] All child stories and product-repo epics are Done
- [ ] The stage exit gate in [implementation-roadmap.md](../planning/implementation-roadmap.md) holds, evidence linked in the issue
- [ ] FSD status columns and ADRs affected by the stage are updated
- [ ] No open `Pending Verification` task left without a recorded outcome

### Story
- [ ] All child tasks are Done
- [ ] Story acceptance criteria verified by the proof each names (test, command, document)
- [ ] `standalone` mode still passes without the platform (FR-SUI-08.16) for every touched product
- [ ] Follow-up work filed as new issues, not left as TODOs in code

### Task
- [ ] One reviewed PR with `Closes #N`
- [ ] Tests added or updated; the repo's gate is green ([testing-strategy.md](testing-strategy.md))
- [ ] Acceptance criteria met with the named proof
- [ ] No secrets in code, logs, fixtures ([security-standards.md](security-standards.md))
- [ ] `ponytail:` comment on deliberate ceilings
- [ ] FSD/ADR updated if behavior, contract or schema changed
- [ ] GREEN commit hash (in the product's own repo) or `n/a (reason)` recorded in the issue; suite-level `SUI` tasks use `n/a (reason)`

## 3. Branches, commits, PRs

- **Branch:** `<type>/<issue>-<slug>`, e.g. `docs/57-suite-engineering-docs`. Types: `feat fix docs refactor test chore perf build ci`.
- **Commits:** Conventional Commits, imperative subject. Put FR ids in the body so `git log --grep "FR-POS-04"` works.
- **PRs:** one task = one PR, body `Closes #N`, template in [.github/pull_request_template.md](../../.github/pull_request_template.md).
- **Gitlink bumps:** a child repo change merges in the child first; then the parent bumps the pointer in a separate `chore:` commit.

## 4. Adding new work without duplicates

1. Search issues in all states: `is:issue "[S4" in:title`.
2. Find the owning stage in [epic-breakdown.md](../planning/epic-breakdown.md); add a task to the story, or a story to the epic.
3. Take the **next free ID** in that stage (`[S4.10]` after `[S4.9]`); never reuse a closed id.
4. Create with title `[ID] Title`, type and labels from §1, parent sub-issue, blocked-by links, Project #1 `Status=Todo`.
5. Body sections in order: Summary, Scope, Expected outcome, Requirements (FR ids), Acceptance criteria, Definition of Done, Dependencies ([task template](../../.github/ISSUE_TEMPLATE/task.md)).
6. Requirement change: edit the FSD first (the FSD tables are the requirement source), then add or amend issues.

## Provenance

| Script | Role |
|---|---|
| `scripts/tracker_to_issues.py` | One-shot, idempotent migration of `tracker.json` into issues (epic = stage, story = stage x product, task = tracker task; Completed closes; changelog becomes comments). `--dry-run`, `--project N`. |
| `scripts/split_issues_per_repo.py` | Transfers issues to product repos: story becomes that repo's epic, FSD module becomes story, SELA gets its own backlog from `SELA/docs/tracking/tracker.json`. `--dry-run`, `--project 1`. Run after the first script. |
| `scripts/build_tracker.py` | Legacy: builds xlsx/csv from `tracker.json`. Frozen with the archive. |

Both migration scripts match issues by title and are re-run safe.
