---
name: configure-worktree
description: "Create or reuse a branch and worktree for an Idea, Tweak, Bug or Skills ticket in every repo it changes, and record them on the Idea's Plan or the Epic, Tweak, Bug or Skills ticket. Takes an Idea, Epic, Tweak, Bug or Skills ticket ID, or a bundle's Tweak IDs or Bug IDs."
---

# configure-worktree

## Purpose

You give an Idea, Tweak, Bug or Skills ticket a branch and worktree, shared for a bundle, in every repo it changes, so its work stays off the base branch until the Managing Intelligence accepts it.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations and `~/.sdlc/install/workflow-worktrees.md` for worktrees. For an Epic input, also read `~/.sdlc/install/workflow-ideas.md` for Parallel Epics and SRD revisions, and for a bundle, `~/.sdlc/install/workflow-merging.md` for Bundles.

## Input

An Idea, Tweak, Bug or Skills ticket ID, any repos the caller names, and any base branch the Managing Intelligence names for each repo. Given an Epic ID instead, give that Epic its own worktrees, as `~/.sdlc/install/workflow-ideas.md`'s Parallel Epics says. Given several Tweak IDs or several Bug IDs, set up a new bundle's shared worktrees as `~/.sdlc/install/workflow-merging.md`'s Bundles rule says; then each must pass the Gate, and every step and record covers each ticket.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and `protocol:ticket.md`, for operations; `protocol:launcher.md`, for requests to the Managing Intelligence.
- **The Idea, its Plan (found by the Plan's Association) and Epics:** for the repos the work changes, from the Epics' `## Work`, and any earlier worktree record.
- **Or the Tweak, Bug or Skills ticket:** the Tweak's `## Description`, the Bug's `## Reproduction` or the Skills ticket's `## Plan`, for the repos the change is likely to touch, and any earlier `## Worktrees` record.

## Gate

Run only when the Idea and its Plan, or the Tweak, Bug or Skills ticket, are `defined` or `active`, or an Epic input is unpaused during an SRD revision, because only work ready to build needs a branch. Otherwise, stop and report which isn't. Also stop and tell the Managing Intelligence if an input's `## Worktrees` names a bundle, or, for several IDs, if any input already has worktrees, because only tickets without their own worktrees form a bundle and a bundle's record changes on every bundled ticket at once.

## Steps

1. **Create or reuse the worktrees and record them** on the Idea's Plan or the Epic, Tweak, Bug or Skills ticket input, or record `none` when the work changes no repo, as `~/.sdlc/install/workflow-worktrees.md`'s Worktrees rule says, scope-file check first.

   If outstanding setup needs git metadata writes you cannot make, report setup as pending and give the Managing Intelligence the exact commands still needed (`git -C`, absolute paths; `git fetch` only when the base needs refreshing) in your final message, then end your turn, so it receives the request. Resume when it reports execution; verify the worktree, branch and base before recording them, so the record matches.

## Child Agents

None: you prepare the worktrees yourself.

## Writes

- **The Idea's Plan, or the Epic, Tweak, Bug or Skills ticket input:** its `## Worktrees` record.
- **The Idea, Tweak, Bug or Skills ticket:** each scope-file check's result under `## Progress`.
- **Repos:** the ticket's branches and worktrees.

## Retrospective notes

While you work, note in your ticket's retrospective notes file, with evidence, your answers to these questions:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

While setup awaits verification, report it as pending, because the next skill needs verified worktrees. Otherwise, report each ticket's ID and worktree paths, or `none`, and suggest the skill that needs them next: write-epic for a new Plan's first `draft` Epic or a `draft` Epic input, otherwise develop-epic for an Idea or Epic, build-tweak for Tweaks or fix-bug for Bugs, one Run for a whole bundle, or the Skills flow's build for a Skills ticket.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
