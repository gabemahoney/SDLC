---
name: build-tweak
description: "Build an approved Tweak in its worktrees with one code-writer and one combined review, commit it and hand it back for acceptance; build a Skills ticket's coding or documentation ticket the same way, left uncommitted. Takes one or more Tweak IDs, or coding or documentation ticket IDs."
---

# build-tweak

## Purpose

You build a Tweak in the worktrees the Managing Intelligence set up, with one code-writer and one reviewer, and hand it back to be accepted against its description. You build a Skills ticket's coding or documentation ticket the same way, reading it wherever this skill says Tweak, with the differences Coding tickets gives.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-worktrees.md` for worktrees, `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels, `~/.sdlc/install/workflow-checks.md` for Build Commands and checks, `~/.sdlc/install/workflow-reviews.md` for review findings and `~/.sdlc/install/workflow-proposals.md` for proposals; the Tweak flow gives your place in it. Before reading a Source Reference, also read `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers. For several Tweaks, or a Tweak whose `## Worktrees` names a bundle, also read `~/.sdlc/install/workflow-merging.md` for Bundles, and for a coding or documentation ticket, `~/.sdlc/install/workflow-skills.md` for the Skills flow.

## Input

A Tweak ID, or several as `~/.sdlc/install/workflow-merging.md`'s Bundles rule describes; then each must pass the Gate, and every step and record covers each Tweak.

## Required Reading

- **Settings and protocols:** Project and default settings, your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), `protocol:launcher.md` and `protocol:ticket.md`, for configuration and operations.
- **The Tweak and its Dependencies:** its `## Description` (what changes and how we know it's done), `## Open`, `## Progress` and `## Worktrees`. Its `thinking_level` tag, the highest in a bundle, is the level you launch `code-writer` at; without one, use `code-writer`'s fixed level.
- **Guidance:** `guide:engineering-best-practices.md`, `guide:test-guide.md`, `guide:doc-writing-guide.md`, `guide:build-commands.md` and `guide:release-guide.md`, for the work, checks and commits in each repo.

## Gate

Run only when the Tweak carries the Tweak mark (`protocol:ticket.md`) and is `defined` or `active`, its `## Worktrees` records its worktrees, or `none` when it changes no repo, and every ticket it depends on is `done`, because approval, worktree setup and prerequisites come first. Otherwise, change nothing and report what's missing.

## Steps

1. **Start or resume.** Set the Tweak `active`. Build on earlier commits, fixing any merge conflict recorded under `## Worktrees` and each item under `## Open`, deleting it once fixed, and have work left by an interrupted Run reviewed before committing it.
2. **Build.** Have the `code-writer` report its approach, with `file:line` evidence, before it changes anything, and record it under `## Progress`. Then take any proposal, as `~/.sdlc/install/workflow-proposals.md`'s Proposals rule says, so adopting one throws no build away. Have the `code-writer` write the change with its tests and docs. Run the commit check yourself, as `~/.sdlc/install/workflow-checks.md`'s Checks rule says, until it passes.
3. **Review.** Have `code-review` review the whole change: code, tests and docs. Handle its findings as `~/.sdlc/install/workflow-reviews.md` says: the code-writer, or your helper as `~/.sdlc/install/workflow-agents.md`'s Child Agents rule says, fixes accepted ones, you rerun the affected checks, and after blocker or suggestion repairs the same reviewer checks only the fixes. If fixes stop making progress, stop for the Managing Intelligence.
4. **Commit** in each worktree the change touched when, for a change to code, a full `guide:build-commands.md ## Unit tests` run, or for a test-only Tweak as `~/.sdlc/install/workflow-agents.md`'s Steps sized to the work defines it, its changed tests, passes on exactly what you commit, because a Tweak hands back only working code and has no integration gate. Send a failure back through steps 2 and 3, so its repair is reviewed, then run those tests again.

At any step, if the change needs a design decision or grows past one area, stop before committing and record why under `## Progress`, because it becomes an Idea. If it needs a repo with no recorded worktree, stop before committing, record which repo under `## Progress` and end your Run, so the Managing Intelligence adds the worktree and runs you again, because it sets up the Tweak's worktrees and a ticket has one writer at a time.

## Coding tickets

A coding ticket is a child of a Skills ticket, tagged as `protocol:ticket.md` says, and that tag stands in for the Tweak mark at your Gate. Its worktrees are the ones recorded under `## Worktrees` on its Skills ticket, which other child tickets' writers share. Have your Child Agents change and review only your ticket's files, limit the commit check to those files, run their tests in place of step 4's full run, and report a failure or a needed change outside them without fixing it, because other writers' half-done files share the tree. Leave the change uncommitted, because the Managing Intelligence commits each child ticket's files. One Run may take several coding tickets of one Skills ticket, not as a bundle, so they need no bundle record. Tell your Child Agents to read the coding ticket as their Tweak. When a repair under `## Open`, or a fix from your own review, changes what the piece does, rewrite the ticket's `## Description` to match, because later writers and reviewers read it as what was built. If it needs a design decision or grows past one area, stop as for a Tweak and in Done suggest skills-planner, because that code becomes its own Idea and the plan must change. Otherwise, in Done, report each ticket's changed files in place of a commit, with each description you rewrote, each departure from the ticket with its reason and each failure or needed change outside them, because the Managing Intelligence decides departures and checks for changed hand-offs, and suggest the next step in the Skills flow. Build a documentation ticket as you build a coding ticket.

## Child Agents

Start both fresh each Run and reuse them for its fix rounds, so they keep their knowledge.

- **`code-writer`:** Expect its approach first, then the change, its tests and docs, deviations, and any sign the work isn't a Tweak.
- **`code-review`:** Expect findings on the whole change, then a check of the fixes.

## Writes

No Child Agent writes the Tweak, because you record what they report. Keep its `## Open`, `## Progress`, `## Checks` and `## Declined findings` current, and a coding ticket's `## Description` as Coding tickets says, and answer these questions with evidence in the Tweak's retrospective notes file, because the Managing Intelligence builds the retrospective from them: Where did we introduce a quality issue? How could it have been avoided? Where did we take too long and not gain value? How could it have been avoided?

## Done

Report each Tweak's ID, each worktree's path, branch and commit, the check results and declined findings with reasons. Suggest the Managing Intelligence's next step in the Tweak flow: acceptance and merge, refiling as an Idea if it outgrew a Tweak, or settling what stopped you.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
