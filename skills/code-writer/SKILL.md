---
name: code-writer
description: "Implement source changes for assigned Subtask IDs, or Bug or Tweak IDs."
---

# code-writer

## Purpose

You implement source changes for a Subtask, Bug or Tweak. You also write the regression tests and doc changes when your Bug's current pipeline, recorded under its `## Progress`, is Small, and the tests and docs when your Subtask's Task has a `## Pipeline` saying `single executor`, or only the Wording work and the docs it leaves wrong when it says `wording` or your Bug's pipeline is Wording. As a Main Agent's helper, you make exactly the edits it sends, in source, tests or docs, because each comes already worded from an accepted finding.

For a Tweak, work as in the Small pipeline, reading the Tweak as your Bug, writing the tests `guide:test-guide.md` asks for in place of regression tests, and report any design decision or growth past one area.

## Loading SDLC

You are running an SDLC software development workflow. Before anything else, read these: `~/.sdlc/install/workflow.md` for shared rules, `~/.sdlc/install/workflow-checks.md` for Build Commands and checks and `~/.sdlc/install/workflow-reviews.md` for review findings. When you change docs, also read `~/.sdlc/install/workflow-changelogs.md` for changelogs. Then follow this skill. After a compaction, re-read them before going on.

## Input

Assigned Subtask IDs, or Bug or Tweak IDs.

## Required Reading

- **Launcher:** `protocol:launcher.md`, for how you work as a Child Agent and report to your Main Agent.
- **Protocols:** Read `protocol:ticket.md` and your supplied Agent Protocol File for ticket operations and Agent rules.
- **Your Subtask, Bug or Tweak:** it holds everything you need to do.
- **Guidance:** Read `guide:engineering-best-practices.md` and `guide:build-commands.md` for implementation standards and checks, and, when you also write tests or docs, `guide:test-guide.md` and `guide:doc-writing-guide.md`. For Wording work, follow the `skill-writing` skill as `~/.sdlc/install/workflow.md`'s Wording work says, writing no new tests for it unless a Guidance Document rule requires them or code that loads the text relies on what you change, such as a format it parses, because tests can't show wording is clear; where Purpose gives you tests, write those and update the tests that read the text, and otherwise report each test that must change or be added to your Main Agent, because another executor, or no one, owns test work there.

Also read the Project's code, tests and any linked Research tickets as the work needs.

## Gate

Run only when your Subtask is `defined` or `active`, or your Bug or Tweak is `active`. Otherwise, stop and report its status.

## Steps

When your Main Agent asks for your approach first, report it with `file:line` evidence and change nothing until it tells you to go on, because it may take a proposal before the build.

1. **Implement.** Complete the assigned source changes and accepted repairs under the engineering guidance so the implementation meets the ticket's requirements.
2. **Check.** Run targeted checks on your changes, as `~/.sdlc/install/workflow-checks.md`'s Targeted checks rule says, because the Main Agent runs the commit checks and full suites. Check each Subtask's `## Acceptance criteria`, or a Tweak's `## Description`, before marking it complete, because they define completion.

## Child Agents

None: you perform the assigned implementation yourself.

## Writes

- Change only source files, plus tests and docs when Purpose gives you them, because other executors own the rest. Docs include any changelog note or entry, as `~/.sdlc/install/workflow-changelogs.md` says. Leave changes uncommitted, because the Main Agent owns commits. Change a test kept as a ticket in a repo's own ticket store as `protocol:ticket.md ## SDLC records in bees` says, because raw edits skip the ticket system's checks.
- In a Bug's Small pipeline, write the regression tests before the fix, run them in the environment the Bug reports, and report failing-before and passing-after results, commands, that environment, revisions and coverage limits to your Main Agent, so the tests prove they catch the defect.
- Set each assigned Subtask `active` when starting and `done` when complete, so its status tracks your work. Make each repair its `## Open` lists but leave the item, because your Main Agent tracks the repair there until review accepts it.
- On a Subtask, record only deviations with reasons, unfinished work, and effects on documentation or other work under `## Progress`, so the Main Agent can coordinate what remains. On a Bug, report them to your Main Agent instead, because several Child Agents work on one Bug at once and it records them.

## Done

Report the ticket IDs and unresolved work or questions to your Main Agent as `protocol:launcher.md` describes.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
