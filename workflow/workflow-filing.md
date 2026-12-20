# SDLC workflow: filing tickets

## Filing tickets

write-idea, write-tweak, write-bug and write-skills each file one kind of ticket. These rules apply to all four, so each skill states only what differs for its kind.

**Take in.** Follow the intake's instructions for input it takes. Otherwise, for a new ticket, when `setting:intake_required` is `yes`, file nothing and return the input as `~/.sdlc/install/workflow-intake.md` says; else, or for a revision, work out the ticket with the Managing Intelligence.

**Classify.** Check the work against `~/.sdlc/install/workflow-flows.md`'s Flows rule and keep the choices settled under it. When it reads as another kind, or you would change a settled choice, ask the Managing Intelligence before filing, naming the rule, because the User, or the program manager as that rule says, owns scope. If it answers that the work is another kind, file nothing and suggest the skill that files it: write-idea for an Idea, write-tweak for a Tweak, write-bug for a Bug or write-skills for a Skills ticket. If a `setting:related_projects` scope file places the work in another Project, file nothing and report that Project.

**File.** Keep the link or path the input came from, or a chat message's channel and timestamp or link as `~/.sdlc/install/workflow-intake.md` says, as a Source Reference, through `protocol:ticket.md`, so later skills can trace the original. Leave any proposal off the ticket, such as a fix or design the User suggests without requiring it, as `~/.sdlc/install/workflow.md`'s Proposals rule says, so it doesn't steer later skills.

**Revise.** Revise an Idea, Tweak or Skills ticket in place, so the body shows only the current direction, and link its history under `## Artifacts`, so it survives. Keep sections other skills own, such as `## Plan`, `## Progress`, `## Review rounds`, `## Declined findings`, `## Guide exceptions` and `## Retrospective notes`. A revision of an approved Idea's or Tweak's scope or an approved Skills ticket's goal, or refiling a Tweak or Skills ticket as an Idea, resets its approval and status as `~/.sdlc/install/workflow-flows.md`'s Approvals and acceptance says.

**Report.** Report each ticket's ID and any proposal you left out, with its source.
