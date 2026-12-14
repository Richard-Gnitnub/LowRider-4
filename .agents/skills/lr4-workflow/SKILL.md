---
name: lr4-workflow
description: Recover or hand off LowRider 4 work, align PyCharm and Git, and write controlled engineering records. Use when starting or resuming a task or changing a canonical document.
---

# Project workflow

1. Read [AGENTS.md](../../../AGENTS.md) and the relevant part of [PROJECT_STATE.md](../../../PROJECT_STATE.md). Identify the current owner decision, affected requirement, revision and next check. Read the record responsible for the affected subject.
2. At a resumed or unfamiliar checkout, inspect `git status`, current HEAD, upstream and `git worktree list`. Inspect stashes and untracked files when recovery or retirement is in scope. Record their owner before changing Git state. Verify any PR and required check against its live head.
3. Reconcile PyCharm's project directory, interpreter and run working directory with Git and the [development guide](../../../docs/development.md). A window label or run configuration cannot establish the branch. Treat unsaved edits and selected UI state as operator evidence where they cannot be inspected.
4. State one bounded task, the behaviour or evidence it will change, and the closest observable proof. Carry forward completed evidence only when its exact inputs, revision, check and applicable runtime still match. Keep R01 work tied to the current project scope. Record any R02 question as a development decision for the owner.
5. Write new facts in the record that owns them. Use UK English, stable requirement IDs and explicit units. For a material document change, check the candidate against the sources for missing meaning, ambiguous instructions, unsupported claims and stale links.
6. For a handoff across sessions, place a short packet outside the repository. Give the owner's objective, current Git and evidence state, exact unresolved failures, and the next action with its proof. Link to authoritative records. Omit credentials, raw logs and unnecessary personal data. The receiving session rechecks live state.
