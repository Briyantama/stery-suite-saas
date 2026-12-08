## Summary

<!-- One or two sentences: what and why. -->

## What changed

-

## How verified

<!-- Exact commands and results; CI run links. Screenshots for UI changes. -->

## Checks

Parent repo has no CI. Run what applies (see `docs/engineering/testing-strategy.md`):

- [ ] `python -m pytest -q scripts/test_build_tracker.py` (if `scripts/` changed)
- [ ] Docs: every relative link resolves; mermaid blocks render
- [ ] Gitlink bump: the child change is already merged in the child repo

## Definition of Done

- [ ] Reviewed PR that references the issue
- [ ] Tests added or updated where code changed
- [ ] Acceptance criteria met, with the named proof included
- [ ] No secrets in code, logs or fixtures
- [ ] Deliberate ceilings marked with a `ponytail:` comment, and an issue if an upgrade is needed
- [ ] FSD/ADR updated if behavior, contract or schema changed
- [ ] GREEN commit hash (product repo) or `n/a (reason)` recorded in the issue

Closes #
