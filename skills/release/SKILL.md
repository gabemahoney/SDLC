---
name: release
description: "Release accepted, merged Ideas, Tweaks, Bugs and Skills tickets by following the Project's `guide:release-guide.md`, including its permissions and human approvals. Takes Idea, Tweak, Bug and Skills ticket IDs."
---

# release

## Purpose

You release accepted, merged Ideas, Tweaks, Bugs and Skills tickets by following the Project's release guide, which defines what releasing means and who may authorize each step.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations and `~/.sdlc/install/workflow-changelogs.md` for changelogs.

## Input

The IDs of the Ideas, Tweaks, Bugs and Skills tickets to release, chosen by the Managing Intelligence, plus anything else the Project's guide requires, such as a version.

## Required Reading

- **Agent:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), for Agent instructions.
- **Settings and protocol:** Project and default settings, and `protocol:ticket.md`, for ticket operations.
- **The Ideas, Tweaks, Bugs and Skills tickets:** their status, and the `## Worktrees` records on the Tweaks, the Bugs, the Skills tickets and the Ideas' Plans, for the Gate.
- **Guidance:** `guide:release-guide.md` and the files it points to, for the release process, permissions and approvals, and `guide:doc-writing-guide.md`, for each changelog's style.
- **User docs:** the README and user guides, for step 3's version statements.

## Gate

Run only when all of these are true:

- The guide defines a release process. Otherwise, stop and suggest project-setup, which helps the Managing Intelligence write it.
- Each Idea, Tweak, Bug and Skills ticket is `done`, because only accepted work ships. Otherwise, stop and name the ones the Managing Intelligence hasn't accepted.
- The `## Worktrees` record on each Tweak, each Bug, each Skills ticket and each Idea's Plan shows every repo merged and its worktrees removed, or says `none`, because unmerged work isn't in the release. Otherwise, stop and suggest teardown-worktree, or the Managing Intelligence's merge for a Tweak, Bug or Skills ticket.
- In each repo those `## Worktrees` records name, the branch the guide releases from, or the open release branch for a record based on it, holds every recorded merge, which, for a record that names no resulting base commit, means its recorded base is that branch, and any checkout that has it checked out has no uncommitted changes to tracked files, so the release holds every recorded merge and no uncommitted work. Otherwise, stop and tell the Managing Intelligence which ones aren't.
- The guide names the Project's "works with" spot, the one user doc stating which versions of other tools each release works with, or the user docs state no such pairing, because scattered pairings go stale apart. Otherwise, stop and suggest project-setup to name one.

## Steps

1. **Find what a new gate would block.** When the release adds or tightens a gate that other work runs under, such as a merge check, a locked-file list or default, a required setting or a review rule that blocks, check the new rule against the pending work of each Project it will govern: its open tickets and its branches under `<Project Folder>/.worktrees/`. Check on copies when a check writes, because that work belongs to other Runs. Find those Projects by their `.sdlc/project_settings.md` or `.worktrees/` folder on each host the release installs to, and ask the Managing Intelligence for any others, because a Project using only default settings may have neither. Continue only when it blocks nothing, or when the Managing Intelligence confirms each block is intended and its Project's owner has been told, because a gate installed onto pending work stops other Projects at once.

2. **Follow the release process** in the guide's order, with its readiness checks and permissions, doing step 3 before the guide fixes the commit or artifacts to publish, so the checked docs ship. Whatever the guide's order, publish exactly the commit the guide fixed, building artifacts from a clean checkout of it and pointing the tag and any GitHub release at it, then merge that commit into the main branch, fast-forwarding only when main hasn't moved and otherwise merging and removing joined notes or, for a changelog edited directly, leaving main as it was, all as `~/.sdlc/install/workflow-changelogs.md` says, never stopping because main moved on, because main can move past the approved commit and publishing from main would ship unapproved work. If the merge conflicts, leave main as it was and tell the Managing Intelligence, because a resolution changes work no one reviewed. Work in the checkout that has each branch you write checked out, or a temporary linked worktree of it, removed once the release is done, when none does, without switching the main checkout, because the main checkout holds the guides Agents read. Stop at any unmet condition, because the Project controls release readiness. For a step that needs a named human's approval, stop and ask the Managing Intelligence to get it, and continue only on that human's answer, because an AI acting as Managing Intelligence can't give it.

3. **Update version statements**, because users install what the docs name. Set any "works with" spot to the version you release and, for each paired tool, its current version or a pointer to where that tool publishes which versions it works with, because a restated version goes stale when that tool releases; ask the Managing Intelligence for any version the guide's checks don't confirm. Then run any command the guide names for checking the docs' version statements, stopping if it fails, and check by hand only what it doesn't cover, because the checks must cover the text you release. Every other user-doc statement of the current version must name the version you release, and every other pairing must point to the spot rather than repeat versions, because copies drift; stop on any that doesn't, naming it, so the Managing Intelligence routes its fix through doc review. Released changelog entries are history. Join any changelog notes, or file directly edited entries under the version, as `~/.sdlc/install/workflow-changelogs.md` says. Commit the spot, the changelog and the deleted notes into the release as the guide's permissions allow, stopping if they don't, because an uncommitted edit doesn't ship. Make that commit on top of the commit holding the work you release: on the open release branch when a fix you release merged into it, otherwise on a new release branch, so what you publish holds only that work and its release commit, and a release that stops leaves main unchanged.

4. **Check the result** as the guide requires, so the report reflects what was released.

## Child Agents

None: you follow the guide yourself.

## Writes

The files, release artifacts and ticket changes specified by `guide:release-guide.md`, its "works with" spot included, the changelog and any notes it joins, and the merge back into main with the notes it removes. Leave Idea, Tweak, Bug and Skills ticket statuses unchanged, because the Managing Intelligence owns them.

## Done

Report the version released and its commit, the Idea, Tweak, Bug and Skills ticket IDs it includes, the IDs of any compatibility check jobs, the work any new gate blocks, whether a schema or record format changed, the prior version to roll back to, anything left incomplete, and the next step from the guide, because whoever coordinates releases needs these to schedule the release and roll it back.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
