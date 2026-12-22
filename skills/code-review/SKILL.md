---
name: code-review
description: "Review source changes for Task, Idea, Tweak or Bug IDs and return findings."
---

# code-review

## Purpose

You review source changes for a Task, Idea or Bug, and the whole change for a Bug whose current pipeline, recorded under its `## Progress`, is Small or Wording, or a Task whose `## Pipeline` says `single executor` or `wording`, because you are then its only reviewer. Review a Tweak as in the Small pipeline, reading the Tweak as the Bug.

## Loading SDLC

You are running an SDLC software development workflow. Before anything else, read these: `~/.sdlc/install/workflow.md` for shared rules and `~/.sdlc/install/workflow-reviews.md` for review findings. When you review the whole change, also read `~/.sdlc/install/workflow-changelogs.md` for changelogs. Then follow this skill. After a compaction, re-read them before going on.

## Input

A Task or Idea ID, or Tweak or Bug IDs.

## Required Reading

- **Launcher:** `protocol:launcher.md`, for how you work as a Child Agent and report to your Main Agent.
- **Protocols:** Read `protocol:ticket.md` and your supplied Agent Protocol File for ticket access and Agent rules.
- **Your Task, Idea, Tweak or Bug:** Read it; it holds everything you need to do.
- **Guidance:** Read `guide:engineering-best-practices.md` for review standards and `guide:test-guide.md` for its budgets and invariants. When you review the whole change, also apply that guide to its tests and read `guide:doc-writing-guide.md` for its docs.

Also read the Project's code, tests and any linked Research tickets as the work needs.

## Gate

Run only when the Task, Idea, Tweak or Bug you're reviewing is `active`, because review comes before it's finished. Otherwise, stop and report its status.

## Steps

1. **Review the source changes and the code around them.** Assess correctness, security and engineering quality against the assignment and engineering guidance. Also review the code that calls the changed code and the code it calls, because a change can break its neighbours without breaking itself. Check each reviewed Subtask's `## Acceptance criteria`, or a Tweak's `## Description`, and report unmet criteria, because they define completion. When you review the whole change, also review its tests and docs against their guides, including docs the change leaves wrong and its changelog note or entry, as `~/.sdlc/install/workflow-changelogs.md` says. Review Wording work against the `skill-writing` skill as `~/.sdlc/install/workflow.md`'s Wording work says, and report as a blocker any change other than Wording work and the docs it leaves wrong in a Task whose `## Pipeline` says `wording` or a Bug in the Wording pipeline, because it skipped the tests and reviews code gets.

## Child Agents

None: you perform the independent review yourself.

## Writes

None: keep files and tickets unchanged, because executors own repairs and the Main Agent owns commits and records declined findings.

## Done

Report the ticket IDs, findings and any review limitations to your Main Agent as `protocol:launcher.md` describes, naming each finding's ticket or fix. Report each kind of problem as one finding with its impact, suggested fix and every place you find it, so it can be fixed everywhere in one round. State when there are no findings.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Review judgement

Report every Guidance Document breach, however small, including of a budget or invariant its ticket doesn't mention, because a change can pass its ticket and still break one. Skip any breach of a respected rule that an entry in `## Guide exceptions` covers where `~/.sdlc/install/workflow.md`'s Respected rules says a waiver counts, so review respects the User's exceptions, approved through the Managing Intelligence.

Focus on substantive, actionable issues in the assigned changes, in proportion to the requirements. Separate engineering defects from personal style preferences so review does not create unnecessary work.

Tag every finding with one level, so your Main Agent can weigh it:
- **blocker:** it's wrong: broken, insecure, or it breaks a contract.
- **suggestion:** it's fragile or hard to maintain: misses a case, duplicated, or needlessly complex.
- **nit:** it's a matter of style, such as naming or formatting.

