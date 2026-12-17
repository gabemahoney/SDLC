# SDLC workflow

## Terms

- **Managing Intelligence:** the person, or an AI acting for one, who chooses skills, starts Main Agents, answers questions, tests results and writes retrospectives.
- **User:** the person the Managing Intelligence acts for, or the Managing Intelligence itself when it is a person.
- **Agent:** the AI coding tool SDLC runs in: Claude Code, Codex CLI or Cursor.
- **Main Agent:** an Agent started by the Managing Intelligence to run one skill and report back.
- **Child Agent:** an Agent started by a Main Agent to run one skill for it and report back. The Launcher keeps the parent–child relationship.
- **Skills Child Agents run:**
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
- **Launcher:** the program that launches, resumes, watches and stops Main Agents and Child Agents, keeping their parent–child relationships.
- **Launcher Protocol File (`protocol:launcher.md`):** instructions for Launcher operations and Child Agent context readings. `setting:launcher` selects `~/.sdlc/install/protocols/launcher-<launcher>.md`; `setting:ticket_system` selects `protocol:ticket-<ticket_system>.md` there.
- **Project:** the software the Managing Intelligence builds with SDLC, with its repos, settings and tickets.
- **Project Folder:** the folder a Project lives in, holding its repos and their worktrees (see Project Folder, paths and worktrees).
- **`.sdlc` Folder:** a folder named `.sdlc` holding a user's own Guidance Documents. The Project Folder's also holds the Project's settings, and `~/.sdlc` the default settings.
- **Guidance Document:** one of seven instruction files: `guide:engineering-best-practices.md`, `guide:test-guide.md`, `guide:doc-writing-guide.md`, `guide:build-commands.md`, `guide:release-guide.md`, `guide:bug-writing-guide.md` and `guide:research-guide.md`. They set the Project's engineering, testing, documentation, build, release, Bug and research rules.
- **Build Commands:** named sections in `guide:build-commands.md` for sequencing checks. Each code folder needs the first four, containing a command or `none` with a reason so required work is explicit. A check that runs outside the session also names the command that blocks until it ends, so no Agent polls it, and one that reports without blocking whether it has ended, so a Main Agent can read a background run between steps.
  - **Compile** (`guide:build-commands.md ## Compile`): compilation or type-checking.
  - **Lint** (`guide:build-commands.md ## Lint`): lint and format checks.
  - **Unit Tests** (`guide:build-commands.md ## Unit tests`): the full unit suite.
  - **Integration Tests** (`guide:build-commands.md ## Integration tests`): the integration suites.
  - **Fast Checks** (`guide:build-commands.md ## Fast checks`): an optional section naming how to test only what changed and the quick repo-wide guards every commit check runs.
  - **Model Check** (`guide:build-commands.md ## Model check`): an optional section naming the formal-modelling language, the command that runs its checker, the command that only parses model files, any symbolic checker for inductive checks with when to use it, and the time cap for gating checker runs: 30 minutes if unset, and never over 1 hour, because a gating run still going then is a model defect. During-build runs use the gating cap unless the section gives a longer one, so every run has a defined cap that can still fit checks too slow to gate. Before anyone proposes a longer cap or a smaller check for a run that outgrows its cap, weigh these ways to bring it back inside, in order, and say why each one ruled out can't: first split its initial states into disjoint sets, one run each, with a written argument and a mechanical check that together they cover the original run; then use only reductions proven sound; then add checker workers; then, with a symbolic checker, prove its invariants with an inductive check, leaving its other properties to the enumerating checker, because each keeps the check's coverage, whose sizes come from what the design claims to handle, not from a time cap. If a Formal Model needs checking and this section is missing, write-srd stops and asks the Managing Intelligence.

  Any other `##` section belongs to the Project; skills use it as the file describes.
- **Formal Model:** a formal specification checked by a model checker. **Model checking** means running that checker. A **Model Doc** is a Doc under the Idea, next to the PRD and SRD, that holds a Formal Model, its attached files, review notes and checker results.
  - **Gating check:** a model check that guards a PRD requirement or acceptance criterion that must always hold, covers a new or changed mechanism, and would change the design's shape (its records, states, protocol or interfaces) if it failed. It must pass before coding starts, because code written first could be thrown away.
  - **During-build check:** every other model check. It runs while the Idea is built, because its failure is fixed without reshaping the design. It also includes gating checks moved here, with the reason recorded, when they can't finish in hours; moving a check changes its phase, not its requirement.
  - **Inductive check:** a gating or during-build check proving invariants in every reachable state at the model's bounds, at any depth, through an inductive invariant that holds initially (initiation), survives every step (consecution) and implies each claimed invariant (sufficiency). It passes only when those three, a witness that the initial predicate consecution and sufficiency start from has a state, and a mutant, such as the invariant with a needed conjunct dropped, that must fail all give their expected verdicts, because a vacuous check or one that can't fail also passes.
