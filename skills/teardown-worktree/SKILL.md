---
name: teardown-worktree
description: "Merge an accepted Idea's, Tweak's, Bug's or Skills ticket's branch back into each repo's base branch and remove its worktrees and branches. Takes an Idea, Tweak, Bug or Skills ticket ID."
---

# teardown-worktree

## Purpose

You merge an accepted Idea's, Tweak's, Bug's or Skills ticket's branch into each repo's base branch, then remove its worktrees and branches.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations and `~/.sdlc/install/workflow-worktrees.md` for worktrees and `~/.sdlc/install/workflow-merging.md` for Bundles and merges.

## Input

An Idea, Tweak, Bug or Skills ticket ID, and the Managing Intelligence's confirmation, which the Gate needs, that no Agent is at work there. For a bundle, any one of its IDs, because each ticket's `## Worktrees` lists every bundled ID.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), `protocol:launcher.md` and `protocol:ticket.md`, for operations.
- **The Idea's Plan, or the Tweak, Bug or Skills ticket:** its `## Worktrees` record, for each repo's worktree, branch and base branch, any bundled tickets, and what earlier Runs already did.

## Gate

Run only when all of these are true:

- The Idea, Tweak, Bug or Skills ticket is `done`, and so is every ticket bundled on its branch, because only accepted work goes back to the base branch. Otherwise, stop and report which isn't.
- The Idea's Plan or the Tweak, Bug or Skills ticket has a `## Worktrees` record. Otherwise, stop and tell the Managing Intelligence, because there is nothing recorded to merge. If it says `none`, change nothing and suggest release, because no repo changed.
- For a bundle, every bundled ticket's record agrees, as `~/.sdlc/install/workflow-merging.md`'s Merging Bugs, Tweaks and Skills tickets says. Otherwise, stop and tell the Managing Intelligence which differ.
- The worktrees still to merge are on their recorded branches, and they and their base checkouts, as `~/.sdlc/install/workflow-worktrees.md`'s Worktrees rule finds them, have no uncommitted changes, because merging could otherwise mix in or lose someone's work. Otherwise, stop and tell the Managing Intelligence which ones aren't.
- The Managing Intelligence's launch confirms that no Agent works in the worktrees or changes files in their base checkouts, because you remove the one and merge into the other, and only it sees which Agents run. Otherwise, stop and ask it to confirm.
- In each repo, `git diff --name-only --no-renames <base>...<branch>` lists no file `setting:locked_files` names, unless the ticket records the User's OK for it, or, for a bundle, the OKs `~/.sdlc/install/workflow-merging.md`'s Merging Bugs, Tweaks and Skills tickets requires are recorded, because only the User changes those (`~/.sdlc/install/workflow.md`'s Locked files). Otherwise, stop and tell the Managing Intelligence which files changed; once it commits any wanted change itself on the base, in its base checkout, and merges the base into the branch, keeping the base's copy, the diff clears.

## Steps

1. **Merge** its branches into their base branches, each in its base checkout, and use your judgement to land it cleanly: keep the work identifiable in history, and don't leave a base branch with only part of the change. If you can't merge cleanly, leave the base checkouts as you found them and tell the Managing Intelligence why, so it can be resolved on the ticket's branch.
2. **Clean up** its worktrees and branches once everything has merged, as `~/.sdlc/install/workflow-worktrees.md`'s Worktrees rule says, without losing any work.

## Child Agents

None: you merge and clean up yourself.

## Writes

- **The Idea's Plan, the Skills ticket, or each Tweak or Bug on the branch:** under `## Worktrees`, what merged, with each repo's resulting base commit, what was removed, and any conflict, so it can be resolved, a later Run can finish and release finds each ticket's record.
- **Repos:** merge commits on the local base branches, and the removed worktrees and branches.

## Done

Report each ticket's ID, which repos merged (locally, not pushed), and anything left with the reason. Once every repo has merged, suggest release.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
