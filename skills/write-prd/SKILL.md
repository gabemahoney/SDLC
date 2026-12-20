---
name: write-prd
description: "Write or revise an Idea's Product Requirements Document (PRD) from its context, an interview, and findings and change requests recorded on its tickets."
---

# write-prd

## Purpose

You follow write-idea and write the product requirements for write-srd and planning.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers, `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels and `~/.sdlc/install/workflow-reviews.md` for review findings.

## Input

An Idea ID.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), `protocol:launcher.md` and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Idea and its existing Docs:** for requirements and existing PRD and SRD context.
- **Template:** `setting:prd_template`, for PRD structure.
- **Resolvers:** the files selected as `~/.sdlc/install/workflow-intake.md` says, for source instructions and prerequisites, so optional custom mappings and shipped Resolvers work alike.

Also read the Project's code, tests and any linked Research tickets as the work needs.

## Gate

A revision that adds scope the Idea doesn't describe stops and returns to the Managing Intelligence, who has write-idea revise it and approves the revision first, because the approved Idea bounds the PRD.

## Steps

1. **Gather requirements** from the Idea, existing Docs and recorded change requests. Leave any proposal from these, the interview or Source References out of the PRD and `srd-leads.md`, as `~/.sdlc/install/workflow.md`'s Proposals rule says, because you compare your draft with it in step 5 and write-srd compares its design.

2. **Interview the Managing Intelligence.** Settle the problem, outcomes, acceptance criteria, boundaries, edge cases, errors, UI/UX, performance, security and dependencies as the Idea needs. Establish users, operators and deployment constraints that affect the product. Follow dependent decisions only where they change product behaviour. Look up facts; ask the Managing Intelligence for decisions. Finish when they confirm the shared understanding; decisions they leave unresolved become Open Questions.

3. **Write or revise the PRD** using the body sections in `setting:prd_template` and the craft guidance below.

4. **Review the whole draft** for succinctness, product requirements, dropped ideas and the Quality checklist, in that order. Repeat all four checks after changes until a full round changes nothing, so revisions receive the same scrutiny as a first draft.
   - Fold changes into the affected requirements so readers find one current account. Cut superseded text and padding while preserving current requirements, acceptance criteria, supplied edge cases and Managing Intelligence decisions. Only acceptance criteria and summaries may repeat behaviour.
   - State what people need from the product; software design belongs in the SRD.
   - Mention a dropped idea, including a requirement a revision removes, only under the PRD's `## Progress` or `## Declined findings` or in a history file linked under its `## Artifacts`, never elsewhere, Non-Goals and Open Questions included, because the User said "never include things we dropped". Non-Goals hold only things a reader might expect that aren't in scope.

5. **Save the PRD** as `draft`, as described under Writes. Then read the Source References, letting the Idea's approved text win where one conflicts, as `~/.sdlc/install/workflow.md`'s Source Reference term says, and take any proposal, as its Proposals rule says. Record how a proposal's behaviour compares with yours under the PRD's `## Progress`, leaving out its design, because write-srd reads the PRD before taking it. Fold any change in through steps 3 and 4, then save again.

6. **Review the PRD with `req-review`.** Fix each respected-rule conflict in the Doc, or take one you keep to the Managing Intelligence as a major finding for the User, because only the User may waive the rule. Judge other findings: fix them, decline minor findings that break no respected rule with reasons, or take product questions to the Managing Intelligence. Record each design lead you accept as one line on what's open in `srd-leads.md`, attached to the PRD through `protocol:ticket.md` and linked under the PRD's `## Artifacts`, because you own the PRD record. write-srd settles each lead, so the PRD text and Idea stay free of design. Expect many PRD findings to need product decisions. Save revisions and review again while the remaining findings are worth another round. Then hand the PRD to the Managing Intelligence for approval, reporting declined findings with their reasons.

## Child Agents

- **`req-review`:** Launch after writing or revising the PRD. Expect findings with references and suggested fixes, or none.

## Writes

Record each waiver of a respected rule once under `## Guide exceptions` on the PRD, stating the rule, what the spec does instead, why and the User's approval, quoted with its date, so later work preserves the decision.

State behaviour the Idea leaves unchanged as a requirement, not a question for the User. Name the User as decider only for a choice that changes what users or callers get, and give that question enough context to answer without reading the PRD: what changes and the options.

Record the User's answer to an Open Question that names the User as decider under that question, quoted with its date and leaving out any proposal, as `~/.sdlc/install/workflow.md`'s Proposals rule says, and keep both, except as step 4 says for a dropped idea, because write-srd's Gate checks them.

Create or update the Idea's Doc titled `PRD`. Set it `draft` because a new or revised PRD needs approval. Record repaired review findings and any proposal comparison under `## Progress`, and declined or unaddressed ones with their reasons under `## Declined findings`, on the PRD.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the PRD's ID, anything left unaddressed with the reason, and each proposal you left out, with its source.

The PRD remains `draft` and awaits the Managing Intelligence's approval. The Managing Intelligence sets it `defined` on approval. If the Idea has an SRD, suggest write-srd's revision next and no build work before it, as `~/.sdlc/install/workflow-flows.md`'s SRD revisions rule says.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Style rules

- **Plain English.** Use short sentences, bullet lists and short paragraphs.
- **Only what the input states.** Include only requirements and guards against real harm grounded in the context and interview answers.
- **No false precision.** Give a number only when the Managing Intelligence states one or confirms it is a real limit, because the SRD must meet it exactly. Otherwise state the need and how it will be judged. If the Managing Intelligence can't say how a need will be judged, make it an Open Question.
- **Requirements, not solutions.** State the user's problem and needed outcome; leave the design open.
  Bad: “Add a red Retry button that calls the retry endpoint.” Good: “Customers can retry a failed payment. An order is charged at most once.”
- **Conversational wording.** Use direct statements without requirement numbers. Use user stories when actor, goal and benefit add clarity.
- **Consistent terms.** Write each defined term in Title Case wherever it appears, and briefly explain it at its first use. Never use a synonym for a defined term.

## Quality checklist

If an Open Question stops a check below from passing, say so in your report and mark that check incomplete.

- [ ] The problem statement names who has the problem and why it matters to them.
- [ ] Every requirement is user-facing product behaviour; nothing describes code, components or data structures.
- [ ] Only the places step 4 names mention a dropped idea or removed requirement, and each Non-Goal is something a reader might expect that isn't in scope.
- [ ] Supplied edge cases and error scenarios have expected behaviours.
- [ ] Each requirement states one testable obligation, serves a stated need and has an acceptance check.
- [ ] Supplied priorities and trade-offs are explicit.
- [ ] Acceptance criteria specify observable outcomes, and the conditions and measures that matter.
- [ ] Sections agree with each other.
- [ ] An Agent can implement the resolved requirements without inventing product decisions.

## What not to include

- Leave out time estimates and scheduling.
- Leave out deferred features and follow-up work.