- **Wording work:** changes to the plain-English skills, prompts or agent guides a Project ships for Agents to follow. code-writer writes it and code-review reviews it, as they do source, even where a code change leaves it wrong, and it is never documentation for doc-writer, doc-review or fix-bug's Docs only pipeline, because they follow the doc guide. Its writer and reviewer follow the `skill-writing` skill, found where your Agent Protocol File says skills are installed, in place of the code craft in `guide:engineering-best-practices.md` and `guide:test-guide.md`, because that craft judges code and tests can't show that wording is clear or consistent. Any rule a Guidance Document sets for such text or for every change still applies, because only the User waives a guide rule. It is tested like docs, as Steps sized to the work says; text that code loads is also data or config, so the tests that load it still run.
- **Default Fallback File:** the default copy of a Guidance Document shipped with SDLC, in `~/.sdlc`, used only where no user copy of that Guidance Document is found.
- **Protocol Files:** the SDLC Ticket System, Launcher and Agent Protocol Files, each holding everything specific to one ticket system, Launcher or Agent. `protocol:ticket.md` means the Ticket System Protocol File selected by `setting:ticket_system`.
- **Dependency:** a link meaning one ticket can't start until another is `done`, such as between Epics or between Tasks.
- **Association:** a link between related tickets where neither waits on the other, such as a Plan and its Idea, or an SRD and a Research ticket it cites.
- **Source Reference:** a link to a ticket's origin outside the ticket system, such as a GitHub issue or file, or a chat message quoted as Intakes and Resolvers says. write-prd and define-bug use it to establish requirements. Where it conflicts with an Idea's or Tweak's approved text, the approved text wins, because write-idea's revisions record the User's later direction. Downstream skills use the requirements on the tickets so external changes cannot silently change their scope.
- **Resolver:** the instructions for reading one kind of Source Reference, selected by its kind, with optional overrides in `setting:resolvers` (a GitHub URL uses `github`, a file path uses `file`).
- **Intake:** the file of instructions for taking in new Ideas, Tweaks or Bugs, whose path `setting:new_idea_intake` or `setting:new_bug_intake` holds. write-idea and write-bug also accept plain text describing the work or defect unless `setting:intake_required` is `yes` (see Intakes and Resolvers).
- **Run:** one execution of a skill, from its first steps to its report.
- **Thinking Level:** the Agent, model, any effort or mode and any launch template a session runs with (see Thinking Levels).

## Stores and ticket terms

| Store | Top-level ticket | Child tiers |
|---|---|---|
| Ideas | Idea | Doc |
| Plans | Plan | Epic → Task → Subtask |
| Bugs | Bug | None |
| Research | Research ticket | Report |

