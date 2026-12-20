---
name: write-idea
description: "File or revise an Idea or Tweak from what the Managing Intelligence gives you: input for the Project's `setting:new_idea_intake`, or plain text describing the work unless `setting:intake_required` limits new tickets to the intake."
---

# write-idea

## Purpose

You file an Idea as the first step of the Idea flow, and revise it. When `~/.sdlc/install/workflow-flows.md`'s Flows rule makes the request a Tweak, file it the same way, marked as `protocol:ticket.md` says, with Tweak body in place of Idea body; for a Bug, suggest write-bug.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals and `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers. When you file or revise a Tweak, also read `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels.

## Input

Input of the kind `setting:new_idea_intake` takes, such as a link, or plain text describing the work unless `setting:intake_required` is `yes`. To revise, the Idea's or Tweak's ID and the changes in any form, because that setting limits only new tickets.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Intake:** the instructions `setting:new_idea_intake` names, for what input it takes and how to prepare the Idea.
- **Research guide:** `guide:research-guide.md`, for where the Project's research lives.

## Gate

None: you create or revise an Idea or Tweak.

## Steps

1. **Take in and classify the work.** Follow the intake's instructions for input it takes. Otherwise, for new work, when `setting:intake_required` is `yes`, file nothing and return the input as `~/.sdlc/install/workflow-intake.md` says; else, or for a revision, work out the Idea or change with the Managing Intelligence. Check the kind you were given and the choice of skills or code against the Flows rule and keep the other choices settled under it; when the input reads as the other kind, the choice of skills or code is unclear, or you would change a settled choice, ask the Managing Intelligence before filing, naming the rule, because the User owns scope. If a `setting:related_projects` scope file places the work in another Project, file nothing and report that Project.
2. **File or revise the Idea or Tweak** as Writes describes, filing a new one with status `draft`.
3. **Check it** against Idea body or Tweak body, so drift is fixed before approval.

## Child Agents

None: you file the Idea yourself.

## Writes

A new `draft` Idea in the Ideas store, with `## Description` saying what the work is. Keep the link or path the input came from, or a chat message's quoted words as `~/.sdlc/install/workflow-intake.md` says, as a Source Reference, through `protocol:ticket.md`, so write-prd can read the original.

Leave any proposal off a new or revised Idea or Tweak, such as a design the User suggests without requiring it, as `~/.sdlc/install/workflow.md`'s Proposals rule says, so it doesn't steer planners or builders. File a Tweak's behaviour as direction, because the Managing Intelligence confirmed with the User that it is required.

Set or replace a Tweak's `thinking_level:<label>` tag, through `protocol:ticket.md`, because it sets how hard build-tweak's `code-writer` thinks. Use `medium`, `high` or `xhigh`, matching how hard the change is and how bad a mistake would be:
- `medium`: routine changes in one place that follow an established pattern, including trivial ones such as wording or a config value.
- `high`: changes that need care or change behavior other code relies on.
- `xhigh`: changes where a mistake is serious or hard to spot, such as security or stored data.

When unsure between two levels, choose the higher one.

Revise in place, so the body shows only the current direction, and link its history under `## Artifacts`, so it survives. A revision keeps sections other skills own, such as `## Review rounds`, `## Declined findings`, `## Guide exceptions` and `## Retrospective notes`. A revision of an approved Idea's or Tweak's scope, including refiling a Tweak as an Idea, resets its approval and status as `~/.sdlc/install/workflow-flows.md`'s Approvals and acceptance says. To refile a Tweak as an Idea, remove its mark and Thinking Level tag and rewrite its body.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the Idea's or Tweak's ID and any proposal, with its source. Suggest the Managing Intelligence approve it, then write-prd, or for a Tweak, worktree setup and build-tweak.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Idea body

An Idea holds the direction the User and the Managing Intelligence agreed, at product level, without the decisions or rejected options behind it, so it can be approved and built on:

- What the work is and why, and what the User requires, specific enough that write-prd isn't guessing what was meant.
- Associations, each saying why it is linked, so the link can be defended.
- Under `## Artifacts`, completed Research Reports, research the Project keeps elsewhere (`guide:research-guide.md`), reviews and other input, each linked with a line on what it covers, so later skills start from that evidence.

Leave out:

- Anything write-prd or write-srd settles, because they own it.
- Restated engineering principles, because the Guidance Documents carry them.
- Status notes, and chat links and timestamps outside a Source Reference, because they go stale.

Merge sections covering one concept, so it has one account.

## Tweak body

`## Description`: a few sentences on what the user will see change and how we'll know it's done, so the User can approve it in one read.
