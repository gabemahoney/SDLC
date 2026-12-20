---
name: write-bug
description: "File a new Bug from what the Managing Intelligence gives you: input for the Project's `setting:new_bug_intake`, or plain text describing the defect unless `setting:intake_required` is `yes`."
---

# write-bug

## Purpose

You record a new defect report as a Bug for define-bug to complete and validate.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals and `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers.

## Input

Whatever the Managing Intelligence gives you about the defect: input of the kind `setting:new_bug_intake` takes, such as a link, or plain text describing it unless `setting:intake_required` is `yes`.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Intake:** the instructions `setting:new_bug_intake` names, for what input it takes and how to prepare the Bug.
- **Guidance:** `guide:bug-writing-guide.md`, for the report format.
- **Documentation:** the Project's docs that cover the reported behaviour, for whether it is intended.

## Gate

None: you create a new ticket.

## Steps

1. **Take in the report.** If the input is the kind the intake takes, follow the intake's instructions. Otherwise, when `setting:intake_required` is `yes`, file nothing and return the input as `~/.sdlc/install/workflow-intake.md` says; else work out the report with the Managing Intelligence however you judge best.
2. **Classify it.** If `~/.sdlc/install/workflow-flows.md`'s Flows rule makes it an Idea or Tweak, file nothing and suggest write-idea or write-tweak. When the docs describe the reported behaviour as intended, report those docs in place of a Bug, because the behaviour is intended. If a `setting:related_projects` scope file places it in another Project, file nothing and report that Project.
3. **File the Bug** with status `draft` as Writes describes, grouping defects as `~/.sdlc/install/workflow-flows.md`'s Bug flow says.

## Child Agents

None: you file the Bug yourself.

## Writes

Each new Bug in the Bugs store, status `draft`, with `## Report` holding whatever `guide:bug-writing-guide.md` says a report contains. Keep the link or path the input came from, or a chat message's quoted words as `~/.sdlc/install/workflow-intake.md` says, as a Source Reference, through `protocol:ticket.md`, so define-bug can read the original. Leave any proposal off the Bug, such as a fix the User suggests without requiring it, as `~/.sdlc/install/workflow.md`'s Proposals rule says, so it doesn't steer define-bug or fix-bug.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report each Bug's ID and any proposal, with its source, or the docs that describe the behaviour as intended. Suggest define-bug for each Bug.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
