# SDLC workflow: Child Agents, steps and Thinking Levels

## Skills Child Agents run

- **code-writer:** changes source code and Wording work for a Task, Bug or Tweak; the tests and docs too for a small Bug fix, a Tweak, a single-executor Task or a Main Agent's helper; and only the docs Wording work leaves wrong in a wording Task or fix-bug's Wording pipeline.
- **test-writer:** writes unit and integration tests and runs assigned suites.
- **doc-writer:** updates documentation for a Task or Bug.
- **code-writer-planner:** reads a Task's source context and writes draft implementation Subtasks.
- **test-writer-planner:** writes draft testing Subtasks that can be implemented in parallel and plans their fixtures.
- **doc-writer-planner:** writes a Task's draft documentation Subtasks.
- **req-review:** reviews one PRD or SRD independently for write-prd or write-srd.
- **code-review:** checks source changes independently, and the whole change for a Bug fix in fix-bug's Small or Wording pipeline, a Tweak, or a single-executor or wording Task.
- **test-review:** checks test quality, coverage and duplication independently.
- **doc-review:** checks documentation changes and gaps independently.
- **product-manager:** checks planned or finished work against requirements, for scope and proportion.
- **research:** answers one research question with a cited Report. It also runs as a Main Agent.
- **model-writer (Model Writer):** writes a Formal Model and runs its checker. It also runs as a Main Agent for during-build checks.
- **model-review (Model Reviewer):** checks a Formal Model against the SRD before its checker runs.

## Steps sized to the work

This floor always runs, because it is the evidence the work is right; `~/.sdlc/install/workflow-checks.md`'s Checks defines the commit check and full run:

- the commit check;
- tests of what changed, classed by what the content does, a mixed change meeting each part's rule: for docs and Wording work, none unless some tests read them; for data or config that code loads, the tests that load and validate it, at the commit check; for code, including tests, the full run your skill names, passing at the Epic, Bug or Tweak hand-back or before a Skills ticket's skill-review, except that a test-only Tweak, one changing only tests no other test uses (a shared helper or fixture is not test-only), needs only its changed tests passing on what it commits, run as `guide:build-commands.md` and `guide:test-guide.md` say, because with production code and every other test unchanged, only those can fail;
- a review of code changes and Wording work, before they're committed, by an Agent that didn't write them, except in the Skills flow, where skill-review reviews the committed markdown tickets together.

The Main Agent that plans or runs any other step, such as a Child Agent, review round or background full run, may skip it when it would add nothing for this work, because such a step only slows the work. Judge by the kind of files, new or changed behaviour or interfaces, size and spread, and open design choices. For example, skip a planner whose part has no work, or a per-Task product-manager check in a one-Task Epic, which the Epic check covers. Record `Skipped <step>: <one-line reason>` under `## Progress` on the ticket it serves, so others can see and challenge it, and restore the step if the work outgrows that reason. The Managing Intelligence may require or skip any step above the floor in its launch, and the Main Agent records each such choice as it records its own skips. Approvals, Gates, acceptance and Tool feedback aren't steps, and a skip never removes a record a later Gate needs.

## Thinking Levels

A Thinking Level picks an Agent, model, any effort or mode and any launch template. The caller resolves it before launch, as `protocol:launcher.md` describes, so every session starts on the intended Agent with the intended settings.

- Read each skill's fixed level only from `~/.sdlc/install/templates/thinking-levels.md`, because SDLC owns this mapping across all Projects. Settings can't change it, so ignore any leftover `thinking_levels` block.
- Launch every Main Agent, such as define-bug, fix-bug, build-tweak or develop-epic, at its skill's fixed level, never at its ticket's `thinking_level` tag, because the tag rates the work only for the executors below.
- `setting:levels` maps each level (`low` < `medium` < `high` < `xhigh` < `max`) to an `agent` (`claude-code`, `codex`, `cursor` or `droid`), a `model` and that Agent's own `effort` for Claude Code and Codex, or optional `mode` for Cursor, plus an optional Launcher `template`. Use the format in `~/.sdlc/install/templates/thinking-levels.md`, so setup and callers read the same mapping.
- Optional `setting:main_agent_levels` has the same format and serves only Main Agent launches, so Main Agents can run on a different Agent than Child Agents. A Main Agent uses its level's `setting:main_agent_levels` entry, or its `setting:levels` entry when that setting is unset or has no entry for the level, so Projects without it keep working. A Main Agent never runs on `droid`, because `protocol:agent-droid.md` limits Droid to fresh Child Agents: give each level `setting:levels` maps to `droid` a `setting:main_agent_levels` entry on another Agent. A Child Agent always uses `setting:levels`. A skill that runs both ways, such as research, follows how it was launched.

