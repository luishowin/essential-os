# Migration record: one assistant, Sam

**Date:** 2026-12-23
**Decision:** [ADR 0015](../decisions/0015-sam-is-the-one-assistant.md)
**Scope:** Essential OS project record
**Status:** Current documents and the public site updated; no assistant code changed

---

## Why

Sam and Ida were two names for one job. Sam keeps the name and gains an agent, in a
process of its own. The Ida name is archived.

## What changed in this repository

| File | Change |
|---|---|
| `docs/decisions/0015-…`, `0010`, `0007`, index | New ADR; two superseded; statuses only in the old records |
| `README.md`, `docs/README.md`, `docs/architecture.md`, `docs/vision.md`, `docs/philosophy.md` | One assistant, two processes |
| `docs/essential-os/` | Ownership table, component rows and status |
| `docs/essential-os-specification.md` | §4.5, §8 and the status table |
| `docs/ida/` | A banner on each page; text kept as it was |
| `docs/brand/`, `docs/slate/`, `docs/planning/README.md`, `docs/status.md`, `CONTRIBUTING.md` | Names and rules |
| `site/`, `prototypes/apps/help/`, `.github/ISSUE_TEMPLATE/` | The site, the Sprite guide, the Help study and the forms |

## What did not change

- Older decisions, the project log, `research/ida-history.md` and the v1.1 PDF. They are history.
- Any code, D-Bus name, package name or folder called `ida`.
- `worker/sprite-proxy.js`, which is disconnected. It still says Ida and needs this change before it is used again.

## Code to move

`sam-core` began as a copy of `ida-core`. These files are the agent's parts that Sam
lacks, counted on 2026-12-23:

| From Ida | Lines | Becomes |
|---|---|---|
| `ida-core`: `context`, `planner`, `provider`, `request`, `answer` | 1,318 | The agent's core |
| `ida-linux`: `ollama`, `answers`, `net`, `curl`, `secret` | 2,998 | Providers, the one network door, and the keyring |

`policy.rs` exists in both and has drifted. Sam's copy has an origin for model proposals
and Ida's does not, so Sam's is the one to keep.

## Remaining work

1. Bring the policy code back to one copy, in `sam-core`.
2. Add `sam-agent` to the Sam repository, read-only at first: notes, calendar, files.
3. Move the offline answer model from search to the agent.
4. Update Sam's README, `CONTRIBUTING.md`, `docs/integration-with-ida.md` and
   `docs/security-and-privacy.md`. Their "no memory, no network" rules stay true for
   search and must say so.
5. Give the agent an identity and an `allow` list in the preview's `apps.json`, and mark
   each method read, write or confirm.
6. Rename `docs/ida/`, and archive the Ida repository on GitHub, only after its code has moved.