- An Idea is a piece of software to build: a feature, a change or a product.
- A Tweak is a user-visible change in one area whose behaviour the User has specified: an Ideas-store ticket, marked as `protocol:ticket.md` says, with no Docs and only the Tweak flow.
- A Bug is a defect to validate and fix.
- A Plan has an Association with one Idea, and an Idea has at most one Plan.
- A Plan divides an Idea into Epics, an Epic into Tasks (each committed in one go), and a Task into Subtasks (each one executor's part).
- A Doc describes an Idea: its Product Requirements Document (PRD: the product's features, what a user sees or interacts with; for an API, CLI or library, what a caller can do and rely on), Software Requirements Document (SRD: what the code does and how it does it, including exact interfaces and data shapes), Formal Model in a Model Doc, or another document.
- A Research ticket holds a research question. Its one Report holds the answer. A Report is not a Doc.

Every Epic is a vertical slice: a feature or working part of one, through code, tests and docs, that can be demonstrated independently. A **Round Feedback Epic**, titled `Round <N> Feedback`, is the exception. idea-review files it under the Idea's Plan to group one round's non-trivial corrections.

## Statuses

Ideas, Plans and Research use `draft`, `defined`, `active` and `done`. Bugs use those plus `invalid`. All status transitions are idempotent.

- `draft`: not fully written up.
- `defined`: fully written up.
- `active`: work in progress.
- `done`: complete.
- `invalid`: not a real Bug.

## Status Ownership

Each transition has exactly one owner. Change only the tickets and statuses your `SKILL.md` gives you.

Executors set their Subtasks `active` and `done`; only develop-epic sets a `done` Subtask back to `active`, to reopen it for a repair.

The Managing Intelligence records the User's approval on an Idea before write-prd, because the approved Idea bounds the PRD, and on a Tweak, setting it `defined`. It sets PRDs and SRDs `defined` on approval, and a `draft` Idea `defined` once both are approved. It sets Ideas, Tweaks and Bugs `done` on acceptance, sets them back to `active` when their merge hits a conflict (fix-bug or build-tweak resolves it for a Bug or Tweak; for an Idea, idea-review files it as a Round Feedback Epic), sets a Bug `done` once an Idea or Tweak the User put in its place is accepted, and manages Docs other than the PRD, SRD and Model Docs.

When write-idea revises the scope of an approved Idea or Tweak, including refiling a Tweak as an Idea, it removes the approval recorded on it and sets a Tweak, or a `done` Idea, `draft`, because the User approved only the text they read and a `defined` Tweak would pass build-tweak's Gate unreviewed. Before that revision, the Managing Intelligence stops any build-tweak Run on the Tweak, because that Run passed its Gate on the old scope. An Idea's Runs go on until its PRD revision begins, as SRD revisions says. Afterwards, it records the User's approval of the revision as above. A `done` Idea resumes the Idea flow at write-prd and becomes `defined` again once its revised PRD and SRD are approved.

### Managing Intelligence retrospectives

From an Idea's or Tweak's approval or a Bug's filing to its acceptance, watch its work for answers to these questions and note each one, with evidence, under `## Retrospective notes` on the Idea, Tweak or Bug, because you see the whole job and its Main Agents see only their part:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

Write your notes only while no Main Agent is writing that ticket, so no update is lost. Before setting the Idea, Tweak or Bug `done`, gather its Main Agents' notes from it, its Docs, Plan and Epics, and their Research tickets, and summarize them with your findings under `## Retrospective`, because whoever maintains SDLC consolidates these into SDLC improvements.

## Flows

Classify each request before intake, because each kind has its own flow. First hand work a `setting:related_projects` scope file places in another Project to that Project, unfiled. A Bug is behaviour that differs from what the product should do (write-bug). A Tweak is a user-visible change in one area whose behaviour the User has specified, whatever its risk or the tests and checks it updates, because the Tweak flow handles those (write-idea). An Idea reaches past one area or needs a design decision: a choice of behaviour the User hasn't made (write-idea). A behaviour the User only suggests leaves that choice unmade, so the request is an Idea. Unless the User says otherwise, a request that could be either is a Tweak, because the Tweak flow makes it an Idea if a design decision or growth past one area appears, and an Idea needs more of the User's approvals. Before launching write-idea for new work, check what the Project already has for that need, settle with the User its kind, for a Tweak that its behaviour is required, whether it builds new or uses what exists and every other choice that changes scope, and give write-idea the answers, so its first draft is the right one.

**Idea:** write-idea → write-prd → write-srd → write-plan → configure-worktree → write-epic for each Epic → develop-epic for each Epic → idea-review → the Managing Intelligence's testing, retrospective and acceptance → teardown-worktree → release. Each round of idea-review that has non-trivial findings files them as a Round Feedback Epic, which goes through write-epic and develop-epic before idea-review runs again. If the Idea fails the Managing Intelligence's testing, it records what's wrong under `## Review rounds` on the Idea and runs idea-review again, which files it in that round's Round Feedback Epic, because only idea-review files them. A round that finds an unmet PRD requirement no SRD requirement covers sends it back through write-srd and write-plan first; write-plan puts that change's work in the round's Round Feedback Epic, creating it if the round filed none, because every Epic is then `done` and merged, and reopening one would undo accepted work.

Epics without a Dependency between them may run at the same time. A second Epic running at once gets its own worktrees, branched from the Idea's and recorded on the Epic. Before its Integration gate, develop-epic merges the Idea's branches into the Epic's and reruns its checks. Then, between the other Run's Tasks, the Managing Intelligence fast-forwards the Idea's branches to it and removes the Epic's worktrees and branches, recording that on the Epic; if they can't fast-forward, develop-epic merges again. Dependent Epics and idea-review wait for that merge.

An Idea has at most one PRD and one SRD, and needs both before planning. An Idea may have several Model Docs, one per modelled SRD part.

Each time the SRD becomes `defined`, the Managing Intelligence has one model-writer Main Agent per Model Doc run its during-build checks, skipping a Model Doc whose results are still current, outside the Plan because the Plan holds only the coding work. A violation is a design fix, not a Bug: the Managing Intelligence sends it through write-srd's revision (see SRD revisions), then write-plan and write-epic. The Idea isn't accepted until every check passes against the current SRD; a result stays current while its SR group and model are unchanged.

**Tweak:** write-idea → the User's one approval (`defined`) → the Managing Intelligence's worktree setup, itself or through configure-worktree → build-tweak → the Managing Intelligence's retrospective, acceptance against the description (`done`) and merge → release, handling failures and conflicts as for a Bug, through build-tweak. At any step, a design decision or growth past one area makes it an Idea: write-idea refiles it, resetting its approval and status as Status Ownership says, and the Managing Intelligence settles its worktrees and removes its `## Worktrees` record, because the Idea needs the User's own approval before write-prd and must not pass build-tweak's Gate.

**Bug:** write-bug → define-bug → fix-bug → the Managing Intelligence's testing, retrospective, acceptance (`done`) and merge → release. If the fix fails the Managing Intelligence's testing, they note what's still wrong under `## Decisions` on the Bug and run fix-bug again, in the same worktrees. define-bug doesn't run again then, because it only weeds out reports that aren't real Bugs; before fix-bug starts, the Managing Intelligence may send a `defined` Bug back through define-bug when main has moved since validation, because main may have fixed or changed it. One Bug holds sequential fixes to the same area, its defects listed in fix order, because each fix builds on the last; a theme splits into several Bugs only when its parts can be fixed and verified independently.

The Managing Intelligence merges an accepted Bug or Tweak itself, because a few git commands don't need a Main Agent, or may run teardown-worktree, which follows the same rules and reports any conflict for it to set the Bug or Tweak `active`. It waits until no agent works in its worktrees. Each main checkout its `## Worktrees` names must be on its base branch, and each checkout and worktree free of uncommitted changes; if one isn't, it settles that first without losing anyone's work. It checks every repo merges cleanly before landing any, merges them all, then removes the worktrees and branches, so no base branch holds part of the fix. It records what merged and what was removed under `## Worktrees`, because release checks that record. If any repo conflicts, it lands nothing, records the conflict there and sets it `active`, so fix-bug or build-tweak resolves it on its branch.

**Bundles:** the Managing Intelligence may run independent Bugs that fit fix-bug's Small pipeline, or Tweaks, through one Run of their skill, choosing how many by its own judgement, to share one build and review. They share one worktree and branch per repo, named after the Input's first ID and recorded under each ticket's `## Worktrees`, with one commit per ticket per repo, so each can be reverted. Each ticket keeps its own records, findings, retrospective notes and acceptance. A ticket that leaves the bundle (it doesn't fit, becomes an Idea, is invalid or abandoned, or keeps failing) stops the Run; the Managing Intelligence reverts its commits and removes it from every `## Worktrees`, and it continues alone. A re-run takes only failing tickets, and accepted ones are re-tested after any new commit. The bundle merges once all are accepted, because they share a branch; record the merge, removal or conflict on every ticket, setting all `active` on a conflict.

**Research:** research → whoever asked (the Managing Intelligence, or the Main Agent that launched it) accepts the Report.

**RCCA:** rcca → the User's agreement to its problems → rcca → the User's decision on each corrective action → rcca routes the accepted ones. The Managing Intelligence starts one by judgement, not a fixed rule, and whenever the User asks. An RCCA fits a major Bug that reached the public or that only the User caught in a release, or an obvious gap in functionality, above all when work departed from its PRD, SRD or Bug or breached an engineering practice SDLC sets. Run one only when the problem deserves the time, attention and tokens and looks fixable, and skip minor edge cases, because each RCCA and each action it adds has a cost.

## Shared rules

### Every Run

- Stop before any change, naming the file, if a file the Run needs is missing, empty or unreadable. That covers the `SKILL.md`, a Protocol File, and a Guidance Document with neither a user copy nor a Default Fallback File. A missing store stops the Run the same way; point to project-setup.
- If your skill's Gate fails, change nothing and say why.
- Gates guard a skill's own steps, not the preparation for them. The Managing Intelligence may have approved work done early or in parallel, such as drafting release notes during the last review, as long as each ticket has one writer and nothing irreversible (merge, push, release, deletion) happens before its Gate. The gated skill then re-checks that work.
- The Managing Intelligence runs no skills itself. It assigns each workflow skill to a Main Agent, which launches the Child Agents its skill names.
- After a compaction, re-read all of this workflow, as your skill says to read it, and the Protocol Files and Guidance Documents you loaded, because summaries can omit their rules.
- Report pass, fail or not applicable for every required check and gate in the `SKILL.md` and its Guidance Documents, and name the Guidance Document copies or Default Fallback Files used.

### Steps sized to the work

This floor always runs, because it is the evidence the work is right:

- the commit check;
- tests of what changed, classed by what the content does, a mixed change meeting each part's rule: for docs and Wording work, none unless some tests read them; for data or config that code loads, the tests that load and validate it, at the commit check; for code, including tests, the full run your skill names, passing at the Epic, Bug or Tweak hand-back, except that a test-only Tweak, one changing only tests no other test uses (a shared helper or fixture is not test-only), needs only its changed tests passing on what it commits, run as `guide:build-commands.md` and `guide:test-guide.md` say, because with production code and every other test unchanged, only those can fail;
- a review of code changes and Wording work, before they're committed, by an Agent that didn't write them.

The Main Agent that plans or runs any other step, such as a Child Agent, review round or background full run, may skip it when it would add nothing for this work, because such a step only slows the work. Judge by the kind of files, new or changed behaviour or interfaces, size and spread, and open design choices. For example, skip a planner whose part has no work, or a per-Task product-manager check in a one-Task Epic, which the Epic check covers. Record `Skipped <step>: <one-line reason>` under `## Progress` on the ticket it serves, so others can see and challenge it, and restore the step if the work outgrows that reason. The Managing Intelligence may require or skip any step above the floor under `## Decisions`. Approvals, Gates, acceptance and Tool feedback aren't steps, and a skip never removes a record a later Gate needs.

### Project Folder, paths and worktrees

- **Project Folder:** the nearest folder, from the working directory up, that holds `<Project Folder>/.sdlc/project_settings.md`. If there is none, the Project Folder is the folder the Agent started in, and settings come only from `~/.sdlc/default_project_settings.md`. Project Folders don't nest, so each folder resolves one Project's settings. Projects may share Research through `setting:research_location`.
- **Repos:** the Project's repos are its main checkouts under the Project Folder.
- **Git:** project-setup may clone or create repos but commits nothing. write-idea, write-bug, write-prd, write-srd, req-review, write-plan, write-epic and research work without git. develop-epic, idea-review, fix-bug, build-tweak, configure-worktree, teardown-worktree, release and the Managing Intelligence's Bug, Tweak and Epic git work make repository changes only inside repo checkouts. define-bug reproduces defects in main checkouts without editing repository files, and rcca only reads repos.
- **Worktrees:** an Idea, Tweak or Bug gets one worktree in each repo it changes, at `<Project Folder>/.worktrees/<ticket id>/<repo path>`, where `<repo path>` is the repo's path under the Project Folder. Its branch is named after its ID and made from the main checkout's current branch, so its work stays off the base branch until it's accepted. Reuse any it already has. Before creating any, run each `setting:related_projects` scope file's `## Before starting` check, record the result under `## Progress` on the Idea, Tweak or Bug, and stop for the Managing Intelligence on an overlap. Record each repo's main checkout, worktree path, branch and base branch under `## Worktrees` on the Idea's Plan, an Epic with its own, or the Bug or Tweak, or `none` when the work changes no repo, because later skills find and merge the work from that record and read `none` as nothing to merge. The first repo recorded replaces `none`, so no skill skips its merge. When the Managing Intelligence changes the base branch work merges into, it records the new base in each affected `## Worktrees` record at once, through the Main Agent writing the record's ticket if one is running, because merges and teardown-worktree's Gate use the recorded base. Stop for the Managing Intelligence if a main checkout that needs a new branch has uncommitted changes, because the branch would leave them out, or if something in the way isn't the ticket's.
- **Launch folder:** a Main Agent or Child Agent that writes in recorded worktrees starts in the one worktree it writes, or, when those worktrees span more than one repo, in the folder holding them, `<Project Folder>/.worktrees/<id>`, where `<id>` is the ID their branch is named after, because a sandboxed Agent may write repository files only under the folder it starts in. When an Agent's worktrees grow past its folder, replace it with a fresh one started in the new folder, for the same reason. A Main Agent records a Child Agent's progress on the ticket before replacing it, and hands off itself, as Context says.
- **Guidance Documents come from the main checkout,** because the main checkout holds the approved copies. Load only the guides your skill or the Tool feedback rule names. For each, read copies in the main checkout's `.sdlc` (or the current code folder's, outside a repo), then parent `.sdlc` folders and `~/.sdlc`. Combine copies cumulatively; the User settles conflicts, as Respected rules says. With no user copy, use `~/.sdlc/<name>-default-fallback.md`.
- **Commits:** commit per repo, naming the ticket. A Task that spans repos gets one commit per repo.
- **Pushing:** push only as the Project's `guide:release-guide.md` allows.