The assigned Task's, Bug's or Tweak's `thinking_level:<label>` tag overrides the fixed level of `code-writer`, `test-writer` and `doc-writer` only, so the Agent, model and any effort or mode follow the work's complexity and risk. A Subtask uses its Task's tag. write-epic and develop-epic set Task tags; define-bug sets Bug tags; write-tweak sets Tweak tags. Bug executors max out at `high`: define-bug tags `medium` or `high`, and fix-bug launches the executors of an `xhigh` or `max` Bug at `high`. The Managing Intelligence may ask the User, with a reason, to run one Bug's executors at `xhigh`; on a yes, it tags the Bug `xhigh` and adds the `xhigh` approval mark (`protocol:ticket.md`), and only then does fix-bug launch its executors at `xhigh`. A skill, or this file, may launch a Child Agent at a level its text names.

Tag work by engineering difficulty even when part of it needs a tool or path the tag's Agent can't reach, because a level raised only for access changes effort and misstates difficulty. Plan that part on the ticket as a Managing Intelligence step, between Tasks for an Epic: an executor writes and dry-checks a script, and the Main Agent hands off naming it. The Managing Intelligence runs it in its own session or launches a worker with a plain task naming an Agent with access, because its own session may lack that Agent's login or access too, and records the result on the ticket before starting a fresh Run.

If a shipped skill's line is missing, stop, name the shipped mapping file and point to reinstalling SDLC with `install.sh`, because Project settings cannot repair it. If no entry the rules above allow resolves a launch's level, stop and point to project-setup, because it configures the user's Agents and models. When no entry resolves project-setup's own level, the Managing Intelligence chooses its Agent, model and any effort or mode, because setup writes the mappings. A missing Task tag returns to its planning skill, because that skill judges the work's complexity. A missing Bug tag goes to the Managing Intelligence to set, because re-running define-bug only to set a tag would repeat its validation. A Tweak with no tag uses the skill's fixed level.

## Child Agents

Launch Child Agents on the Agent their Thinking Level resolves to through `protocol:launcher.md`, with the skill, ticket IDs and checkout paths, so each runs on the configured tool. Supply resolved settings and Protocol File locations, including the selected Agent's protocol, so each uses the same Project configuration.

Start Child Agents fresh unless the skill retains them, so unrelated work does not fill context, and never retain a Droid Child Agent, because a Droid session can't be resumed. Start a reviewer fresh for each first review of a piece of work, so it is independent, and retain it to check repairs of its own findings, because it knows what it asked for. When a finding you accept gives the exact wording of a small edit for an executor, send it to your helper: one `code-writer` you launch at `low`, whatever the work's tag, and retain through your Run, because an already-worded edit needs no judgement and the helper makes it without a fresh executor's launch and reading. Send an executor's other repairs to the executor that owns the files, because they need its knowledge of the work. Review a helper's edit like any other repair, because who makes an edit doesn't change its checks. Stop each one, as `protocol:launcher.md ## Stopping a Child Agent` says, once its output is saved and your skill won't resume it, and stop any still open before you report or hand off, because an open session keeps holding resources. The Main Agent coordinates their work through files and tickets.

## Context

A develop-epic, fix-bug, idea-review or build-tweak Main Agent leaves reading the Project's code to its Child Agents, because what it reads stays in its context for the rest of the Run. It reads tickets, diffs and its Child Agents' reports, and opens the lines a report cites only to check a finding. To learn how code works, it asks a Child Agent for an answer with `file:line` evidence.

Before resuming a Child Agent you retain, read its context fraction as `protocol:launcher.md` describes, because reuse saves work only while enough context remains. Resume it below 75%; at or above 75%, replace it with a fresh Child Agent that reads the ticket. With no reading, you may still resume it for follow-ups on its own work in this Run, such as a reviewer checking repairs of its own findings or your helper's next edit, because it keeps what it learned; replace it once it has compacted, had 3 follow-ups, or you judge its history long, such as after reading much of the code.
