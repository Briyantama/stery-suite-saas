---
name: Task
about: One PR-sized unit, [S#.n]
title: "[S#.n] Title"
labels: ["type:task"]
type: Task
---

<!-- Search all states first. Next free id in the stage; never reuse. Labels: stage:S#, product:<SEL|POS|HRS|KIT|SUI>. Parent = story or epic. -->

## Summary

## Scope

## Expected outcome

## Requirements

<!-- FR ids, e.g. FR-SUI-08.6 -->

## Acceptance criteria

- [ ]

## Definition of Done

- [ ] One reviewed PR with `Closes #N`
- [ ] Tests added or updated; the repo gate is green
- [ ] Acceptance criteria met with the named proof
- [ ] No secrets in code, logs or fixtures
- [ ] `ponytail:` comment on deliberate ceilings
- [ ] FSD/ADR updated if behavior, contract or schema changed
- [ ] GREEN commit hash (product repo) or `n/a (reason)` recorded here

## Dependencies

<!-- "blocked by" links; list the contract (proto, kit package, migration) consumed. -->