### Settings

Read settings only from `<Project Folder>/.sdlc/project_settings.md`, then `~/.sdlc/default_project_settings.md`. A setting with one value is a `<name>: <value>` line, and a map setting, such as `setting:levels`, is a `## <name>` section with one line per entry; a setting is unset only when neither form appears. The first file naming a setting supplies its whole value, so a Project's setting replaces the default cleanly rather than mixing with it.

`setting:research_location` locates Research tickets, Reports and artifacts through the Ticket System Protocol File, including linked Research. A home default shares Research across Projects because answers may serve more than one Project; a Project setting overrides it. Research always uses the requesting Project's guidance.

`setting:child_watch_command` is optional: it names a host's command that waits on Child Agents, as `protocol:launcher.md ## Knowing when a Child Agent's state changes` describes. When it is unset or empty, or an Agent reaches agent-director only through MCP, that section's fallback applies, so its absence never stops a Run.

`setting:related_projects` is optional: one `<Project Folder>: <scope file>` line per Project that owns some work, its Markdown scope file, kept by that Project, saying what belongs there and, under `## Before starting`, what to check first. A skill that finds work a scope file places in another Project reports that Project to the Managing Intelligence, which hands the work over, moving any filed ticket, so the owning Project builds it. When the setting is unset, no skill checks scope.

