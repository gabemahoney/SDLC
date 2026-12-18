---
name: write-epic
description: Break one draft Epic into Tasks and Subtasks
---

# write-epic

## Purpose

You break one Epic into Tasks and Subtasks for develop-epic, after write-plan or a round of idea-review. You revise existing work when the Epic's requirements change.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels, `~/.sdlc/install/workflow-checks.md` for Build Commands and checks and `~/.sdlc/install/workflow-reviews.md` for review findings.

## Input

An Epic ID.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), `protocol:launcher.md` and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Epic, Plan, all sibling Epics, existing Tasks and Subtasks, Idea and its Docs:** for requirements, decisions, Dependencies, scope and progress.
- **Guidance:** `guide:engineering-best-practices.md`, `guide:test-guide.md` and `guide:doc-writing-guide.md` for Task and Subtask planning in each affected code folder.

Also read the Project's code, tests and any linked Research tickets as the work needs.

## Gate

Run only when all of these are true:

- The Epic is `draft`. If it isn't, stop and report its status.
- Its Plan is `defined` or `active`, or the Epic is unpaused during an SRD revision, as `~/.sdlc/install/workflow-flows.md` defines it. If not, stop and suggest write-plan.

## Steps

1. **Write or revise the Tasks** as `draft`, using the Task template below. Leave out work another Epic already covers, so no work is planned twice.
   - If Tasks already exist, revise every affected Task from recorded progress and current requirements. Have planners revise its affected Subtasks, whatever their status. Include removing delivered functionality that the requirements withdraw, so the software will match them. Add new work, remove obsolete unimplemented work, and leave unaffected work as it is.

2. **Plan each draft Task's Subtasks.** Launch the planners the Task needs, described below. Each reads its part's code, tests or docs and writes its Subtasks as `draft`, so your context lasts through the Epic. A small Task in one area with no open design choice may run as build-tweak does, with one `code-writer` and one `code-review` (see `## Pipeline` in the Task template); have the `code-writer-planner` plan it, or write its Subtask yourself when the Epic already specifies it. A Task that changes only Wording work, as `~/.sdlc/install/workflow.md` defines it, and the docs it leaves wrong is planned and runs that way too, with `## Pipeline` saying `wording`, and gets no test or doc planner, because tests can't show wording is clear and its executor fixes the docs it leaves wrong; when a Guidance Document rule requires tests for it, or code that loads the text relies on what it changes, such as a format the code parses, make it `single executor` instead. Review all of the Task's Subtasks together for overlaps, gaps, order and file conflicts between testing Subtasks. Send edits back to the planner that wrote them. Set the Subtasks `defined` when they are right. When a planner reports a rule this Task sets up that later Tasks must follow, put it in each affected Task's `## Context`, so its executors and reviewers see it. Assign each draft Task a `thinking_level:<label>` tag using the Thinking Level guidance below, because develop-epic uses it for the Task's executors.
   - If planning raises a product question or conflicts with the SRD, ask the Managing Intelligence, because planning follows the defined requirements.

3. **Map coverage.** Under `## Coverage map` on the Epic, list each of its acceptance criteria and each requirement its `## Work` or `## Findings` names, each against the Task and the test level from `guide:test-guide.md` that covers it, or for work tests can't check, such as a wording or documentation Task, the review that does, because a hole found here costs less than one found in review. Plan work for any row left uncovered, and update the map whenever you revise the Tasks.

4. **Check the whole Epic with the `product-manager`.** Launch `product-manager` to review the saved Tasks and Subtasks and check the coverage map against them. Judge every finding under the shared rule and review again after significant revisions. Check the Quality checklist below.

5. **Finalize the Epic.** Re-check the Plan's Gate condition, because an SRD revision may have paused planning. Only once any `product-manager` findings you accepted are fixed and the Quality checklist passes, set draft Subtasks and Tasks `defined`, then the Epic `defined`.

## Child Agents

Start each planner fresh for each Task and reuse it for edits to its Subtasks, so it keeps its knowledge of the Task.

- **`code-writer-planner`:** Launch for each Task needing source code changes. Expect implementation Subtasks grounded in the code and engineering guidance.
- **`test-writer-planner`:** Launch for each Task needing tests, once any implementation Subtasks it needs are available. Expect `test-writer` Subtasks for the unit and integration coverage `guide:test-guide.md` requires and fixture planning. develop-epic's `test-review` checks test quality independently.
- **`doc-writer-planner`:** Launch for each Task affecting source, user-facing behaviour, installation, setup or documentation. Expect documentation Subtasks allowed by the doc-writing guide, or a reason none are needed. Skip it, recording the skip as `~/.sdlc/install/workflow-agents.md`'s Steps sized to the work says, when another Task's `## Work` already owns all of this Task's docs, because its run would write nothing.
- **`product-manager`:** Launch after saving the Epic's Tasks, Subtasks and coverage map. Expect an independent check that the work meets (and does not exceed) the requirements and is in proportion to them, including duplicated tests, with references and suggested fixes.

