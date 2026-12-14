---
name: git-scope
description: Keep Git changes and pull requests scoped to the requested task. Use when preparing a branch or worktree, reviewing what will be committed, opening or merging a pull request, or syncing after a merge.
---

# Git Scope

## Establish the change boundary

- Identify the repository root, current branch, linked worktrees, dirty files, upstream, and intended base. Fetch the relevant remote refs when publishing, checking mergeability, or syncing. Record the base SHA and any pre-existing changes before editing.
- Match actions to the request. A request to implement a feature can follow the repository's existing branch and pull request practice. A request for the next outcome calls for a recommendation. Merge or publish only when the applicable user authorization and repository workflow cover that action.
- Reuse a clean, suitable checkout. Use a topic branch or an isolated worktree when existing edits or another task need the current checkout. In Codex Desktop, follow the host worktree placement and attachment instructions.
- Give parallel contributors distinct file ownership. Review their combined diff before staging. Keep private evidence, generated outputs and unrelated edits out of the PR.

## Review and verify what will ship

- Review unstaged and staged changes separately. Stage named paths or hunks, then inspect `git diff --cached --name-status`, `git diff --cached` and `git diff --cached --check`. Compare every path to a requested deliverable.
- Before opening a PR, review `git diff <base>...HEAD` and the commit list since the base. This catches inherited changes that a clean working tree misses. Run the repository's required verification on the committed candidate and tie the results to its SHA. Recheck the published PR head and required checks on that revision.
- For an authorized conditional merge, confirm the PR base, mergeability, exact checked head and passing required checks. Use an expected head SHA when the merge API supports it. Fetch and fast-forward the target branch, then compare local HEAD with the remote target and the expected merge result. Preserve existing work if a fast-forward is unavailable.
- In the handoff, state the branch or PR, verified SHA, what the diff covers, and any pending checks or unrelated changes left in the checkout.