If a setting the Run needs is missing from both files, stop before any change and point to project-setup.

Record Dependencies, Associations and Source References, and cite tickets' files, as the Ticket System Protocol File says, or as `setting:ticket_links` says where that file doesn't cover one.

### Intakes and Resolvers

Your intakes live in `~/.sdlc/intakes/` and your Resolvers in `~/.sdlc/resolvers/`. `install.sh` never writes there, so they survive SDLC upgrades. Shipped files live in `~/.sdlc/install/intakes/` and `~/.sdlc/install/resolvers/` and are replaced on installation.

Set `setting:new_idea_intake` and `setting:new_bug_intake` to the chosen file's absolute path, so each intake can use a shipped or user file. `setting:resolvers` is optional: add one `<kind>: <absolute path>` line for each custom or overridden Source Reference kind, so Projects can use their own instructions while keeping shipped Resolvers. For example:

```text
## resolvers
support: /home/you/.sdlc/resolvers/support.md
```

Use the mapped file when the kind has an entry; otherwise use `~/.sdlc/install/resolvers/<kind>.md`, including when `setting:resolvers` is unset, so existing Projects can read shipped source kinds without new settings. Stop if neither a mapping nor a shipped Resolver exists, because the source has no reading instructions. Check the selected file and its prerequisites before using it, because access depends on the source.

`setting:intake_required` is optional. At `yes`, write-idea and write-bug file a new Idea, Tweak or Bug only from input its intake takes, and return any other input, a chat message included, to the Managing Intelligence to open the intake's source first, such as a GitHub issue it opens itself, and rerun with its link, because the Project wants every ticket to start from that source. Unset or `no`, they also take plain text and chat messages, so existing Projects keep working.

Where plain text is taken, a chat message, such as on Slack, needs no Resolver: the Managing Intelligence gives write-idea or write-bug its words verbatim, and they record them quoted as its Source Reference, with its channel and timestamp or link, exactly except for any proposal they leave out as Proposals says, marked `[...]`. Later skills read those words from the ticket, because Agents can't read chat and a paraphrase drifts from what the User said.

### Proposals

A proposal is a suggested fix, design or implementation, or a suggested answer to a research question, from a reporter, a source or the User, even in answer to a skill's question, unless the User states it as a requirement. Outcomes and constraints the User sets, the User's decisions in answer to a skill's questions, the scope choices Flows settles with the User and a Tweak's behaviour, which the User confirms is required before write-idea files it, stay direction, because they are the User's decisions. When unsure, ask the Managing Intelligence, which asks the User whenever the User hasn't said. Keep a proposal off tickets, sources the Managing Intelligence writes and launches, except to write-idea and write-bug, which leave it out, until a worker records its comparison, because an Agent that reads one first anchors on it and may miss a better design. write-idea and write-bug file only facts and direction, leaving out the proposal and any mention of it beyond a quote's `[...]`. Likewise, a skill recording a Source Reference's or the Managing Intelligence's input, such as define-bug or write-prd, and whoever asks a research question leave out any proposal. Each reports what it left out to the Managing Intelligence, which keeps each proposal, including one the User gives it directly, in one file per ticket ID in `<Project Folder>/.proposals/`, read by no skill. It moves the file to the ID of any ticket that replaces its ticket, and removes it once the ticket is `invalid`, or `done` and, if it has worktrees, merged, because a reopened ticket's fixer still asks for it. define-bug, write-prd, write-srd, fix-bug, build-tweak, research and their Child Agents work from the ticket and read its Source Reference only after recording their own analysis, or ask the Agent that launched them for the facts they need from it, because a source can hold a proposal inline and reading it first anchors them. At the step their skill names, once their own approach exists, write-prd, write-srd, fix-bug, build-tweak and research always ask whoever launched them for any proposal: the Managing Intelligence answers with any it holds or "none", and a Main Agent relays the question to it, because only the Managing Intelligence keeps proposals. write-prd weighs a proposal's behaviour and write-srd its design, and research that write-srd launched skips this step, because write-srd's comparison covers it. They record where theirs differs and why under `## Progress`, or in the Report for research, and ask the Managing Intelligence before adopting the proposal.

### Respected rules

Respected rules are every guide in use, the files guides point to, documented product design and the User's recorded directions: approved Idea, Tweak or PRD text and any direction a ticket attributes to the User; a proposal, as Proposals defines it, is not a direction. Every Agent and the Managing Intelligence follows them, locked or not, and only the User changes or waives one, however small the departure, because they are the User's decisions. A waiver counts only when the ticket quotes the User with a date, under `## Guide exceptions` for a guide rule.

- No Main Agent or AI Managing Intelligence declines or settles a finding that work breaks a respected rule: fix the work, or the Managing Intelligence asks the User and records the answer, because declining it would waive the rule for the User.
- Record a User direction meant for later work in a guide or a file it points to, because gates read guides, not every ticket.

### Locked files

Locked files are the files `setting:locked_files` lists, one per line, absolute or relative to the Project Folder, a repo file's path covering its worktree copies. Locking keeps an Agent from rewriting the rules its own work is judged by. Unset, it means both settings files and every Guidance Document copy that holds rules itself. A pointer guide, one that only points to other files, isn't locked, because only a malicious Agent would repoint one to escape a rule; list a pointed-to rule file to lock it.

