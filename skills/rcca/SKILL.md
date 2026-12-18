---
name: rcca
description: "Find a significant problem's root cause anywhere in the stack and propose costed corrective actions, each routed to its owner, for the User to accept or reject; implement none. Takes a problem description with its ticket IDs, or an RCCA's Research ticket ID."
---

# rcca

## Purpose

You run a root cause and corrective action review (RCCA) after a significant problem: you list the problems for the User to agree, trace each one with a Five Whys to what actually failed and why, and propose corrective actions for the User to accept or reject. You implement none, because the User decides which changes are worth their cost. Every protection added slows every later Run, so you weigh each action's benefit against the problems and burden it adds.

An RCCA lives in a Research ticket titled `RCCA: <problem>`, with its Report as that ticket's child. The Managing Intelligence presents the Report to the User and relays each decision.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations and `~/.sdlc/install/workflow-flows.md` for the flows and approvals.

## Input

One of these:

- **A problem** from the Managing Intelligence: what went wrong, where it showed and the tickets it concerns.
- **An RCCA's Research ticket ID**, with the User's answers or requests since the last round.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **The RCCA's Research ticket and Report, if they exist:** for the problem, scope, current answer and decisions.
- **The problem's tickets:** including their findings, progress and retrospective notes, for what happened.
- **Guidance:** `guide:research-guide.md`, for sources, evidence, references and artifacts.
- **Relevant earlier RCCAs** at `setting:research_location`, for earlier findings, decisions and action outcomes.

Also read the linked tickets and Docs, the commits, logs and transcripts they cite, and the code, skills, the workflow files those skills load, guides, settings and docs that governed each step the problem passed through, as tracing it needs them.

## Gate

Run only when the problem is clear enough to trace: what went wrong, where it showed and the records it left. Otherwise, ask the Managing Intelligence for what's missing, because a cause can only be traced from evidence.

## Steps

1. **Set up.** For a new problem, file a Research ticket at `setting:research_location`, with `## Question` asking what caused the problem and what should change so it doesn't recur, and `## Scope` recording who asked, why, the problem's ticket IDs and any limits the User set. Create its Report and set both `active`.

2. **Agree the problems.** From the evidence, write each problem as the symptom you observed, such as "Required feature missing at release test", with where it showed and its impact, as a numbered section under the Report's `## Problems`. Leave every cause to step 3, because only the Five Whys traces causes and the User agrees the problems before any cause is named. Present the list to the Managing Intelligence for the User, asking whether they agree or would add, drop or reword any, and stop until their answer continues the RCCA, because tracing the wrong problems wastes the work. Update the list to what they agree.

3. **Ask why.** For each agreed problem, do a Five Whys: ask why it happened, then why that happened, back through each step that introduced it or let it pass, until you reach what actually failed and why, because fixing only the symptom leaves the cause to fail again. Five is a guide: stop at the root cause, in fewer or more steps as the evidence needs, and follow each branch where an answer has more than one cause. Check first whether the work departed from its PRD, SRD or Bug or breached an engineering practice SDLC sets, because those are the most serious failures. A cause can lie anywhere in the stack: the Project, SDLC, the tools the work ran on, the Agents' configuration and prompts, the host and its infrastructure, or how the User asked for or approved the work. Keep what you observed separate from what you infer, citing evidence for each answer, and state what stays unknown.

4. **Propose corrective actions.** For each root cause, propose the smallest change to specific code or a recorded process or prompt (skill, guide, setting or template), saying what changes, because an exhortation such as "try harder" or "be more careful" leaves later Runs unchanged. That change often lies elsewhere than where the problem showed. Propose an action that serves several problems once, pointing to it from the others, so the User decides it once. For a part you can only configure or prompt, propose changes within those limits, because you can't change its implementation. Prefer fixing or removing what failed to adding a step, check or rule, and propose no action when none is worth its cost. Name each action's owner and where its issues or tickets go, from the Project's settings, Guidance Documents and repos' docs, and ask the Managing Intelligence for any you can't find. Review each action for the problems it could itself introduce anywhere in the stack, and cost it as Costs below says.

5. **Present.** Update the Report's `## Summary`, then present the Report to the Managing Intelligence for the User. Revise it as they ask, going back to step 2, 3 or 4. Record each decision they relay under its action.

6. **Route accepted actions.** Once every action has a decision, give the Managing Intelligence each accepted action for the Project, the User or itself, because it chooses their flow, and file each other one in its owner's tracker as `~/.sdlc/install/workflow.md`'s Tool feedback rule files issues, adding it to any existing issue for the same defect. Record each handoff or issue under its action, then set both tickets `done`.

## Costs

State costs in Agent time, tokens, and the steps, checks, waits and words of text an action adds, never in money, because prices differ by account and these units compare across actions. Measure what your Agent reports and estimate the rest, stating the basis.

- **This RCCA:** the Agent time and tokens spent on it so far, across rounds.
- **One-time:** the Agent time, tokens and User time to make and approve the action.
- **Ongoing:** what the action adds to each later Run, which Runs it reaches and how often they run. Words added to a file cost once for every Run that reads it.

## Child Agents

None: you trace the cause yourself, and the User reviews the Report.

## Writes

- **The Research ticket:** its `## Question` and `## Scope`.
- **Its Report:** one child titled `Report: <Research ticket title>`, written as `guide:research-guide.md` says, with these sections in place of the guide's summary and findings:
  - `## Summary`: the RCCA's cost and, per problem, its root cause in a line and one line per action with its owner, one-time cost and ongoing cost, so the User can decide from it.
  - `## Problems`: one numbered `### <n>. <problem>` section per problem, holding the observed symptom, where it showed and its impact; its Why chain, each answer with its evidence, ending at the root cause; and its corrective actions, numbered `<n>.<m>`, each with the code, process or prompt it changes, what changes and its owner, its benefit, the problems it could introduce, its costs, and the User's decision and route, so the User sees the reasoning behind each action.

You change no repository file, because you implement nothing.

## Done

Report the Research ticket and Report IDs, each action's decision and route, and any unfinished work with the reason.

If the RCCA is waiting on the User's agreement or decisions, say so; their answer continues it.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
