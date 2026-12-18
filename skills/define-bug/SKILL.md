---
name: define-bug
description: "Check a draft Bug, or re-check a defined one, against the docs and reproduce it to confirm it's a real defect, record how to reproduce it, and mark it defined or invalid. Takes a Bug ID."
---

# define-bug

## Purpose

You check a reported Bug is a real defect rather than intended behaviour, reproduce it, and record how you reproduced it so fix-bug can rerun it.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers and `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels. When reproducing needs a build or tests, also read `~/.sdlc/install/workflow-checks.md` for Build Commands and checks.

## Input

A Bug ID.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Bug and its Dependencies:** for readiness, the report, validation, reproduction and decisions.
- **Guidance:** `guide:bug-writing-guide.md`, for the report, `guide:build-commands.md` when reproducing needs a build or tests, and `guide:test-guide.md` when sizing a flaky test.

- **Documentation:** the Project's user and internal docs, such as its README, `docs/`, architecture docs and the PRDs and SRDs behind the feature, for its intended behaviour.

Also read linked Research as needed, and only the code and tests the reported behaviour runs through, because everything you read stays in your context. Read any Source References through the selection `~/.sdlc/install/workflow-intake.md` describes, so validation uses custom mappings when set and shipped Resolvers otherwise, but only after recording what steps 1 and 2 found, as `~/.sdlc/install/workflow.md`'s Proposals rule says, because one may hold a proposal.

## Gate

Run only when all of these are true:

- The Bug is `draft`, or `defined` and sent back by the Managing Intelligence for re-validation against current main, because fix-bug hasn't started it and main may have fixed or changed it. Otherwise, stop and report its status.
- Every ticket the Bug depends on is `done`, so validation uses the completed prerequisites. If any isn't, stop and report the blocking ticket IDs.

## Steps

1. **Check the expected behaviour.** Compare the report's expected result with what the Project's user and internal docs say the software should do, because behaviour the docs describe as a design choice isn't a Bug. If they show the reported behaviour is intended, it is `invalid` (step 4), citing the docs, even against a Managing Intelligence decision, which can clarify behaviour but not override a respected rule; report that changing it needs a Tweak or Idea, which only the User approves. Record under `## Validation` each User direction you find, with its source: an outcome, constraint or stated requirement, never a proposal, which you leave off the Bug and report, as `~/.sdlc/install/workflow.md`'s Proposals rule says. Take a conflict with one, or one routing the fix through a PRD, SRD or Formal Model, to the Managing Intelligence for the User, as `~/.sdlc/install/workflow.md`'s Respected rules says; the Managing Intelligence routes the answer through the Flows. The Managing Intelligence settles expected behaviour the docs leave unclear.

2. **Reproduce the Bug** in the main checkouts, at the boundary where the real interaction happens and in the environment the Bug reports, because an isolated component test or a cleaner environment can miss the reported failure. Put scratch scripts and inputs in `<Project Folder>/.scratch/<Bug ID>/`, so tracked repository files stay unchanged; build output in the checkouts is fine. If reproducing it would need tracked repository files edited, use source evidence instead, citing the code and why it proves the conclusion. Record what ran and what it showed, keeping what you saw separate from what you infer. Size a suspected flaky test by running it the number of times `guide:test-guide.md` sets, or 50 times when it sets none, matching the default test guide, in the Project's configured check environment where `guide:build-commands.md` runs its tests, and record the run count, environment, failure rate and conditions of each failure under `## Reproduction`, so every flake is measured the same way and fix-bug can repeat the measurement. If a `setting:related_projects` scope file places its cause or fix in another Project, record why under `## Reproduction`, set or leave the Bug `draft` and report that Project in place of steps 3 and 4.

3. **Write up the report** using `guide:bug-writing-guide.md`, from the original report and what you found, leaving out any proposal, so fix-bug has one current account of the defect. Keep its defects grouped as `~/.sdlc/install/workflow-flows.md`'s Bug flow says, and suggest any split to the Managing Intelligence, because you update only this Bug.

4. **Record the outcome** using the Bug sections below, once you have read its Source References and run step 1's direction check on any User direction found only there.
   - Waiting on the User as step 1 says, whatever else holds, or inconclusive: set or leave it `draft`, so fix-bug can't start on it, record what you couldn't establish, and ask the Managing Intelligence for guidance.
   - Confirmed by reproduction, source evidence or the Managing Intelligence's decision: set its Thinking Level tag (below), then set it `defined` for fix-bug.
   - The docs, evidence or a Managing Intelligence decision establish that the behaviour is intended or cannot happen: set `invalid`, with the reason.

## Child Agents

None: you validate the Bug yourself.

## Writes

Update the Bug in the Bugs store, setting its status as the Steps describe:

- `## Report`: the current write-up, holding whatever `guide:bug-writing-guide.md` says a report contains.
- `## Validation`: evidence, conclusion and anything you couldn't establish.
- `## Reproduction`: commands or scripts, inputs, setup, the environment they ran in, the code revision, and the expected and observed results, so fix-bug can rerun the reported scenario. Include each repo's main checkout path for the repos the reproduction touched and the repos the fix is likely to change, and the code at fault as `file:line` if you found it, so fix-bug can set up their worktrees and size the fix. If it cannot run, say why.
- `## Decisions`: the Managing Intelligence's decisions.

Before you finish, attach any script or input fix-bug needs to rerun the reproduction to the Bug, through `protocol:ticket.md`, and point `## Reproduction` at the attached copies, then delete the scratch files you made there.

Set or replace `thinking_level:<label>` when confirming the Bug, because it helps choose fix-bug's pipeline and sets how hard its `code-writer`, `test-writer` and `doc-writer` think. Use `medium` or `high`, never below `medium`, because even a small fix goes through reproduction and review. Match it to how hard the fix is and how bad a mistake would be:
- `medium`: routine fixes in one place that follow an established pattern, including trivial ones such as wording or a config value.
- `high`: fixes that need real design judgement, touch several modules, change behavior other code relies on, or risk a serious or hard-to-spot mistake, such as concurrency, security or data corruption.

When unsure between two levels, choose the higher one.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the Bug's ID, status, unresolved work with reasons, what `## Validation` couldn't establish, so the Managing Intelligence sees its gaps, and each proposal you left out, with its source.

- If it's `defined`, suggest fix-bug.
- If it's still `draft`, report what is needed to settle it.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