- No Main Agent or Child Agent edits a locked file, except one project-setup creates; one needing a change reports it as a gap, with the proposed text. An AI Managing Intelligence tells the User why, then makes the edit itself once the User approves, committing a repo file in its main checkout; a host may enforce this with read-only sandboxes and a permission prompt only the User answers.
- A branch that changes a locked file merges only with the User's recorded OK; teardown-worktree's Gate checks this, as the Managing Intelligence does before its own merges.

### References

Use these references, each in one pair of backticks, so an Agent knows whether to read a setting, walk up for a Guidance Document or open a Protocol File:

- A setting: `setting:<name>`, for example `setting:research_location`, in the settings files above.
- A Guidance Document: `guide:<file>`, for example `guide:research-guide.md`, found by the Guidance Document walk.
- A named guide section: `guide:<file> ## <Section>`, for example `guide:build-commands.md ## Integration tests`.
- A Protocol File: `protocol:<file>`, for example `protocol:agent-codex.md`, under `~/.sdlc/install/protocols/`; `protocol:launcher.md` means the file selected by `setting:launcher`.
- A named protocol section: `protocol:<file> ## <Section>`, for example `protocol:launcher.md ## Launching a Child Agent`.
- A file with one fixed place: its full path, for example `~/.sdlc/install/workflow.md` or `<Project Folder>/.sdlc/project_settings.md`.

### Ticket system operations

`protocol:ticket.md` defines these named sections, so project-setup can check the ticket system covers what the skills rely on:

- `protocol:ticket.md ## Prerequisites`: the ticket system and how to reach the stores.
- `protocol:ticket.md ## Create or check stores`: the four stores, their child tiers and statuses, including shared Research.
- `protocol:ticket.md ## SDLC records in bees`: how to keep the records that have no direct equivalent in the ticket system: updating one body section, Dependencies, Associations, Source References, attached files, citing a ticket's file, Thinking Level tags, marking a Tweak, deleting a ticket and its links, keeping Research from automatic archival, and changing bees records kept in a repo.

Plain operations (create, read, find and update tickets, set status) use the ticket system directly.

### Launcher operations

`protocol:launcher.md` defines these named sections so project-setup can check every operation the skills rely on:

- `protocol:launcher.md ## Main Agents and Child Agents`: what each class is and how a Main Agent and its Child Agents communicate: how the Main Agent sends work and follow-ups, and how a Child Agent reports its result and asks a question, so both sides know how to reach the other.
- `protocol:launcher.md ## Reporting to your Main Agent`: how a Child Agent hands back its result.
- `protocol:launcher.md ## Launching a Main Agent`: start the skill assigned by the Managing Intelligence.
- `protocol:launcher.md ## Launching a Child Agent`: start its assigned skill and keep it a child of its Main Agent.
- `protocol:launcher.md ## Resuming a Child Agent`: continue that Child Agent's recorded session.
- `protocol:launcher.md ## Knowing when a Child Agent's state changes`: how the Main Agent learns that a Child Agent has finished, asked a question or stopped, so it never waits on a Child Agent that is already done.
- `protocol:launcher.md ## Stopping a Child Agent`: stop it and verify that it has exited.
- `protocol:launcher.md ## Reading a Child Agent's context`: read or estimate that Child Agent's context fraction.

Each section must give usable instructions, because a heading alone cannot support the agent lifecycle. The file also describes watching both classes and stopping a Main Agent.

### Thinking Levels

A Thinking Level picks an Agent, model, any effort or mode and any launch template. The caller resolves it before launch, as `protocol:launcher.md` describes, so every session starts on the intended Agent with the intended settings.

- Read each skill's fixed level only from `~/.sdlc/install/templates/thinking-levels.md`, because SDLC owns this mapping across all Projects. Settings can't change it, so ignore any leftover `thinking_levels` block.
- `setting:levels` maps each level (`low` < `medium` < `high` < `xhigh` < `max`) to an `agent` (`claude-code`, `codex` or `cursor`), a `model` and that Agent's own `effort` for Claude Code and Codex, or optional `mode` for Cursor, plus an optional Launcher `template`. Use the format in `~/.sdlc/install/templates/thinking-levels.md`, so setup and callers read the same mapping.
- Optional `setting:main_agent_levels` has the same format and serves only Main Agent launches, so Main Agents can run on a different Agent than Child Agents. A Main Agent uses its level's `setting:main_agent_levels` entry, or its `setting:levels` entry when that setting is unset or has no entry for the level, so Projects without it keep working. A Child Agent always uses `setting:levels`. A skill that runs both ways, such as research, follows how it was launched.

For `code-writer`, `test-writer` and `doc-writer`, the assigned Task's, Bug's or Tweak's `thinking_level:<label>` tag overrides the skill's fixed level, so the Agent, model and any effort or mode follow the work's complexity and risk. A Subtask uses its Task's tag. write-epic and develop-epic set Task tags; define-bug sets Bug tags; write-idea sets Tweak tags. Bugs max out at `high`: define-bug tags `medium` or `high`, and fix-bug launches an `xhigh` or `max` tag at `high`. The Managing Intelligence may ask the User, with a reason, to run one Bug at `xhigh`; on a yes, it tags the Bug `xhigh` and records the yes under the Bug's `## Decisions`, and only then does fix-bug launch it at `xhigh`. A skill, or this file, may launch a Child Agent at a level its text names.

Tag work by engineering difficulty even when part of it needs a tool or path the tag's Agent can't reach, because a level raised only for access changes effort and misstates difficulty. Plan that part on the ticket as a Managing Intelligence step, between Tasks for an Epic: an executor writes and dry-checks a script, and the Main Agent hands off naming it. The Managing Intelligence runs it in its own session or launches a worker with a plain task naming an Agent with access, because its own session may lack that Agent's login or access too, and records the result on the ticket before starting a fresh Run.

