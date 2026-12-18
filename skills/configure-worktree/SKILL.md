---
name: configure-worktree
description: "Create or reuse a branch and worktree for an Idea, Tweak or Bug in every repo it changes, and record them on the Idea's Plan or the Epic, Tweak or Bug. Takes an Idea, Epic, Tweak or Bug ID, or a bundle's Tweak IDs or Bug IDs."
---

# configure-worktree

## Purpose

You give an Idea, Tweak or Bug a branch and worktree, shared for a bundle, in every repo it changes, so its work stays off the base branch until the Managing Intelligence accepts it.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations and `~/.sdlc/install/workflow-worktrees.md` for worktrees and merges. For an Epic input or a bundle, also read `~/.sdlc/install/workflow-flows.md` for SRD revisions and Bundles.

## Input

An Idea, Tweak or Bug ID, any repos the caller names, and any base branch the Managing Intelligence names for each repo. Given an Epic ID instead, give that Epic its own worktrees, as `~/.sdlc/install/workflow-worktrees.md`'s Parallel Epics says. Given several Tweak IDs or several Bug IDs, set up a new bundle's shared worktrees as `~/.sdlc/install/workflow-flows.md`'s Bundles rule says; then each must pass the Gate, and every step and record covers each ticket.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and `protocol:ticket.md`, for operations.
- **The Idea, its Plan (found by the Plan's Association) and Epics:** for the repos the work changes, from the Epics' `## Work`, and any earlier worktree record.
- **Or the Tweak or Bug:** the Tweak's `## Description` or the Bug's `## Reproduction`, for the repos the change is likely to touch, and any earlier `## Worktrees` record.

## Gate

Run only when the Idea and its Plan, or the Tweak or Bug, are `defined` or `active`, or an Epic input is unpaused during an SRD revision, because only work ready to build needs a branch. Otherwise, stop and report which isn't. Also stop and tell the Managing Intelligence if an input's `## Worktrees` names a bundle, or, for several IDs, if any input already has worktrees, because only tickets without their own worktrees form a bundle and a bundle's record changes on every bundled ticket at once.

## Steps

1. **Create or reuse the worktrees and record them** on the Idea's Plan or the Epic, Tweak or Bug input, or record `none` when the work changes no repo, as `~/.sdlc/install/workflow-worktrees.md`'s Worktrees rule says, scope-file check first.

## Child Agents

None: you prepare the worktrees yourself.

## Writes

- **The Idea's Plan, or the Epic, Tweak or Bug input:** its `## Worktrees` record.
- **The Idea, Tweak or Bug:** each scope-file check's result under `## Progress`.
- **Repos:** the ticket's branches and worktrees.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report each ticket's ID and worktree paths, or `none`, and suggest the skill that needs them next: write-epic for a new Plan's first `draft` Epic or a `draft` Epic input, develop-epic for another Epic input or if it sent you here, build-tweak for Tweaks or fix-bug for Bugs, one Run for a whole bundle.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
