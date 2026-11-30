---
name: mergeable
description: "Get a blocked branch to mergeable, doing the work rather than offering: resolve merge conflicts, diagnose and fix red CI, respond to unaddressed PR feedback. On the default branch it sweeps every blocked branch you own. Triggers: 'the PR is red', 'CI is failing', 'conflicts', 'resolve failing tests', 'address the review comments', 'unstick my PRs', 'merge every branch', 'merge all', 'land everything'. A merge of many branches resolves each one through this skill's conflict procedure, build included, never a hand-written brief."
---

# Mergeable

Control words (`go`, `park`, `dispatch`, `implement`, `verify` …) are defined in
[`../CONTEXT.md`](../CONTEXT.md).

**Something is standing between this branch and a merge. Remove it.**

Four things block a branch: the local checkout isn't at the branch head (checked every run), the branch **conflicts** with its base, its **checks are red**, or it carries **reviewer feedback nobody has answered**. Each fires only if actually true.

**Start the worker through [`delegate`](../delegate/SKILL.md)**, never as an in-session Agent subagent, which dies when this session restarts. **Brief the worker with:** the repo root, the branch, the PR (if any), and whether the branch is mine — the diagnosis-and-repair procedure itself now lives in [`agents/mergeable-worker.md`](../../agents/mergeable-worker.md) (the `~/.claude` repo), sourced from [`WORKER-PROMPT.md`](WORKER-PROMPT.md) here.

**Pushing the fix** to the user's own PR branch needs no `go` once nothing is red; a reply or re-request still waits for `go`. Re-read the PR's state right before the push and before writing the slate; a merged or closed PR gets no push and no reply — report its merge commit and offer the unmerged commits as a new PR.

**Presenting what it returns:** one line per gate that actually fired, then one slate — every outward action (push, reply, re-request) as numbered rows with your pick, closed with the slate hatch from [`../CHAT-FORMAT.md`](../CHAT-FORMAT.md) §Hatch. Never split push from the reply/re-request it enables into separate rows — except on my own branch, where the push is never a row: invoking `mergeable` is the decision to unblock it, so push the repair without asking once nothing is red, then offer `reply + re-request` as row 1 if a reviewer is owed one. A "not ready" signal on the PR is one line in the report, never a reason to hold the push. The slate carries every step left between the branch and a merge in one go — the reply and re-request, and a fix for each still-open review point — never just the next one.

On the default branch, this is a sweep across every blocked branch you own, not a single-target run. Load [`SWEEP.md`](SWEEP.md) and follow it instead of the steps above: one full session per branch, not subagents.