If a shipped skill's line is missing, stop, name the shipped mapping file and point to reinstalling SDLC with `install.sh`, because Project settings cannot repair it. If no entry the rules above allow resolves a launch's level, stop and point to project-setup, because it configures the user's Agents and models. When no entry resolves project-setup's own level, the Managing Intelligence chooses its Agent, model and any effort or mode, because setup writes the mappings. A missing Task tag returns to its planning skill, because that skill judges the work's complexity. A missing Bug tag goes to the Managing Intelligence to set, because re-running define-bug only to set a tag would repeat its validation. A Tweak with no tag uses the skill's fixed level.

### Child Agents

Launch Child Agents on the Agent their Thinking Level resolves to through `protocol:launcher.md`, with the skill, ticket IDs and checkout paths, so each runs on the configured tool. Supply resolved settings and Protocol File locations, including the selected Agent's protocol, so each uses the same Project configuration. It reads work from tickets and reports their IDs and unresolved work to the Main Agent, citing any code as `file:line`, so the Main Agent can check it without exploring.

Start Child Agents fresh unless the skill retains them, so unrelated work does not fill context. Start a reviewer fresh for each first review of a piece of work, so it is independent, and retain it to check repairs of its own findings, because it knows what it asked for. When a finding you accept gives the exact wording of a small edit for an executor, send it to your helper: one `code-writer` you launch at `low`, whatever the work's tag, and retain through your Run, because an already-worded edit needs no judgement and the helper makes it without a fresh executor's launch and reading. Send an executor's other repairs to the executor that owns the files, because they need its knowledge of the work. Record and review a helper's edit like any other repair, because who makes an edit doesn't change its checks. Stop each one, as `protocol:launcher.md ## Stopping a Child Agent` says, once its output is saved and your skill won't resume it, and stop any still open before you report or hand off, because an open session keeps holding resources. Each loads its named guides for every assigned repo and may read other repos for context. The Main Agent coordinates their work through files and tickets.

### Context

The Managing Intelligence starts each skill Run in a fresh session. Long sessions slow down, because every turn re-reads the whole context. "Hand off" means a Main Agent records progress on the ticket and stops, and the Managing Intelligence starts a fresh session on the same ticket. Once a Main Agent has run long, it hands off at the next natural break, such as between Tasks or between fix rounds. The Managing Intelligence may also ask it to hand off. A Main Agent that can read its context use also hands off at 75%, because a nearly full context causes mistakes. A Main Agent records its Child Agents' full IDs, and the exact commands it uses to launch them and to run checks outside the session, under `## Progress` where its skill records progress. A host may compact its context, and a summary drops exact IDs and flags.

A develop-epic, fix-bug, idea-review or build-tweak Main Agent leaves reading the Project's code to its Child Agents, because what it reads stays in its context for the rest of the Run. It reads tickets, diffs and its Child Agents' reports, and opens the lines a report cites only to check a finding. To learn how code works, it asks a Child Agent for an answer with `file:line` evidence.

Before resuming a Child Agent you retain, read its context fraction as `protocol:launcher.md` describes, because reuse saves work only while enough context remains. Resume it below 75%; at or above 75%, replace it with a fresh Child Agent that reads the ticket. With no reading, you may still resume it for follow-ups on its own work in this Run, such as a reviewer checking repairs of its own findings or your helper's next edit, because it keeps what it learned; replace it once it has compacted, had 3 follow-ups, or you judge its history long, such as after reading much of the code.

### Checks

In develop-epic, fix-bug and build-tweak, you run Build Commands yourself for the code folders a change touches, skipping only sections marked `none` with a reason and suites the floor in Steps sized to the work doesn't require, and send each failure to the executor that owns the files.

- **Commit check:** before each code-review or test-review and each commit, run Compile, Lint and the tests you judge matter for the change: targeted tests for what changed, any test a Guidance Document names as guarding a budget or invariant the change could affect, and the guards Fast Checks names, so reviewers see code that builds and every commit works, including against rules its ticket doesn't mention. Leave the full suites to the full run, because they rarely catch what targeted tests miss and waiting for them stalls the work.
- **Full run:** Unit Tests and Integration Tests in full for the affected code folders. Run at most one at a time in your Run, because a run on your latest commit covers your earlier ones. Before you hand back an Epic, Bug or Tweak that changed code, other than a test-only Tweak, wait for the full run your skill names to pass on the exact code you hand back, so only working code leaves you; for a bundle, that is all its tickets' changes together.
- **Run time:** if a full run takes longer than the limit `guide:test-guide.md` sets, from its start until its last job ends, split it into parallel jobs where the repo allows, because every hand-back of code waits for it. If it still runs over, tell the Managing Intelligence once in your report, with its run time; they file the split for the repo's owner or a capacity request for the host's owner, because only those owners can shorten it further.
- **Failing tests:** a known failing test fails the check that runs it and blocks handing back finished work, acceptance, merge and release, even one the change didn't cause, and no one may accept it, because a known failure hides new ones and leaves broken code for the next change. Whoever finds it fixes it as their skill fixes its own failures or has the Managing Intelligence file a Bug for it, and the work waits until the suite passes, so it never moves on with the failure. When the Managing Intelligence leaves a failure's known cause, such as a deliberately stale pin, for a later change before hand-back, each check reruns the tests it affects with that cause removed on a copy only, and treats any that still fail as real failures, because the expected failure would otherwise hide them. Runs that diagnose or fix it, and reports of what stopped you, still go ahead, because they clear it.
- **Subtask criteria:** whoever writes a Subtask's `## Acceptance criteria` states only what its executor can verify itself, leaving commit-check and full-run results to these checks, because executors run only targeted checks and reviewers would report the rest unmet.
- **Targeted checks:** for source or test changes, an executor runs Compile, Lint and the tests for what it changed before handing back, limiting each to the changed packages or files where `guide:build-commands.md` allows, because a finding it leaves fails the commit check and costs a repair round.
- **Probes:** make any change you mean to undo, such as a mutation probe showing a test can fail, only on a copy of the tree, because other Agents run checks and commit from your assigned tree at the same time and would test or commit your change.
- **Repairs:** confirm each repair with the checks it affects, and let the next full run confirm them all, because a full run per repair adds little.
- **Reuse:** a check may reuse a passing run if no file it covers has changed since.

