---
name: skills-planner
description: "Plan a Skills ticket with the User: draft or update the Project's skill map, file a ticket for each new or changed skill or code piece, and show the whole plan as one graph until the User approves it. Takes a Skills ticket ID."
---

# skills-planner

Use this skill to plan a Skills ticket with the User: what the Project's skills will look like once the goal is met, and the tickets that get them there. Follow it yourself, in the session that talks with the User, because the plan is settled in conversation. Every Skills ticket is planned this way, however small, because the map shows whether another skill relies on what changes.

## Loading SDLC

Read `~/.sdlc/install/workflow.md` and `~/.sdlc/install/workflow-flows.md` whole first, unless you already have, for the shared rules and the Skills flow.

## Input

A Skills ticket ID.

## Required Reading

- **Settings and protocol:** Project and default settings, and `protocol:ticket.md`, for ticket operations.
- **The Skills ticket:** its `## Goal`, and any earlier `## Plan` and child tickets.
- **The Project's skill map:** `docs/skill-map.md` in the repo that holds the Project's skills, the same place in every Project.
- **The skills:** each skill the goal may touch, and each skill that calls it or that it calls, read whole, because a skill can rely on wording in another.

## Gate

Plan only a `draft` ticket that carries the Skills mark (`protocol:ticket.md`). A change to an approved plan first returns the ticket to `draft`, as `~/.sdlc/install/workflow-flows.md`'s Approvals and acceptance says, because the User approved only the plan they saw.

## Steps

1. **Find the map.** If `docs/skill-map.md` is missing and the Project has skills, ask the User whether to make a new map or to point you to the existing one. If the Project has no skills yet, start a new map.
2. **Draft the map the goal needs.** Show which skills exist, which calls which and in what order, and mark each skill new, changed, removed or unchanged against the current map. For each skill you change or remove, check the skills that call it and the ones it calls, and mark any that must change with it.
3. **File the tickets.** File one `draft` child ticket under the Skills ticket for each piece of work, tagged with its kind as `protocol:ticket.md` says: a markdown ticket makes a new skill or changes an existing one, and a coding ticket makes a new code piece or changes an existing one. Each says what its piece does when finished; a coding ticket says it under `## Description`, as a Tweak does: what will change and how we'll know it's done. Keep a coding ticket to a Tweak's size: one area, with no design decision left open. Code that needs a design decision becomes its own Idea, which the Skills ticket depends on, because this flow gives code no requirements or design step.
4. **Show the plan.** Record it under `## Plan` on the Skills ticket and show it to the User: the map as one mermaid graph, with each call numbered in order and each skill's mark written in its label, not shown by colour, then a short table of the tickets with each one's kind and what it does. If the plan holds so much code that the work is no longer mostly skills, say so, because the User decides at approval whether it is still a Skills ticket.
5. **Iterate until the User approves.** For each change the User asks for, revise the map, the tickets and the graph together, and delete tickets the plan no longer needs. When the User approves, record the approval on the Skills ticket and set it and its child tickets `defined`, because the approved plan is the go-ahead to build.
6. **Save the map.** Once the Skills ticket has worktrees, write the approved map, without its marks, to `docs/skill-map.md` in its worktree and commit it, so the map merges with the skills it describes. Tickets don't last, so that file is the Project's only standing map. Save a map the User pointed you to elsewhere at that path too, so every Project keeps its map in the same place.

## Writes

- **The Skills ticket:** `## Plan`, the User's approval and its status.
- **Its child tickets:** each one's kind, description and status.
- **The repo that holds the skills:** `docs/skill-map.md`, on the Skills ticket's branch.

## Done

Tell the User what was approved and what you build first. Next come worktree setup and the build, as the Skills flow says.
