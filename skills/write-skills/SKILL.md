---
name: write-skills
description: "File or revise a Skills ticket, for work done mostly by writing or changing skills, from what the Managing Intelligence gives you: input for the Project's `setting:new_skills_intake`, or plain text describing the goal unless `setting:intake_required` limits new tickets to the intake."
---

# write-skills

## Purpose

You file a Skills ticket as the first step of the Skills flow, and revise it. It records the goal the User stated, as `~/.sdlc/install/workflow.md`'s Tickets carry the information says, because every later check of intent goes back to it.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers, `~/.sdlc/install/workflow-proposals.md` for proposals, `~/.sdlc/install/workflow-filing.md` for the rules every ticket-filing skill follows and `~/.sdlc/install/workflow-skills.md` for the Skills flow and its approvals.

## Input

Input of the kind the intake takes, such as a link, or plain text describing the goal unless `setting:intake_required` is `yes`. To revise, the Skills ticket's ID and the changes in any form, because that setting limits only new tickets.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Intake:** the instructions `setting:new_skills_intake` names, or `~/.sdlc/install/intakes/interview.md` when it is unset, for what input it takes and how to prepare the ticket.

## Gate

None: you create or revise a Skills ticket.

## Steps

1. **Take in and classify the work** as `~/.sdlc/install/workflow-filing.md` says.
2. **File or revise the Skills ticket** as Writes describes.
3. **Check it** against Skills ticket body and `~/.sdlc/install/workflow.md`'s Tickets carry the information, so drift and history are fixed before the User approves the goal.

## Child Agents

None: you file the ticket yourself.

## Writes

A new `draft` Skills ticket in the Ideas store, marked as `protocol:ticket.md` says, filed or revised as `~/.sdlc/install/workflow-filing.md` says. File no child tickets, because skills-planner decides the work with the User. When you revise an approved goal, also remove the goal and plan approval marks (`protocol:ticket.md`) and set it and its child tickets `draft`, as `~/.sdlc/install/workflow-skills.md`'s Skills approvals says.

## Retrospective notes

While you work, note in your ticket's retrospective notes file, with evidence, your answers to these questions:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report as `~/.sdlc/install/workflow-filing.md` says. Suggest the User approve the goal, which the Managing Intelligence records with the goal approval mark (`protocol:ticket.md`), then skills-planner.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Skills ticket body

`## Goal`: what the User wants to achieve. Leave out which skills change and how, because skills-planner settles that with the User.
