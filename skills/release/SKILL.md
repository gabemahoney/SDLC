---
name: release
description: "Release accepted, merged Ideas, Tweaks and Bugs by following the Project's `guide:release-guide.md`, including its permissions and human approvals. Takes Idea, Tweak and Bug IDs."
---

# release

## Purpose

You release accepted, merged Ideas, Tweaks and Bugs by following the Project's release guide, which defines what releasing means and who may authorize each step.

## Loading SDLC

Read all of `~/.sdlc/install/workflow.md` first for shared rules, settings and file locations, using a file-read tool or shell reads small enough not to be cut, because shells cut long output.

## Input

The IDs of the Ideas, Tweaks and Bugs to release, chosen by the Managing Intelligence, plus anything else the Project's guide requires, such as a version.

## Required Reading

- **Agent:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), for Agent instructions.
- **Settings and protocol:** Project and default settings, and `protocol:ticket.md`, for ticket operations.
- **The Ideas, Tweaks and Bugs:** their status, and the `## Worktrees` records on the Tweaks, the Bugs and the Ideas' Plans, for the Gate.
- **Guidance:** `guide:release-guide.md` and the files it points to, for the release process, permissions and approvals.

## Gate

Run only when all of these are true:

- The guide defines a release process. Otherwise, stop and suggest project-setup, which helps the Managing Intelligence write it.
- Each Idea, Tweak and Bug is `done`, because only accepted work ships. Otherwise, stop and name the ones the Managing Intelligence hasn't accepted.
- The `## Worktrees` record on each Tweak, each Bug and each Idea's Plan shows every repo merged and its worktrees removed, or says `none`, because unmerged work isn't in the release. Otherwise, stop and suggest teardown-worktree, or the Managing Intelligence's merge for a Tweak or Bug.
- Each main checkout in those `## Worktrees` records is on the branch the guide releases from, with no uncommitted changes to tracked files, so the release holds only merged work. Otherwise, stop and tell the Managing Intelligence which ones aren't.

## Steps

1. **Find what a new gate would block.** When the release adds or tightens a gate that other work runs under, such as a merge check, a locked-file list or default, a required setting or a review rule that blocks, check the new rule against the pending work of each Project it will govern: its open tickets and its branches under `<Project Folder>/.worktrees/`. Check on copies when a check writes, because that work belongs to other Runs. Find those Projects by their `.sdlc/project_settings.md` or `.worktrees/` folder on each host the release installs to, and ask the Managing Intelligence for any others, because a Project using only default settings may have neither. Continue only when it blocks nothing, or when the Managing Intelligence confirms each block is intended and its Project's owner has been told, because a gate installed onto pending work stops other Projects at once.

2. **Follow the release process** in the guide's order, with its readiness checks and permissions. Stop at any unmet condition, because the Project controls release readiness. For a step that needs a named human's approval, stop and ask the Managing Intelligence to get it, and continue only on that human's answer, because an AI acting as Managing Intelligence can't give it.

3. **Check the result** as the guide requires, so the report reflects what was released.

## Child Agents

None: you follow the guide yourself.

## Writes

The files, release artifacts and ticket changes specified by `guide:release-guide.md`. Leave Idea, Tweak and Bug statuses unchanged, because the Managing Intelligence owns them.

## Done

Report the version released and its commit, the Idea, Tweak and Bug IDs it includes, the IDs of any compatibility check jobs, the work any new gate blocks, whether a schema or record format changed, the prior version to roll back to, anything left incomplete, and the next step from the guide, because whoever coordinates releases needs these to schedule the release and roll it back.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
