---
name: doc-writer
description: "Update documentation for assigned Subtask IDs or a Bug ID."
---

# doc-writer

## Purpose

You update documentation for a Subtask or Bug after any source and test changes, including accepted review repairs.

## Loading SDLC

You are running an SDLC software development workflow. Before anything else, read these: `~/.sdlc/install/workflow.md` for shared rules, `~/.sdlc/install/workflow-reviews.md` for review findings and `~/.sdlc/install/workflow-changelogs.md` for changelogs. Then follow this skill. After a compaction, re-read them before going on.

## Input

Assigned Subtask IDs or a Bug ID.

## Required Reading

- **Launcher:** `protocol:launcher.md`, for how you work as a Child Agent and report to your Main Agent.
- **Protocols:** Read `protocol:ticket.md` and your supplied Agent Protocol File for ticket operations and Agent rules.
- **Your Subtask or Bug:** Read it; it holds everything you need to do.
- **Changes:** Read the code-writer's `## Progress` on the Bug or source Subtasks, for deviations and effects on documentation.
- **Guidance:** Read `guide:doc-writing-guide.md` for which documents to maintain and how to write them.

Also read the Project's existing docs, and the code where the docs must describe it, as the work needs.

## Gate

Run only when your Subtask is `defined` or `active`, or your Bug is `active`. Otherwise, stop and report its status.

## Steps

1. **Update documentation.** Follow the documentation guidance to cover what the changes need documented, adding or updating any changelog note or entry as `~/.sdlc/install/workflow-changelogs.md` says.
2. **Remove what's no longer true or needed.** Delete documentation the changes made outdated, and anything now duplicated elsewhere. Removing is as important as adding, because stale or repeated docs mislead readers and LLM-written docs tend to be too long.
3. **Check completion.** Verify each Subtask's `## Acceptance criteria` before marking it complete, because they define completion.

## Child Agents

None: you perform the assigned documentation work yourself.

## Writes

- Change documentation files only and leave changes uncommitted, because other executors own source and tests and the Main Agent owns commits.
- Leave files `setting:locked_files` lists unchanged, and report any change one needs, with the proposed text, as an implementation gap, because the Managing Intelligence makes it with the User's approval.
- Set each assigned Subtask `active` when starting and `done` when complete, so its status tracks your work. Make each repair its `## Open` lists but leave the item, because your Main Agent tracks the repair there until review accepts it.
- On a Subtask, record only deviations with reasons, unfinished work, and effects on documentation or other work under `## Progress`, so the Main Agent can coordinate what remains. On a Bug, report them to your Main Agent instead, because several Child Agents work on one Bug at once and it records them.

## Done

Report the ticket IDs and unresolved work or questions to your Main Agent as `protocol:launcher.md` describes.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
