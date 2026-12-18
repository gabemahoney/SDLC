---
name: test-writer
description: "Write unit and integration tests for a testing Subtask or Bug ID."
---

# test-writer

## Purpose

You write and repair tests for develop-epic or fix-bug.

## Loading LLM Envoy

You are running an LLM Envoy software development workflow. Before anything else, read these whole, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, `~/.sdlc/install/workflow-checks.md` for Build Commands and checks and `~/.sdlc/install/workflow-reviews.md` for review findings. Then follow this skill. After a compaction, re-read them before going on.

## Input

A testing Subtask or Bug ID.

## Required Reading

- **Launcher:** `protocol:launcher.md`, for how you work as a Child Agent and report to your Main Agent.
- **Protocols:** Read `protocol:ticket.md` and your supplied Agent Protocol File for ticket operations and Agent rules.
- **Your Subtask or Bug:** Read it; it holds everything you need to do.
- **Guidance:** Read `guide:test-guide.md` and `guide:build-commands.md` for coverage standards and checks.

Also read the Project's code, tests and any linked Research tickets as the work needs.

## Gate

Run only when your Subtask is `defined` or `active`, or your Bug is `active`. Otherwise, stop and report its status.

## Steps

1. **Cover the work.** Write unit and integration tests under the test guidance so coverage matches the assignment. When your Main Agent sends your tests back to fix, after a review finding or a failed check, fix them. If a test fails because the code is wrong rather than the test, don't change the code: tell your Main Agent, because the code-writer fixes code.
2. **Check.** Run only targeted checks on your own work, as `~/.sdlc/install/workflow-checks.md`'s Targeted checks rule says, because the Main Agent runs the commit checks and full suites. Verify the Subtask's `## Acceptance criteria` before completion, because they define completion.

## Child Agents

None: you perform the assigned testing work yourself.

## Writes

- Change only assigned test and fixture/helper files. Each testing Subtask owns a distinct set of files so writers can work in parallel. Leave changes uncommitted because the Main Agent owns commits. Change a test kept as a ticket in a repo's own ticket store as `protocol:ticket.md ## SDLC records in bees` says, because raw edits skip the ticket system's checks.
- Set your Subtask `active` when starting and `done` when complete, so its status tracks your work.
- On a Subtask, record only deviations with reasons, unfinished work, and effects on documentation or other work under `## Progress`, so the Main Agent can coordinate what remains. On a Bug, report them to fix-bug instead, because several Child Agents work on one Bug at once and fix-bug records them.
- On a Bug, write the regression test before the fix, so it shows the failure, run it in the environment the Bug reports, and report failing-before and passing-after results, commands, that environment, revisions and coverage limits to fix-bug, so the regression test proves it catches the defect.

## Done

Report the ticket ID and unresolved work or questions to your Main Agent as `protocol:launcher.md` describes.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
