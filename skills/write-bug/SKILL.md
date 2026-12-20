---
name: write-bug
description: "File a new Bug from what the Managing Intelligence gives you: input for the Project's `setting:new_bug_intake`, or plain text describing the defect unless `setting:intake_required` is `yes`."
---

# write-bug

## Purpose

You record a new defect report as a Bug for define-bug to complete and validate.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers and `~/.sdlc/install/workflow-filing.md` for the rules every ticket-filing skill follows.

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

1. **Take in and classify the report** as `~/.sdlc/install/workflow-filing.md` says.
2. **Check the docs.** When they describe the reported behaviour as intended, report those docs in place of a Bug, because the behaviour is intended.
3. **File the Bug** with status `draft` as Writes describes, grouping defects as `~/.sdlc/install/workflow-flows.md`'s Bug flow says.

## Child Agents

None: you file the Bug yourself.

## Writes

Each new Bug in the Bugs store, status `draft`, with `## Report` holding whatever `guide:bug-writing-guide.md` says a report contains. File it as `~/.sdlc/install/workflow-filing.md` says.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report as `~/.sdlc/install/workflow-filing.md` says, or the docs that describe the behaviour as intended. Suggest define-bug for each Bug.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
