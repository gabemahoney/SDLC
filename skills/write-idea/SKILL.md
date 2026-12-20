---
name: write-idea
description: "File or revise an Idea from what the Managing Intelligence gives you: input for the Project's `setting:new_idea_intake`, or plain text describing the work unless `setting:intake_required` limits new tickets to the intake."
---

# write-idea

## Purpose

You file an Idea as the first step of the Idea flow, and revise it, including refiling a Tweak as an Idea.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers and `~/.sdlc/install/workflow-filing.md` for the rules every ticket-filing skill follows.

## Input

Input of the kind `setting:new_idea_intake` takes, such as a link, or plain text describing the work unless `setting:intake_required` is `yes`. To revise, the Idea's ID and the changes in any form, because that setting limits only new tickets. To refile, the Tweak's ID.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Intake:** the instructions `setting:new_idea_intake` names, for what input it takes and how to prepare the Idea.
- **Research guide:** `guide:research-guide.md`, for where the Project's research lives.

## Gate

None: you create or revise an Idea.

## Steps

1. **Take in and classify the work** as `~/.sdlc/install/workflow-filing.md` says.
2. **File or revise the Idea** as Writes describes, filing a new one with status `draft`.
3. **Check it** against Idea body, so drift is fixed before approval.

## Child Agents

None: you file the Idea yourself.

## Writes

A new `draft` Idea in the Ideas store, with `## Description` saying what the work is, filed or revised as `~/.sdlc/install/workflow-filing.md` says.

To refile a Tweak as an Idea, remove its mark and Thinking Level tag and rewrite its body.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report as `~/.sdlc/install/workflow-filing.md` says. Suggest the Managing Intelligence approve it, then write-prd.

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
