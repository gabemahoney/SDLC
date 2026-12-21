---
name: develop-epic
description: "Build, review and commit one Epic's Tasks and pass its integration gate."
---

# develop-epic

## Purpose

You coordinate an Epic's implementation, review and integration, then hand it back to the Managing Intelligence.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-worktrees.md` for worktrees and merges, `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels, `~/.sdlc/install/workflow-checks.md` for Build Commands and checks and `~/.sdlc/install/workflow-reviews.md` for review findings.

## Input

An Epic ID.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), `protocol:launcher.md` and the Ticket System Protocol File selected by `setting:ticket_system`, for operations.
- **Epic, Tasks, Subtasks, Plan, sibling Epics, Idea and its Docs:** for requirements, decisions, Dependencies, unfinished work and Plan completion. The Epic's `## Worktrees` while they exist, or else the Plan's, says where you and your Child Agents work.
- **Guidance:** `guide:engineering-best-practices.md`, `guide:test-guide.md`, `guide:doc-writing-guide.md`, `guide:build-commands.md` and `guide:release-guide.md` for implementation, reviews, checks and commits in each affected repo.

Also read any linked Research tickets as the work needs. Leave the Project's code and tests to your Child Agents, as `~/.sdlc/install/workflow-agents.md`'s Context rule says.

## Gate

Run only when all of these are true:

- The Epic is `defined` or `active`, or is `done` and needs only step 3's Plan check or merge again. Otherwise, stop and suggest write-epic.
- Every Epic it depends on is `done` and merged. Otherwise, stop and report the unfinished Dependency.
- Its Plan is `defined` or `active`, or is `done` for a completed Epic's handoff or merge, or the Epic is unpaused during an SRD revision, as `~/.sdlc/install/workflow-flows.md` defines it. Otherwise, stop and suggest write-plan.
- The PRD and SRD are `defined`, except the SRD for an unpaused Epic, because execution follows approved requirements. Otherwise, stop and return them to the Managing Intelligence.
- The `## Worktrees` you work from covers every repo this Epic changes, so nothing is committed on its base branch. Otherwise, stop and suggest configure-worktree.
- The Epic has planned Tasks with Subtasks. Unfinished ones are `defined` or `active`, except `draft` fix Tasks and Subtasks whose planning you resume before execution so interrupted repairs can continue. Otherwise, stop and suggest write-epic.
- Every Task names what it serves, as write-epic's Task template says, because work outside the approved requirements and guidance bypassed their review. Otherwise, add the names to the Task's `## Context` from its Epic's `## Work` or `## Findings`, because you own Task records and write-epic runs only on `draft` Epics; if the Epic names none, stop and ask the Managing Intelligence.

## Steps

1. **Start or resume.** For a completed Epic that needs only the Plan check, go to step 3's Plan check. Otherwise, set the Idea, Plan and Epic `active`, leaving the Plan `draft` during an SRD revision.

2. **Complete Tasks in Dependency order, one at a time.** Update stale instructions, set the Task `active` and follow the Task pipeline until Subtasks are `done` and accepted findings are fixed.

   **Run the commit check yourself** for every code folder the Task changed, as `~/.sdlc/install/workflow-checks.md`'s Checks rule says. Commit and set the Task `done` only when it passes, so every commit leaves working code.

   **Run the full suites in the background.** When a Task that changed code commits and no full run is in progress, start the full run's suites that run outside the session on a snapshot or clean checkout of that commit, so later edits don't change what it tests. Record each job's ID, commit and Build Commands' blocking wait under `## Progress` on the Epic, and begin the next Task without waiting, so breakage surfaces before much builds on it. Between steps, check without waiting whether the run has ended. When it has, read only failures, move the result and commit to `## Checks`, clear its `## Progress` entry, route failures as the Integration gate does, and start the next run if a newer commit exists. Never wait for a run at a Task commit, because the Integration gate is where you wait. A resuming Run checks any recorded run first. Suites that run only in the session wait for the gate.

3. **Finish the Epic.** With its own worktrees, first merge the Idea's branches in and rerun step 2's commit checks, fixing any conflict or failure in a fix Task, created `draft` as Writes says. Pass the Integration gate, then launch `product-manager`. Handle findings as Handling Reviewer Feedback describes. Complete accepted findings as fix Tasks through step 2 and pass the Integration gate again. Set the Epic `done` once its Tasks, accepted findings and gate are complete. Then, before reporting, run the Plan check: reread the sibling Epics and set the Plan `done` if every Epic is `done`, except during an SRD revision, because idea-review runs only on a `done` Plan and a parallel Epic may have finished while you worked.

## Child Agents

Use the Task pipeline and Integration gate for sequencing. Before sending an executor or your helper a repair, reopen each `done` Subtask the repair concerns: list the repair under that Subtask's `## Open` and set it `active`, so the Child Agent's Gate admits it. The Child Agent makes the repair, leaves the item and sets the Subtask `done` again; delete the item once its reviewer accepts the repair, before sending that Child Agent another repair or committing the Task, so `## Open` lists only repairs awaiting review. Reopen only Subtasks of a Task not yet committed, because each Task gets one commit; send any other repair through a fix Task.

Start each executor fresh for each Task and reuse it for that Task's fix rounds, so it keeps its knowledge. Reviewers start and are retained as `~/.sdlc/install/workflow-agents.md`'s Child Agents rule says.

