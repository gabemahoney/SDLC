---
name: fix-bug
description: "Fix a defined Bug in its own worktrees with a pipeline sized to the fix, prove the regression is covered, review and commit the fix, and hand it back for testing. Takes one or more Bug IDs."
---

# fix-bug

## Purpose

You set up a Bug's worktrees and coordinate its fix, review and verification, then hand it to the Managing Intelligence to test.

## Loading SDLC

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-flows.md` for the flows and approvals, `~/.sdlc/install/workflow-worktrees.md` for worktrees and merges, `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels, `~/.sdlc/install/workflow-checks.md` for Build Commands and checks and `~/.sdlc/install/workflow-reviews.md` for review findings. Before reading a Source Reference, also read `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers.

## Input

A Bug ID, or several as `~/.sdlc/install/workflow-flows.md`'s Bundles rule describes, and any base branch the Managing Intelligence names for each repo. For several, or a Bug whose `## Worktrees` names a bundle, each must pass the Gate, every step and record covers each Bug, and you use the Small pipeline, stopping at step 3 if a Bug doesn't fit it.

## Required Reading

- **Settings:** Project and defaults, for configuration.
- **Protocols:** your Agent Protocol File (`protocol:agent-claude-code.md`, `protocol:agent-codex.md` or `protocol:agent-cursor.md`), `protocol:launcher.md` and `protocol:ticket.md`, for operations.
- **Bug and its Dependencies:** for the report, reproduction, decisions and progress. The Bug's `## Reproduction` names the repos the fix is likely to change, its `## Worktrees` holds any worktrees and merge conflict recorded earlier, and its `thinking_level` tag, the highest in a bundle, is the level you launch `code-writer`, `test-writer` and `doc-writer` at, capped at `high` except as `~/.sdlc/install/workflow-agents.md`'s Thinking Levels allows.
- **Guidance:** `guide:engineering-best-practices.md`, `guide:test-guide.md`, `guide:doc-writing-guide.md`, `guide:build-commands.md` and `guide:release-guide.md` for implementation, reviews, checks and commits in each affected repo.

## Gate

Run only when all of these are true:

- The Bug is `defined` or `active`. If it's `draft`, stop and suggest define-bug. Otherwise, stop and report its status.
- Every ticket the Bug depends on is `done`. Otherwise, stop and report the blocking ticket IDs.

## Steps

1. **Start or resume.** Set the Bug `active`. If the Managing Intelligence has noted under `## Decisions` what's still wrong after an earlier fix, fix that on top of the earlier commits. Resolve any merge conflict recorded in the Bug's `## Worktrees` on the Bug's branch, because the Managing Intelligence can't merge until it's gone. Before committing work left by an interrupted Run, have it reviewed.

2. **Set up worktrees** for each repo the fix changes, now or later, as `~/.sdlc/install/workflow-worktrees.md`'s Worktrees rule says.

3. **Choose the pipeline** from Fix pipelines below and record it with your reason under `## Progress`, choosing again, with the reason, if the real change no longer fits it, or, in a bundle, stopping as Input says. If the Bug's record doesn't show how big the fix is, launch the `code-writer` first and ask it where the fix goes, with `file:line` evidence, before it changes anything. Record your intended fix there before any code, and when it chooses an approach, each respected rule it touches (guide rule, design principle or User direction on the Bug) marked fit or conflict, because a rejected design throws the build away; have `code-review` check the list. Take a conflict to the Managing Intelligence for the User, and ask the Managing Intelligence first when the guides don't settle it or it changes behaviour others rely on. Then, before any code, take any proposal, as `~/.sdlc/install/workflow.md`'s Proposals rule says.

4. **Write a test that catches the Bug.** Before the fix, have the code-writer in Small, or test-writers in Full, add each failing regression test that Regression evidence below requires and that doesn't exist yet.

5. **Fix and review.** Follow your pipeline until accepted findings are fixed, running checks before each review as `~/.sdlc/install/workflow-checks.md`'s Checks rule says.

   **Run the commit check yourself** for every code folder the fix changed, as the Checks rule says. Send failures back through your pipeline until it passes.

6. **Test the fix.** Rerun every scenario under `## Reproduction` and every noted failure, in the environment the Bug reports, to check the Bug is gone, then pass the Integration gate.

7. **Commit** in each worktree the fix changed.

## Child Agents

Start executors fresh each Run and reuse them for its fix rounds, so they keep their knowledge. Reviewers start and are retained as `~/.sdlc/install/workflow-agents.md`'s Child Agents rule says.

- **`code-writer`:** Expect implementation, targeted checks, deviations, effects on documentation and regression evidence for tests it writes.
- **`test-writer`:** Launch one per testing assignment, telling each which is theirs. Expect tests, fixtures, gaps and regression evidence.
- **`doc-writer`:** In the full pipeline, launch it even when the fix only restores documented behaviour, because such a fix can still leave docs wrong. Expect updates and implementation gaps, or a reason none are needed.
- **`code-review`, `test-review` and `doc-review`:** Expect findings on source, tests and documentation respectively, or on the whole change as a pipeline's only reviewer.

