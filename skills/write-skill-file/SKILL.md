---
name: write-skill-file
description: "Write the new or changed skill a Skills ticket's markdown ticket describes, following skill-writing, in the Skills ticket's worktree, and leave it uncommitted. Takes a markdown ticket ID."
---

# write-skill-file

## Purpose

You write the skill text one markdown ticket describes in its Skills ticket's worktree and leave it uncommitted.

## Loading SDLC

Read `~/.sdlc/install/workflow.md` first, for shared rules, settings and file locations, then the `skill-writing` skill, because it is how you write.

## Input

A markdown ticket ID.

## Required Reading

- **Settings and protocols:** Project and default settings, your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and `protocol:ticket.md`, for configuration and operations.
- **Your markdown ticket:** what its piece does when finished, and `## Decisions`, for any repair.
- **Its Skills ticket:** `## Goal`, for what the User asked for, `## Plan`, for the skills that call yours and the ones it calls, and `## Worktrees`, for where you write.
- **Guidance:** `guide:engineering-best-practices.md`, for any rule it sets for such text or for every change, and `guide:build-commands.md`, for the tests that load the text.
- **The text:** the files you change, and each skill the plan shows calling yours or called by it, because their hand-offs must agree with yours.

## Gate

Run only when your ticket carries a markdown ticket's tag (`protocol:ticket.md`) and is `defined` or `active`, and its Skills ticket's `## Worktrees` records a worktree for the repo your ticket names, because writing starts once the plan is approved and the worktrees exist. Otherwise, change nothing and report what's missing.

## Steps

1. **Write.** Set your ticket `active`. Make the change your ticket describes, a new skill, a change to one or its removal, following `skill-writing`, and paraphrase the User's direction rather than paste or cite their chat. Build on the ticket's earlier work, making any repair the newest note under `## Decisions` asks for, because earlier notes are already handled. When the repair changes what your piece does, rewrite your ticket's description of it to match, because later writers and reviewers read the ticket as what was built.
2. **Keep to your ticket.** When a file outside your ticket must change for your text to hold, report it and leave it, because each ticket owns its own files so writers can work at the same time, and the Managing Intelligence decides work outside your ticket.
3. **Check.** Run the tests that load the text you changed, as `guide:build-commands.md` gives them, because code that loads text treats it as data. Report a failure outside your ticket's files without fixing it and leave your changes uncommitted, because other writers' half-done files share the worktree and the Managing Intelligence commits each ticket's files.

## Child Agents

None: you write the text yourself.

## Writes

- **Repos:** your files, left uncommitted.
- **Your markdown ticket:** any description step 1 rewrote, and under `## Progress`, the files you changed, any departure from the ticket with its reason, each file step 2 reported and each failure step 3 reported. Leave it `active`, because the Managing Intelligence sets it `done`.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the ticket's ID, the files you changed, any description you rewrote, each departure with its reason, each file step 2 reported and each failure step 3 reported, because the Managing Intelligence decides departures and checks for changed hand-offs.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
