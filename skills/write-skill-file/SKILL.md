---
name: write-skill-file
description: "Write the new or changed skill a Skills ticket's markdown ticket describes, following skill-writing, and commit it on the Skills ticket's branch. Takes a markdown ticket ID."
---

# write-skill-file

## Purpose

You write the skill text one markdown ticket describes and commit it on its Skills ticket's branch.

## Loading SDLC

Read `~/.sdlc/install/workflow.md` first, for shared rules, settings and file locations, `~/.sdlc/install/workflow-worktrees.md`, for worktrees and merges, then the `skill-writing` skill, because it is how you write.

## Input

A markdown ticket ID.

## Required Reading

- **Settings and protocols:** Project and default settings, your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and `protocol:ticket.md`, for configuration and operations.
- **Your markdown ticket:** what its piece does when finished, any repair recorded on it, and its `## Worktrees` while its own worktrees exist, for where you write.
- **Its Skills ticket:** `## Goal`, for what the User asked for, `## Plan`, for the skills that call yours and the ones it calls, and otherwise `## Worktrees`, for where you write.
- **Guidance:** `guide:engineering-best-practices.md`, for any rule it sets for such text or for every change, and `guide:build-commands.md`, for the tests that load the text.
- **The text:** the files you change, and each skill the plan shows calling yours or called by it, because their hand-offs must agree with yours.

## Gate

Run only when your ticket carries a markdown ticket's tag (`protocol:ticket.md`) and is `defined` or `active`, and your ticket's `## Worktrees` while its own worktrees exist, or else its Skills ticket's, records a worktree for the repo your ticket names, because writing starts once the plan is approved and the worktrees exist. Otherwise, change nothing and report what's missing.

## Steps

1. **Write.** Set your ticket `active`. Make the change your ticket describes, a new skill, a change to one or its removal, following `skill-writing`. Build on earlier commits when the ticket records a repair.
2. **Keep to your ticket.** When a file outside your ticket must change for your text to hold, report it and leave it, because each ticket owns its own files so writers can work at the same time, and the Managing Intelligence decides work outside your ticket.
3. **Check and commit.** Run the tests that load the text you changed, as `guide:build-commands.md` gives them, because code that loads text treats it as data. Then commit only the files you changed, as `~/.sdlc/install/workflow.md`'s Commits rule says. In worktrees of your own, then merge the Skills ticket's branches in and run those tests again, as `~/.sdlc/install/workflow-worktrees.md`'s Parallel Epics says, aborting and reporting a conflict rather than resolving it, because it touches files outside your ticket.

## Child Agents

None: you write the text yourself.

## Writes

- **Repos:** your files, committed in the worktrees you write in.
- **Your markdown ticket:** under `## Progress`, the commit, any departure from the ticket with its reason, and each file step 2 reported. Leave it `active`, because the Managing Intelligence sets it `done`.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the ticket's ID, the commit and its files, and each file step 2 reported.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