### Review findings

req-review on an SRD, product-manager on a Plan or planned Epic, code-review and test-review each check that the design or change works on every path its requirement covers: every code path that does the same job, and every build, runner and harness that exercises it before and after merge, with each runner and harness answering any permission prompt it meets other than one Locked files reserves for the User, because a fix that reaches only one path leaves its requirement unmet on the others.

Skills judge every finding returned by a review skill or product-manager and fix the ones they accept. When you fix a finding, sweep the change for its kind of problem within the files you own, not just the places cited, because each place missed takes another round; report other places to your Main Agent. After a repair round, review again only if it repaired blocker or suggestion findings; decline nits that break no respected rule instead of repairing them, because a review round takes longer than nits are worth. Record each repaired finding with the places its repair and sweep changed under `## Progress` on the reviewed ticket (PRD, SRD, Model Doc, Plan, Epic, Task, Subtask, Bug or Tweak), and each declined or unaddressed finding with its reason on the ticket it concerns, so later skills see what changed and what remains. A round is later only when the Main Agent's launch or follow-up says so, after the same reviewer skill reviewed this work in this loop; otherwise review in full. A later round checks only the recorded repairs, from every reviewer, and the docs or code that refer to them, because the first round read the rest. New work or a new Run starts a fresh review loop, except in idea-review, whose later rounds review only the changes since its last finished round. Any review a skill requires to cover the whole work, such as model-writer's pre-gate review, is always full. Product questions go to the Managing Intelligence, who decides the expected behaviour. So does any finding, even a nit, that one of their decisions breaks existing behaviour, a requirement or a Bug's expected behaviour, with its evidence, because the decision may be wrong.

### Tickets carry the information

Main Agents and Child Agents keep decisions, repair instructions, progress and handoffs on the ticket they concern so later work can continue from the record. A launch, continuation or report names those tickets rather than repeating their contents, because copied instructions can drift from the record.

When work touches credentials, permissions or redacted output, whoever writes an executor's assignment, in a Task, a Subtask or a Bug's or Tweak's `## Progress`, names each security or redaction boundary there: what must stay inside it and which edges to check, so the executor handles them before review rather than in a review round.

"Your ticket" in a skill is the one its Input names or it files; model-writer's is its Model Doc. Add to `## Retrospective notes` without replacing others' notes, because several agents write there.

### Tool feedback

End every Run's report with `Tool feedback:`, because a tool's problems noted only in retrospectives never reach the owner who can fix it. As a Main Agent, before you report or hand off, report each bug or wasted effort you or your Child Agents met in a tool from outside the Project, SDLC included, to the tool's owner through that tool's issue tracker, following `guide:bug-writing-guide.md`, which you load only when you file one. Then list the issues you filed, any you couldn't file with why, or `none` with why. As a Child Agent, list the tool problems you met, with evidence, for your Main Agent to file, or `none` with why.

### SRD revisions

Before write-prd revises a PRD whose Idea has an SRD, the Managing Intelligence stops the Idea's write-epic and develop-epic Runs at the next Task boundary and starts no other Run for the Idea, except write-idea when write-prd's Gate needs it, until it has approved the PRD and run write-srd's revision, because the SRD and any Plan follow the old PRD.

When write-srd revises an SRD that has a Plan, it sets the Plan `draft` and writes the Plan's `## Paused Epics` as `all`, because changed requirements need replanning. For a revision driven by a during-build check, the Managing Intelligence may instead name only the Epics the fix touches, or `none`, an empty list, for a model error or any model-only change the writer proposed, because those change no SR and needn't stop the build. write-srd also adds each Epic its changed SRs reach once the Managing Intelligence has stopped their Runs, because they would otherwise build on changing requirements. Pausing an Epic also pauses the Epics that depend on it, because they would build on changing code. The first Epic added replaces `none`, so no reader takes the list as empty. If the Plan already has `## Paused Epics`, a revision is still in progress: write-srd adds this revision's changed SRs and previously active Epics to `## SRD changes`, and its paused Epics to the list, rather than replacing them. The Managing Intelligence starts a revision only when no write-plan, write-srd or idea-review Run for the Idea is in progress, so write-srd Runs never overlap; a later revision merges into an unfinished one. It stops paused Epics' write-epic and develop-epic Runs at the next Task boundary, and stops a Model Doc's during-build model-writer Run before write-srd changes that Model Doc, because its result won't be current. The revision lasts while the list exists, and an Epic it doesn't name is **unpaused**: write-epic and develop-epic may work on it with the Plan and SRD `draft`. Before write-plan sets an unpaused Epic `draft`, the Managing Intelligence stops its Runs and write-plan adds it to the list, as it does each Epic it adds, so two writers never share an Epic. write-plan removes the list once the revised Plan's status is set.

### Work outside the ticket

If you find work outside the current Idea, Tweak or Bug, such as a refactor, a new defect or a missing feature, record it on the ticket and suggest it to the Managing Intelligence as a new Idea, Tweak or Bug. Don't take it on, because whether to do it is their call, except a failing test that blocks your work, which the Checks rule covers. A problem in a tool from outside the Project goes to its owner as Tool feedback instead, because the Project can't fix it.

### Questions and stops

When you need an answer or can't continue, stop and say why. Never guess past missing or ambiguous information.