## Writes

- **Tasks:** children of the Epic in the Plans store. New and revised Tasks start `draft`. Each gets a `thinking_level:<label>` tag. Record Dependencies so execution follows the required order.
- **Subtasks:** planners, or you for a single-executor or wording Task, write them as `draft` children of their Tasks, using the planners' Subtask templates. You review them and set them `defined` in step 2. Record Dependencies so execution follows the required order.
- **Revised work:** reset affected Tasks and Subtasks to `draft`, even if previously `active` or `done`, so develop-epic executes the revised work. Have planners revise the Subtasks. Delete obsolete unimplemented work.
- **The Epic and its draft children:** set to `defined` in step 5. Record unfinished writing under `## Progress` on the Epic, so a later Run can resume it. Record repaired review findings under `## Progress`, and declined or unaddressed ones with reasons under `## Declined findings`, on the Task or Epic they concern.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the Epic's ID, and any `product-manager` findings left unaddressed with the reason.

Suggest develop-epic on this Epic once every Epic it depends on is `done` and merged.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Task template

- `## Context`: explain why the Task exists and what prerequisite work it assumes, and name what it serves: SRD requirements, Guidance Document rules, or in a Round Feedback Epic a PRD requirement or the teardown-worktree conflict it resolves, because develop-epic builds only work that approved requirements or guidance cover.
- `## Guide exceptions` (only when one applies): quote the matching entries from the Epic, so planning preserves approved departures from respected rules.
- `## Work`: state the work and affected code folders, following the SRD's decisions. When the Task changes existing behaviour, such as timing, defaults or outputs, name the change and tell its planners here to find the tests, docs, Wording work and code comments that rely on the old behaviour and give each needed update a Subtask, because planners read only their Task and these updates would otherwise surface only at the commit check or a later review.
- `## Dependencies`: name Tasks that must finish first and explain why.
- `## Pipeline` (only for a single-executor or wording Task): `single executor` and why, so develop-epic has one `code-writer` do its code, tests and docs and one `code-review` review them, or `wording`, so they do only its Wording work and the docs it leaves wrong.

Describe outcomes and constraints, leaving implementation detail to the executor. Name files and modules rather than code snippets or line numbers, because prerequisite work can change the code before execution.

The planners write Subtasks using their own Subtask templates.

## Writing guidance

Put testing after its implementation and documentation after its implementation and tests, so each checks the work it describes.

In a Round Feedback Epic, you may put independent fixes that would each fit fix-bug's Small or Wording pipeline in one Task, as many as you judge best, naming each in `## Work`, so develop-epic builds and reviews them once together; a Task of only wording fixes takes `## Pipeline` saying `wording`.

Follow the Guidance Documents when writing each Task and Subtask.

## Thinking Level guidance

A Task's tag sets how hard its `code-writer`, `test-writer` and `doc-writer` think, so match it to how hard the engineering or wording problem in that Task is and how bad a mistake would be:
- `low`: trivial, mechanical changes such as typo fixes or config values, where a mistake is obvious and easy to fix.
- `medium`: routine work that follows an established pattern, such as adding a field or a small, well-understood change.
- `high`: work that needs real design judgement, touches several modules, or changes behaviour other code relies on or instructions other files rely on or hand off to.
- `xhigh`: work where a mistake is serious or hard to spot, such as concurrency, security, data migrations or an interface between components.
- `max`: the hardest, highest-risk Tasks only, because it is the slowest.

When unsure between two levels, choose the higher one.

## Quality checklist

- [ ] The coverage map gives every acceptance criterion and requirement the Epic names a Task and a test level or review, and the Tasks follow the PRD, SRD and recorded Managing Intelligence decisions.
- [ ] Every planned change serves the requirements or applicable Guidance Documents, and its size fits the outcome.
- [ ] Each Task's `## Context` names what it serves, as the Task template says.
- [ ] Prerequisite and sibling Epic work is accounted for, and each Task has a coherent outcome, a bundled Task's being its listed fixes, and the Dependencies it needs.
- [ ] Each Subtask has `## Executor`, `## Context`, `## Work`, `## Key files` and `## Acceptance criteria`, with concrete paths in a named repo or code folder.
- [ ] Testing Subtasks identify fixture reuse and changes and avoid duplicate checks at the same level.
- [ ] Documentation work follows its implementation and tests and is allowed by the doc-writing guide.
- [ ] Every Task to execute has a Thinking Level suited to its complexity and risk.
- [ ] A revision covers every affected Task and Subtask, whatever its earlier status, and leaves it ready for develop-epic.
- [ ] The `product-manager` has checked the whole Epic's Tasks and Subtasks, or its skip is recorded, and every finding has been judged and accepted fixes applied.