## Writes

Your Bugs are the only tickets you change, except each other bundled Bug's `## Worktrees`, as `~/.sdlc/install/workflow-flows.md`'s Bundles says, and no Child Agent writes your Bugs, because several work on them at once. Leave your Bugs `active` for the Managing Intelligence to test. Keep their `## Worktrees`, `## Progress` (including the deviations and documentation effects executors report), `## Regression evidence`, `## Checks` and `## Declined findings` current.

## Retrospective notes

While you work, note under `## Retrospective notes` on your ticket, with evidence, your answers to these questions, because the Managing Intelligence builds the retrospective from them:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report each Bug's ID, each worktree's path, branch and commit, and unaddressed findings with reasons.

- If you stopped before committing, say what you need, and suggest re-running fix-bug once it's settled.
- Otherwise, suggest the Managing Intelligence test the fix in its worktrees, then accept and merge it, or note what's still wrong under `## Decisions` and run fix-bug again, as `~/.sdlc/install/workflow-flows.md`'s Bug flow describes.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Handling Reviewer Feedback

For each finding from code-review, test-review or doc-review:

- **Fix it:** return it to the executor that owns the files, or to your helper, as `~/.sdlc/install/workflow-agents.md`'s Child Agents rule says.
- **Decline it:** use your judgement to decline findings that are minor or trivial and break no respected rule, and record each one with its reason under `## Declined findings` and in the Done report.
- **Ask the Managing Intelligence:** for expected behaviour, or conflicts with the Bug's report and decisions, because those are theirs to decide, and for the User's decision on a respected-rule departure you don't fix.

## Fix pipelines

- **Small:** for a code, data or config fix, other than one the Wording pipeline fits, in a Bug tagged `medium` or below, or `high` when the fix stays in one function or file and raises no design question, because the code-writer runs at the Bug's `high` tag; and, whatever its tag, for a fix that changes only Wording work, the docs it leaves wrong and tests that read the text or that a Guidance Document requires, because those tests only follow the text. One `code-writer` writes the regression tests, the fix and any doc changes, and one `code-review` reviews the whole change.
- **Docs only:** for a fix that changes only documentation, whatever its tag. One `doc-writer` makes the change and one `doc-review` reviews it.
- **Wording:** for a fix that changes only Wording work, as `~/.sdlc/install/workflow.md` defines it, and the docs it leaves wrong, whatever its tag, unless code that loads the text shows the defect or relies on what the fix changes, such as a format it parses, or a Guidance Document rule requires a test for the fix, because a test can catch that or the User requires one. One `code-writer` makes the change and one `code-review` reviews it.
- **Full:** for every other code fix. After `test-writer`s write step 4's regression tests, run code-writer; code-review and test-writer in parallel for any further tests; test-review and doc-writer in parallel; then doc-review. Split the testing work into assignments that don't edit the same files, so their writers can work in parallel. Group accepted findings into fix rounds and resume affected executors, or your helper, in source → tests → documentation order, with one documentation pass per round. Have reviewers check each round.

If fixes stop making progress, stop for the Managing Intelligence, so a stuck fix loop doesn't waste time.

## Regression evidence

In the docs-only and Wording pipelines, and for any scenario or noted failure only Wording work fixes, unless code that loads the text shows it or a Guidance Document rule requires a test, step 6's rerun of the reproduction is the evidence, because tests can't show text is clear. Have any Agent the rerun starts load the fixed text from the worktree the way the Bug reports, such as through the worktree's skills folder, or by naming the file when the defect isn't in how the text is found or loaded, because an installed copy still holds the old text and replacing it changes other sessions. Repeat the rerun for a defect seen in only some runs as many times as `## Reproduction` records, or as the Managing Intelligence says when it records none, because one good run can't show it's gone. Otherwise, each scenario under `## Reproduction` and each failure noted under `## Decisions` needs an automated regression test that fails before the fix and passes after it, run in the environment the Bug reports, such as the same tool, shell or process, because a passing test alone doesn't prove it catches the defect and a cleaner environment can pass while the defect remains. For a flaky test, repeat the flake measurement under `## Reproduction` on the fixed code, with the same run count and environment, and expect no failures, because one passing run can't show a flake is gone. If you can't get this evidence, ask the Managing Intelligence what verification is enough.

## Integration gate

For a fix that changes code, you wait for a passing full run, as `~/.sdlc/install/workflow-checks.md`'s Checks rule defines it, on exactly the change you will commit, following `guide:test-guide.md`, because the Managing Intelligence tests only working code; otherwise the commit check is the gate. Keep the output somewhere that survives the worktrees' removal.

The gate passes only when suites pass, as `~/.sdlc/install/workflow-checks.md`'s Checks rule and `~/.sdlc/install/workflow.md`'s Failing tests say. If suites can't run, ask the Managing Intelligence.

Send failures back through step 5, so every change is reviewed and checked before it's committed, then repeat step 6 once for all repairs, as `~/.sdlc/install/workflow-checks.md`'s Checks rule says.
