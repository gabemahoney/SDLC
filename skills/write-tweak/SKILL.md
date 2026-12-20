---
name: write-tweak
description: "File or revise a Tweak from what the Managing Intelligence gives you: input for the Project's `setting:new_idea_intake`, or plain text describing the change unless `setting:intake_required` limits new tickets to the intake."
---

# write-tweak

## Purpose

You file a Tweak as the first step of the Tweak flow, and revise it.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers, `~/.sdlc/install/workflow-filing.md` for the rules every ticket-filing skill follows and `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels.

## Input

Input of the kind `setting:new_idea_intake` takes, such as a link, or plain text describing the change unless `setting:intake_required` is `yes`. To revise, the Tweak's ID and the changes in any form, because that setting limits only new tickets.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Intake:** the instructions `setting:new_idea_intake` names, for what input it takes and how to prepare the ticket, because a Tweak uses the Idea intake.

## Gate

None: you create or revise a Tweak.

## Steps

1. **Take in and classify the work** as `~/.sdlc/install/workflow-filing.md` says. If an existing Tweak has become an Idea, suggest write-idea, which refiles it.
2. **File or revise the Tweak** as Writes describes.
3. **Check it** against Tweak body, so drift is fixed before approval.

## Child Agents

None: you file the Tweak yourself.

## Writes

A new `draft` Tweak in the Ideas store, marked as `protocol:ticket.md` says, filed or revised as `~/.sdlc/install/workflow-filing.md` says. File the Tweak's behaviour as direction, not a proposal, because the User, or the program manager in their place, settled that it is required, as `~/.sdlc/install/workflow-flows.md`'s Flows says. In `## Description`, attribute to the User, citing its source, behaviour they stated or confirmed and mark behaviour the program manager scoped as its direction, keeping both on revision, because only the program manager's direction is its to change (`~/.sdlc/install/workflow.md`'s Respected rules).

Set or replace the Tweak's `thinking_level:<label>` tag, through `protocol:ticket.md`, because it sets how hard build-tweak's `code-writer` thinks. Use `medium`, `high` or `xhigh`, matching how hard the change is and how bad a mistake would be:
- `medium`: routine changes in one place that follow an established pattern, including trivial ones such as wording or a config value.
- `high`: changes that need care or change behavior other code relies on.
- `xhigh`: changes where a mistake is serious or hard to spot, such as security or stored data.

When unsure between two levels, choose the higher one.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report as `~/.sdlc/install/workflow-filing.md` says. Suggest the Managing Intelligence have it approved, as `~/.sdlc/install/workflow-flows.md`'s Approvals and acceptance says, then worktree setup and build-tweak.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Tweak body

`## Description`: a few sentences on what the user will see change and how we'll know it's done, so its approver can approve it in one read.
