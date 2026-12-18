# SDLC workflow: Build Commands and checks

## Build Commands

**Build Commands** are named sections in `guide:build-commands.md` for sequencing checks. Each code folder needs the first four, containing a command or `none` with a reason so required work is explicit. A check that runs outside the session also names the command that blocks until it ends, so no Agent polls it, and one that reports without blocking whether it has ended, so a Main Agent can read a background run between steps.

- **Compile** (`guide:build-commands.md ## Compile`): compilation or type-checking.
- **Lint** (`guide:build-commands.md ## Lint`): lint and format checks.
- **Unit Tests** (`guide:build-commands.md ## Unit tests`): the full unit suite.
- **Integration Tests** (`guide:build-commands.md ## Integration tests`): the integration suites.
- **Fast Checks** (`guide:build-commands.md ## Fast checks`): an optional section naming how to test only what changed and the quick repo-wide guards every commit check runs.
- **Model Check** (`guide:build-commands.md ## Model check`): an optional section for Formal Models, defined in `~/.sdlc/install/workflow-models.md`.

Any other `##` section belongs to the Project; skills use it as the file describes.

## Checks

In develop-epic, fix-bug and build-tweak, you run Build Commands yourself for the code folders a change touches, skipping only sections marked `none` with a reason and suites the floor in `~/.sdlc/install/workflow-agents.md`'s Steps sized to the work doesn't require, and send each failure to the executor that owns the files.

- **Commit check:** before each code-review or test-review and each commit, run Compile, Lint and the tests you judge matter for the change: targeted tests for what changed, any test a Guidance Document names as guarding a budget or invariant the change could affect, and the guards Fast Checks names, so reviewers see code that builds and every commit works, including against rules its ticket doesn't mention. Leave the full suites to the full run, because they rarely catch what targeted tests miss and waiting for them stalls the work.
- **Full run:** Unit Tests and Integration Tests in full for the affected code folders. Run at most one at a time in your Run, because a run on your latest commit covers your earlier ones. Before you hand back an Epic, Bug or Tweak that changed code, other than a test-only Tweak, wait for the full run your skill names to pass on the exact code you hand back, so only working code leaves you; for a bundle, that is all its tickets' changes together.
- **Run time:** if a full run takes longer than the limit `guide:test-guide.md` sets, from its start until its last job ends, split it into parallel jobs where the repo allows, because every hand-back of code waits for it. If it still runs over, tell the Managing Intelligence once in your report, with its run time; they file the split for the repo's owner or a capacity request for the host's owner, because only those owners can shorten it further.
- **Failing tests:** a known failing test fails the check that runs it and blocks handing back finished work, acceptance, merge and release, even one the change didn't cause, and no one may accept it, because a known failure hides new ones and leaves broken code for the next change. Whoever finds it fixes it as their skill fixes its own failures or has the Managing Intelligence file a Bug for it, and the work waits until the suite passes, so it never moves on with the failure. When the Managing Intelligence leaves a failure's known cause, such as a deliberately stale pin, for a later change before hand-back, each check reruns the tests it affects with that cause removed on a copy only, and treats any that still fail as real failures, because the expected failure would otherwise hide them. Runs that diagnose or fix it, and reports of what stopped you, still go ahead, because they clear it.
- **Subtask criteria:** whoever writes a Subtask's `## Acceptance criteria` states only what its executor can verify itself, leaving commit-check and full-run results to these checks, because executors run only targeted checks and reviewers would report the rest unmet.
- **Targeted checks:** for source or test changes, an executor runs Compile, Lint and the tests for what it changed before handing back, limiting each to the changed packages or files where `guide:build-commands.md` allows, because a finding it leaves fails the commit check and costs a repair round.
- **Probes:** make any change you mean to undo, such as a mutation probe showing a test can fail, only on a copy of the tree, because other Agents run checks and commit from your assigned tree at the same time and would test or commit your change.
- **Repairs:** confirm each repair with the checks it affects, and let the next full run confirm them all, because a full run per repair adds little.
- **Reuse:** a check may reuse a passing run if no file it covers has changed since.
