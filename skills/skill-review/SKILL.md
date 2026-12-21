---
name: skill-review
description: "Review the skills built for a Skills ticket, all together, for bad logic, wordy text, undefined terms, style breaches, contradictions and intent breaches, and return findings. Takes a Skills ticket ID."
---

# skill-review

## Purpose

You review the skills built for a Skills ticket, all together, and report what is wrong with them. You change no skill: you report your findings to whoever launched you, who decides which to fix.

## Loading SDLC

Read `~/.sdlc/install/workflow.md` first, for shared rules, settings and file locations, then the `skill-writing` skill, because its rules are the style you check and its Review with judgement section is how you review.

## Input

A Skills ticket ID, and word when the round is a later one.

## Required Reading

- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and `protocol:ticket.md`, for operations.
- **The Skills ticket:** its `## Goal`, for what the User asked for, its `## Plan` and child tickets, for what was to be built, its `## Worktrees`, for where the work is, and in a later round its `## Progress` and `## Declined findings`, for what was repaired and declined.
- **The skills:** in those worktrees, every file the plan labels new or changed, and every skill the map shows calling one or called by one, because a change right on its own lines can still break another skill.

## Gate

Run only when the Skills ticket is `active` and its `## Worktrees` records its worktrees, because you review built skills. Otherwise, stop and report what's missing.

## Steps

1. **Read the skills together.** Walk each flow in the map from end to end, following every call and hand-off as an Agent would.
2. **Check for:**
   - **Bad logic:** a skill calls, reads or hands off to something that doesn't exist or doesn't take what it is given, or a step no Agent could carry out.
   - **Wordy text:** sentences that repeat another or carry no rule or reason.
   - **Undefined terms:** a term used before it is defined, or one thing called by two names.
   - **Style breaches:** text that breaks a rule in `skill-writing`.
   - **Contradictions:** within a skill or between skills, unchanged ones included.
   - **Intent breaches:** places where the skills don't do what the `## Goal` asks, or leave out part of the plan.
3. **Report each finding** with its file and line, the text at fault, which check it fails and why, classed as `skill-writing` says. In a later round, check each fix and report what is still wrong or newly wrong, and any fault earlier rounds missed in what you read, marked missed earlier, because otherwise it reaches acceptance unreported, but don't re-raise a finding under `## Declined findings`, because it was already judged. When only nits remain, say so, so the review can end.

## Child Agents

None: you review alone, so one reader sees all the skills together.

## Writes

Only your retrospective notes: your findings go in your report.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report your findings, most serious first, or that none are left worth fixing.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
