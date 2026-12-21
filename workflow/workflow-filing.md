# SDLC workflow: classifying and filing tickets

## Classifying work

Classify each request before intake, because each kind has its own flow. First hand work a `setting:related_projects` scope file places in another Project to that Project, unfiled. Then ask whether the work is code or skills, the plain-English text Wording work covers (`~/.sdlc/install/workflow.md`'s Terms). Work that can be treated as skills is a Skills ticket (write-skills): it is done mostly by writing or changing skills, even with a little code, whether it fixes a defect, makes a small change or adds something new, because the other flows are built for code. Ask the User when that is unclear. A Bug or Tweak already filed stays in its flow even when its fix is wording, because fix-bug and build-tweak handle Wording work. Work on code is a Bug, a Tweak or an Idea, and an Idea may still change skills as part of its work:

- A Bug is behaviour that differs from what the product should do (write-bug).
- A Tweak is a user-visible change in one area whose behaviour the User, or the program manager as below, has specified, whatever its risk or the tests and checks it updates, because the Tweak flow handles those (write-tweak).
- An Idea reaches past one area or needs a design decision: a choice of behaviour the User, or the program manager as below, hasn't made (write-idea). A behaviour the User only suggests leaves that choice unmade, so the request is an Idea.

Unless the User says otherwise, a request that could be a Tweak or an Idea is a Tweak, because the Tweak flow makes it an Idea if a design decision or growth past one area appears, and an Idea needs more of the User's approvals. Before launching write-idea or write-tweak for new work, check what the Project already has for that need, settle with the User its kind, for a Tweak that its behaviour is required, whether it builds new or uses what exists and every other choice that changes scope, and give it the answers, so its first draft is the right one. Where `setting:program_manager` is set (not `none`), the program manager settles in the User's place whether work the User didn't ask for is a Tweak and, if so, these choices and any revision of them, because the User chose to hand it that work; work it doesn't settle as a Tweak goes to the User as above, because only the User scopes Ideas. A Tweak the User asked for keeps the scope the User stated, so ask the User only what they leave open.

## Filing tickets

write-idea, write-tweak, write-bug and write-skills each file one kind of ticket. These rules apply to all four, so each skill states only what differs for its kind.

**Take in.** Follow the intake's instructions for input it takes. Otherwise, for a new ticket, when `setting:intake_required` is `yes`, file nothing and return the input as `~/.sdlc/install/workflow-intake.md` says; else, or for a revision, work out the ticket with the Managing Intelligence.

**Classify.** Check the work against Classifying work and keep the choices settled under it. When it reads as another kind, or you would change a settled choice, ask the Managing Intelligence before filing, naming the rule, because the User, or the program manager as that rule says, owns scope. If it answers that the work is another kind, file nothing and suggest the skill that files it: write-idea for an Idea, write-tweak for a Tweak, write-bug for a Bug or write-skills for a Skills ticket. If a `setting:related_projects` scope file places the work in another Project, file nothing and report that Project.

**File.** Keep the link or path the input came from, unless it is chat (`~/.sdlc/install/workflow-intake.md`), as a Source Reference, through `protocol:ticket.md`, so later skills can read the original. Leave any proposal off the ticket, such as a fix or design the User suggests without requiring it, as `~/.sdlc/install/workflow-proposals.md`'s Proposals rule says, so it doesn't steer later skills.

**Revise.** Revise an Idea, Tweak or Skills ticket in place, as `~/.sdlc/install/workflow.md`'s Tickets carry the information says. Keep `## Artifacts` and sections other skills own, such as `## Plan`, `## Open`, `## Progress`, `## Review rounds`, `## Declined findings`, `## Guide exceptions` and `## Retrospective`. A revision of an approved Idea's or Tweak's scope, or refiling a Tweak or Skills ticket as an Idea, resets its approvals and status as `~/.sdlc/install/workflow-flows.md`'s Approvals and acceptance says, and a revision of an approved Skills ticket's goal as `~/.sdlc/install/workflow-skills.md`'s Skills approvals says.

**Report.** Report each ticket's ID and any proposal you left out, with its source.