- **`code-writer`:** Launch for source changes, including integration fixes. Expect implementation, targeted checks, deviations and effects on design or documentation.
- **`test-writer`:** Launch one per testing Subtask, in parallel. Use them for integration failures in tests. Expect unit and integration tests, fixtures, repairs, gaps and only targeted checks on its own work following `guide:test-guide.md`, because you run the commit checks and full suites.
- **`doc-writer`:** Launch when documentation is affected. Expect updates following `guide:doc-writing-guide.md` and implementation gaps.
- **`code-review`:** Launch after source changes. Expect correctness and engineering findings with references and suggested fixes.
- **`test-review`:** Launch after unit or integration test changes. Expect quality, coverage and duplication findings across the suite.
- **`doc-review`:** Launch after documentation changes. Expect findings on complete touched documents and missing or outdated documentation.
- **`product-manager`:** Launch after a Task's executors and reviewers, after fixes affecting behaviour and after the Epic's Integration gate. Expect requirements, scope and proportion findings, including incomplete work and Managing Intelligence decisions needed.

## Writes

- **Idea, Plan and Epic:** set statuses in steps 1 and 3. Keep the current Task, phase, checkout paths and the running full run's jobs under `## Progress` and integration evidence, including background run results, under `## Checks` on the Epic.
- **Tasks and Subtasks:** add the names of what a Task serves to its `## Context` when the Gate finds them missing. Update stale instructions and set Task statuses in step 2. Executors set assigned Subtasks `active`, then `done`; you set a `done` Subtask back to `active` only to reopen it for a repair, as Child Agents describes. Record executor IDs, skills, testing assignments, Thinking Levels, checks and commits under `## Progress` on the Task so another Run can continue.
- **Fix Tasks:** create Epic children for full-run failures and accepted final product findings. Start Tasks and repair Subtasks `draft`, then set them `defined` when planned. Use `## Context`, `## Work`, `## Dependencies` and, where it fits, `## Pipeline`, as write-epic's Task template says, for each Task's purpose, changes, prerequisites and pipeline, naming in `## Context` what the Task or Epic it repairs serves, so a re-run passes the Gate. Set a complexity-appropriate `thinking_level:<label>` tag. You may bundle fixes that fit fix-bug's Small or Wording pipeline into one Task, as write-epic's Writing guidance describes. Use `## Executor`, `## Context`, `## Work`, `## Key files` and `## Acceptance criteria` for each Subtask's owner, preconditions, work, paths and completion checks. Include required coverage and affected docs so repairs receive the original work's checks.

## Retrospective notes

While you work, note in your ticket's retrospective notes file, with evidence, your answers to these questions:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the Epic's ID and unaddressed findings with reasons.

- If you stopped at a Task boundary, suggest re-running develop-epic on this Epic.
- If you stopped for a Bug filed against a failing test, suggest re-running develop-epic once its fix reaches the Epic's branch, because the gate waits for the suite to pass.
- For a `done` Epic with its own worktrees, ask the Managing Intelligence to merge it.
- For remaining Epics, suggest write-epic if `draft`, otherwise develop-epic.
- For a completed Plan, suggest idea-review.
- During an SRD revision, suggest write-plan once the SRD is approved, because only write-plan ends the revision.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Handling Reviewer Feedback

For each finding from code-review, test-review, doc-review or product-manager:

- **Fix it:** return it to the executor that owns the files, or to your helper, as `~/.sdlc/install/workflow-agents.md`'s Child Agents rule says.
- **Decline it:** use your judgement to decline findings that are minor or trivial and break no respected rule, and record each one with its reason under `## Declined findings` on the Task or Epic and in the Done report, so the Managing Intelligence sees what was left.
- **Ask the Managing Intelligence:** for product questions or conflicts with the PRD or SRD, because those are their approved decisions.

## Task pipeline

Run code-writer; code-review and test-writer in parallel; test-review and doc-writer in parallel; then doc-review, followed by product-manager so it sees the combined result. A Task whose `## Pipeline` says `single executor` or `wording` runs one code-writer, then one code-review; if its real diff, or a test its code-writer reports or the commit check shows must change or be added, shows the shape fits or doesn't, change `## Pipeline`, giving the reason (a `wording` Task whose only other change is tests that read its text, that a Guidance Document rule requires, or that code loading the text relies on becomes `single executor`, whatever its size), and reassign its unfinished Subtasks to match before relaunching executors. Run checks before each review as the Checks rule says.

Keep testing Subtasks from editing the same file so their writers can work in parallel. Tests that share a helper the Task changes go in one Subtask.

In a Task of bundled fixes, have reviewers name the fix each finding concerns, so repairs reach the right fix's Subtask. Group accepted findings into repair rounds, as Handling Reviewer Feedback describes. Resume affected executors, or your helper, in source → tests → documentation order, with one documentation pass per round. Have reviewers check repairs until accepted findings are fixed.

## Integration gate

If the Epic changed no code, its commit checks are the gate. Otherwise, after its last Task commits, wait for a passing full run on the final commit, following `guide:test-guide.md`, because the Epic hands off only working code. Reuse the suites a background run on that commit passes, waiting for it if it hasn't ended, and run the suites it left out; otherwise let any run in progress end, read it, then start one on the final commit. Save output to a file and read only failures to preserve context. Record commands, exit statuses and output paths under `## Checks` on the Epic.

Keep the Epic `active` until suites pass, as `~/.sdlc/install/workflow-checks.md`'s Checks rule and `~/.sdlc/install/workflow.md`'s Failing tests say. If suites cannot run, ask the Managing Intelligence.

Route every failure you fix into a fix Task, because each Task gets one commit: a failure only in tests needs test-writer, then test-review, and any other goes through the Task pipeline. Start a new full run once all repairs are committed, as the Checks rule says.

If repairs stop making progress, stop for the Managing Intelligence so a stuck repair loop doesn't waste time.
