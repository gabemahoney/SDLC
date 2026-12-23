---
name: skills-planner
description: "Plan a Skills ticket with the User: draft or update the Project's skill map, file a ticket for each new or changed skill, code piece or doc, and show the whole plan as one graph until the User approves it. Takes a Skills ticket ID."
---

# skills-planner

## Purpose

You plan a Skills ticket with the User: what the Project's skills will look like once the goal is met, and the tickets that get them there. Follow this skill yourself, in the session that talks with the User, because the plan is settled in conversation. Every Skills ticket is planned this way, however small, because the map shows whether another skill relies on what changes.

You may launch a Main Agent to make this skill's edits, because some hosts don't let the Managing Intelligence write files. Give it the User's decisions in the launch or follow-up, for it to write into the plan and child tickets, so the tickets keep them. Continue that one Main Agent each round, so the ticket has one writer. As that Main Agent, make the edits the Gate, Steps and Writes describe from those decisions. Take each question for the User, and each Idea for write-idea, to the Managing Intelligence, because it holds the conversation and starts Main Agents. Report the `## Plan` for it to show the User, and add the plan approval mark and set `defined` only once it reports the User's approval.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-skills.md` for the Skills flow and its approvals and `~/.sdlc/install/workflow-changelogs.md` for changelogs.

## Input

A Skills ticket ID.

## Required Reading

- **Settings and protocol:** Project and default settings, and `protocol:ticket.md`, for ticket operations.
- **The Skills ticket:** its `## Goal`, and any earlier `## Plan` and child tickets.
- **The Project's skill map:** `docs/skill-map.md` in the repo that holds the Project's skills.
- **The skills:** each skill the goal may touch, and each skill that calls it or that it calls, because a skill can rely on wording in another.

## Gate

Run only when the ticket carries the Skills mark and the goal approval mark (`protocol:ticket.md`) and is `draft`, because the plan builds on that goal. Otherwise, change nothing and say why. To add or remove a skill or code piece in an approved plan, first remove the plan approval mark and set the ticket and its child tickets `draft`, as `~/.sdlc/install/workflow-skills.md`'s Skills approvals says, because the User approved only the plan they saw.

## Steps

1. **Find the map.** If `docs/skill-map.md` is missing and the Project has skills, ask the User whether to make a new map or to point you to the existing one. If the Project has no skills yet, start a new map.
2. **Draft the map the goal needs.** Show which skills exist, which calls which and in what order, and label each skill new, changed, removed or unchanged against the current map. For each skill you change or remove, check the skills that call it and the ones it calls, and label any that must change with it.
3. **File the tickets.** File one `draft` child ticket under the Skills ticket for each piece of work, tagged with its kind as `protocol:ticket.md` says: a markdown ticket makes a new skill or changes an existing one, removal included, a coding ticket makes a new code piece or changes an existing one, and a documentation ticket writes a new doc or changes an existing one. File a documentation ticket for each doc the plan's skills leave wrong, because a markdown ticket changes only skill text, and one for the Skills ticket's changelog note or entry in each repo that needs one, as `~/.sdlc/install/workflow-changelogs.md` says. File none for `docs/skill-map.md`, because the Managing Intelligence commits it. Each names the repo it changes and says what its piece does when finished; a coding or documentation ticket says it under `## Description`, as a Tweak does: what will change and how we'll know it's done. Keep tickets from editing the same file, so their writers can work at the same time. Keep a coding ticket to a Tweak's size: one area, with no design decision left open. Code that needs a design decision becomes its own Idea, because this flow gives code no requirements or design step: have write-idea file it, then add a Dependency of the Skills ticket on it, so the build waits until it is `done` and merged.
4. **Show the plan.** Record it under `## Plan` on the Skills ticket and show it to the User, laid out as Plan layout gives: the map as one mermaid graph of which skill calls which, with each call numbered in order and each skill's label written in its node, not shown by colour, then a table of the tickets, and nothing else, because detail belongs in the child tickets. Before each showing, check the Skills ticket and its child tickets against `~/.sdlc/install/workflow.md`'s Tickets carry the information, because the User's approval is its only review. If the plan holds so much code that the work is no longer mostly skills, say so, because the User decides at approval whether it is still a Skills ticket. If they decide it is not, stop and suggest write-idea, which refiles it as an Idea.
5. **Iterate until the User approves.** For each change the User asks for, revise the map, the tickets and the graph together, showing them again as step 4 says, and delete tickets the plan no longer needs, reverting their commits and discarding their uncommitted changes, so the worktree holds only planned work. Leave the work of tickets that stay, because a changed ticket's writer builds on it. When the User approves, add the plan approval mark to the Skills ticket and set it and its child tickets `defined`, because the approved plan is the go-ahead to build.

## Child Agents

None: the Managing Intelligence plans with the User.

## Writes

- **The Skills ticket:** `## Plan`, any `## Open` question, the plan approval mark, its status and any Dependency on an Idea.
- **Its child tickets:** each one's kind, repo, description and status.

## Done

Tell the User, or as that Main Agent the Managing Intelligence, what was approved. Next come worktree setup and the build, as the Skills flow says.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Plan layout

The graph is the map. `docs/skill-map.md` keeps every node and edge, skill or not, and drops node tags, edge texts and call numbers, because the committed map shows structure and those record build state and call order, which change.

```mermaid
flowchart LR
  MI["Managing Intelligence"]
  A["<skill-a><br/>(new: <what it does>)"]
  B["<skill-b><br/>(changed: <what changes>)"]
  C["<skill-c><br/>(unchanged)"]

  MI -->|"1. <why it calls skill-a>"| A
  A -->|"2. <why it calls skill-b>"| B
  MI -->|"3. <why it calls skill-c>"| C
```

| Ticket | Kind | Repo | What it does |
|---|---|---|---|
| <skill-a> | new skill | <repo> | <one line> |
| <skill-b> | changed skill | <repo> | <one line> |
| <code piece> | new code | <repo> | <one line> |
| <doc> | changed doc | <repo> | <one line> |
