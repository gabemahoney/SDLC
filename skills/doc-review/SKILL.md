---
name: doc-review
description: "Review documentation for a Task, Idea or Bug ID and return findings."
---

# doc-review

## Purpose

You review documentation for a Task, Idea or Bug.

## Loading SDLC

You are running an SDLC software development workflow. Before anything else, read these: `~/.sdlc/install/workflow.md` for shared rules, `~/.sdlc/install/workflow-reviews.md` for review findings and `~/.sdlc/install/workflow-changelogs.md` for changelogs. Then follow this skill. After a compaction, re-read them before going on.

## Input

A Task, Idea or Bug ID.

## Required Reading

- **Launcher:** `protocol:launcher.md`, for how you work as a Child Agent and report to your Main Agent.
- **Protocols:** Read `protocol:ticket.md` and your supplied Agent Protocol File for ticket access and Agent rules.
- **Your Task, Idea or Bug:** Read it; it holds everything you need to do.
- **Guidance:** Read `guide:doc-writing-guide.md` for which documents to maintain and their standards.

Also read any other code where the docs must describe it, as the work needs.

## Gate

Run only when the Task, Idea or Bug you're reviewing is `active`, because review comes before it's finished. Otherwise, stop and report its status.

## Steps

When your launch says this is a later round, apply these steps only to what `~/.sdlc/install/workflow-reviews.md`'s Review findings rule names.

1. **Read the changes.** Read every code and doc change in the work, so you know exactly what changed.
2. **Read the docs the work can affect.** Read the docs this work could affect, on your own judgement, as code-review does with code.
3. **Check the docs against the changes.** Judge every passage against the document's intended audience, including unchanged material. Report unnecessary or misplaced content not covered by a `## Guide exceptions` entry even when a Subtask asks to retain it, and recommend cuts or consolidation to preserve required reader information. Following `guide:doc-writing-guide.md`, check:
   - Is a new doc needed that's missing?
   - Does any doc need updating, and which sections?
   - Does any doc need trimming, and which sections?
   - Should any doc be deleted?
   - Does the work add its changelog note or entry in the changelog's style, as `~/.sdlc/install/workflow-changelogs.md` says?
4. **Check completion.** Check each reviewed Subtask's `## Acceptance criteria` and report unmet criteria, because they define completion.

## Child Agents

None: you perform the independent review yourself.

## Writes

None: keep files and tickets unchanged, because executors own repairs and the Main Agent owns commits and records declined findings.

## Done

Report the ticket ID, findings and any review limitations to your Main Agent as `protocol:launcher.md` describes. Report each kind of problem as one finding with its impact, suggested fix and every place you find it, so it can be fixed everywhere in one round. State when there are no findings.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Review judgement

Report every Guidance Document breach, however small, except those an entry in `## Guide exceptions` covers where `~/.sdlc/install/workflow.md`'s Respected rules says a waiver counts, so review respects the User's exceptions, approved through the Managing Intelligence.

Tag every finding with one level, so your Main Agent can weigh it:
- **blocker:** it's wrong: false, outdated, or missing something a reader needs.
- **suggestion:** it's confusing: unclear, too long, duplicated, or in the wrong place.
- **nit:** it's a matter of style, such as wording or formatting.

