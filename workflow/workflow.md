# SDLC workflow

This is the core every skill loads. Topic files beside it in `~/.sdlc/install/` hold rules only some skills need:

- `workflow-flows.md`: Flows (Idea, Tweak, Bug, Skills, Bundles, Research and RCCA), Approvals and acceptance, Managing Intelligence retrospectives and SRD revisions.
- `workflow-worktrees.md`: Worktrees, Launch folder, Parallel Epics and Merging Bugs and Tweaks.
- `workflow-agents.md`: Skills Child Agents run, Steps sized to the work, Thinking Levels, Child Agents and Context.
- `workflow-checks.md`: Build Commands and Checks.
- `workflow-reviews.md`: Review findings.
- `workflow-models.md`: what to model, gating, during-build and inductive checks, and the Model Check section.
- `workflow-intake.md`: Intakes and Resolvers.
- `workflow-filing.md`: Filing tickets, for write-idea, write-tweak, write-bug and write-skills.
- `workflow-protocols.md`: the sections the Ticket System and Launcher Protocol Files must define.

Your skill's Loading SDLC names the files it reads, so a short Run doesn't pay for rules it never uses. Read each in full. When your work reaches a rule in a file your skill doesn't name, such as one a reference points to, read that file before acting, because a reference doesn't carry the rule. The Managing Intelligence reads them all, because it runs every flow.

## Terms

- **Managing Intelligence:** the person, or an AI acting for one, who chooses skills, starts Main Agents, answers questions, tests results and writes retrospectives.
- **User:** the person the Managing Intelligence acts for, or the Managing Intelligence itself when it is a person.
- **Agent:** the AI coding tool SDLC runs in: Claude Code, Codex CLI, Cursor or, for Child Agents only, Droid.
- **Main Agent:** an Agent started by the Managing Intelligence to run one skill and report back.
- **Child Agent:** an Agent started by a Main Agent to run one skill for it and report back. The Launcher keeps the parent–child relationship. `~/.sdlc/install/workflow-agents.md` lists the skills Child Agents run.
- **Launcher:** the program that launches, resumes, watches and stops Main Agents and Child Agents, keeping their parent–child relationships.
- **Launcher Protocol File (`protocol:launcher.md`):** instructions for Launcher operations and Child Agent context readings. `setting:launcher` selects `~/.sdlc/install/protocols/launcher-<launcher>.md`; `setting:ticket_system` selects `protocol:ticket-<ticket_system>.md` there.
- **Project:** the software the Managing Intelligence builds with SDLC, with its repos, settings and tickets.
- **Project Folder:** the folder a Project lives in, holding its repos and their worktrees (see Project Folder, paths and worktrees).
- **`.sdlc` Folder:** a folder named `.sdlc` holding a user's own Guidance Documents. The Project Folder's also holds the Project's settings, and `~/.sdlc` the default settings.
- **Guidance Document:** one of seven instruction files: `guide:engineering-best-practices.md`, `guide:test-guide.md`, `guide:doc-writing-guide.md`, `guide:build-commands.md`, `guide:release-guide.md`, `guide:bug-writing-guide.md` and `guide:research-guide.md`. They set the Project's engineering, testing, documentation, build, release, Bug and research rules.
- **Build Commands:** see `~/.sdlc/install/workflow-checks.md`.
- **Formal Model:** a formal specification checked by a model checker. **Model checking** means running that checker. A **Model Doc** is a Doc under the Idea, next to the PRD and SRD, that holds a Formal Model, its attached files, review notes and checker results. `~/.sdlc/install/workflow-models.md` defines its kinds of check.
- **Wording work:** changes to the plain-English skills, prompts or agent guides a Project ships or keeps for Agents to follow. Outside the Skills flow, code-writer writes it and code-review reviews it, as they do source, even where a code change leaves it wrong, and it is never documentation for doc-writer, doc-review or fix-bug's Docs only pipeline, because they follow the doc guide. Its writer and reviewer follow the `skill-writing` skill, found where your Agent Protocol File says skills are installed, in place of the code craft in `guide:engineering-best-practices.md` and `guide:test-guide.md`, because that craft judges code and tests can't show that wording is clear or consistent. Any rule a Guidance Document sets for such text or for every change still applies, because only the User waives a guide rule. It is tested like docs, as `~/.sdlc/install/workflow-agents.md`'s Steps sized to the work says; text that code loads is also data or config, so the tests that load it still run.
- **Default Fallback File:** the default copy of a Guidance Document shipped with SDLC, in `~/.sdlc`, used only where no user copy of that Guidance Document is found.
- **Protocol Files:** the SDLC Ticket System, Launcher and Agent Protocol Files, each holding everything specific to one ticket system, Launcher or Agent. `protocol:ticket.md` means the Ticket System Protocol File selected by `setting:ticket_system`.
- **Dependency:** a link meaning one ticket can't start until another is `done`, such as between Epics or between Tasks.
- **Association:** a link between related tickets where neither waits on the other, such as a Plan and its Idea, or an SRD and a Research ticket it cites.
- **Source Reference:** a link to a ticket's origin outside the ticket system, such as a GitHub issue or file. write-prd and define-bug use it to establish requirements. Where it conflicts with an Idea's or Tweak's approved text, the approved text wins, because write-idea's and write-tweak's revisions record later direction from its owner, as Respected rules says. Downstream skills use the requirements on the tickets so external changes cannot silently change their scope.
- **Resolver:** the instructions for reading one kind of Source Reference, selected by its kind, with optional overrides in `setting:resolvers` (a GitHub URL uses `github`, a file path uses `file`), chosen as `~/.sdlc/install/workflow-intake.md` says.
- **Intake:** the file of instructions for taking in new Ideas, Tweaks, Bugs or Skills tickets, whose path `setting:new_idea_intake`, `setting:new_bug_intake` or `setting:new_skills_intake` holds. write-idea, write-tweak, write-bug and write-skills also accept plain text describing the work or defect unless `setting:intake_required` is `yes` (see `~/.sdlc/install/workflow-intake.md`).
- **Run:** one execution of a skill, from its first steps to its report.
- **Thinking Level:** the Agent, model, any effort or mode and any launch template a session runs with (see `~/.sdlc/install/workflow-agents.md`'s Thinking Levels).

## Stores and ticket terms

| Store | Top-level ticket | Child tiers |
|---|---|---|
| Ideas | Idea | Doc |
| Plans | Plan | Epic → Task → Subtask |
| Bugs | Bug | None |
| Research | Research ticket | Report |

- An Idea is a piece of software to build: a feature, a change or a product.
- A Tweak is a user-visible change in one area whose behaviour the User, or the program manager as `~/.sdlc/install/workflow-flows.md`'s Flows says, has specified: an Ideas-store ticket, marked as `protocol:ticket.md` says, with no Docs and only the Tweak flow.
- A Skills ticket is work done mostly by writing or changing skills, the plain-English text Wording work covers: an Ideas-store ticket, marked as `protocol:ticket.md` says, with only the Skills flow. Its children, filed in the Doc tier and tagged with their kind as `protocol:ticket.md` says, are markdown tickets, each a new or changed skill, and coding tickets and documentation tickets, each a new or changed code piece or doc that build-tweak builds as it builds a Tweak.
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

The Managing Intelligence's transitions, and the approvals a scope revision resets, are in `~/.sdlc/install/workflow-flows.md`'s Approvals and acceptance.

## Shared rules

### Every Run

- Stop before any change, naming the file, if a file the Run needs is missing, empty or unreadable. That covers the `SKILL.md`, a workflow file, a Protocol File, and a Guidance Document with neither a user copy nor a Default Fallback File. A missing store stops the Run the same way; point to project-setup.
- If your skill's Gate fails, change nothing and say why.
- Gates guard a skill's own steps, not the preparation for them. The Managing Intelligence may have approved work done early or in parallel, such as drafting release notes during the last review, as long as each ticket has one writer and nothing irreversible (merge, push, release, deletion) happens before its Gate. The gated skill then re-checks that work.
- The Managing Intelligence runs no skills itself, except skills-planner in the Skills flow, whose edits it may hand to a Main Agent. It assigns each other workflow skill to a Main Agent, which launches the Child Agents its skill names.
- After a compaction, re-read every workflow file, Protocol File and Guidance Document you loaded, as your skill says to read them, because summaries can omit their rules.
- Report pass, fail or not applicable for every required check and gate in the `SKILL.md` and its Guidance Documents, and name the Guidance Document copies or Default Fallback Files used.

### Project Folder, paths and worktrees

- **Project Folder:** the nearest folder, from the working directory up, that holds `<Project Folder>/.sdlc/project_settings.md`. If there is none, the Project Folder is the folder the Agent started in, and settings come only from `~/.sdlc/default_project_settings.md`. Project Folders don't nest, so each folder resolves one Project's settings. Projects may share Research through `setting:research_location`.
- **Repos:** the Project's repos are its main checkouts under the Project Folder.
- **Git:** project-setup may clone or create repos but commits nothing. write-idea, write-tweak, write-bug, write-skills, write-prd, write-srd, req-review, write-plan, write-epic and research work without git, and skill-review only reads repos. develop-epic, idea-review, fix-bug, build-tweak, write-skill-file, configure-worktree, teardown-worktree, release, the Managing Intelligence's Bug, Tweak, Skills ticket and Epic git work and a Main Agent making skills-planner's edits or Skills ticket git work handed to it make repository changes only inside repo checkouts. define-bug reproduces defects in main checkouts without editing repository files, and rcca only reads repos.
- **Worktrees and launch folders:** where they live, how they're recorded and where an Agent that writes in them starts are in `~/.sdlc/install/workflow-worktrees.md`.
- **Guidance Documents come from the main checkout,** because the main checkout holds the approved copies. Load only the guides your skill or the Tool feedback rule names, for every repo you're assigned; a Child Agent may also read other repos for context. For each guide you load, read copies in the main checkout's `.sdlc` (or the current code folder's, outside a repo), then parent `.sdlc` folders and `~/.sdlc`. Combine copies cumulatively; the User settles conflicts, as Respected rules says. With no user copy, use `~/.sdlc/<name>-default-fallback.md`.
- **Home files are shared:** `~/.sdlc`'s guides and `default_project_settings.md` apply to every Project on the host, so only the host's owner changes them, with the User's approval; no other Agent edits them, even with that approval or as Locked files allows. Put a Project's guidance in its own `.sdlc` copies, or a shared parent folder's other than `~/.sdlc` when the Project uses one. To put a rule on every Project, ask that owner.
- **Commits:** commit per repo. Each commit of a ticket's work names that ticket and holds only its work, so each ticket can be reverted; merge, revert and release commits follow the rule that calls for them. A Task gets one commit per repo it changes; a Bug's or Tweak's later Runs, such as after failing the Managing Intelligence's testing, a merge conflict or a bundle's re-run, add commits on top of its earlier ones, so reviewed and tested commits stay as they were.
- **Pushing:** push only as the Project's `guide:release-guide.md` allows.

### Settings

Read settings only from `<Project Folder>/.sdlc/project_settings.md`, then `~/.sdlc/default_project_settings.md`. A setting with one value is a `<name>: <value>` line, and a map setting, such as `setting:levels`, is a `## <name>` section with one line per entry; a setting is unset only when neither form appears. The first file naming a setting supplies its whole value, so a Project's setting replaces the default cleanly rather than mixing with it.

`setting:research_location` locates Research tickets, Reports and artifacts through the Ticket System Protocol File, including linked Research. A home default shares Research across Projects because answers may serve more than one Project; a Project setting overrides it. Research always uses the requesting Project's guidance.

`setting:child_watch_command` is optional: it names a host's command that waits on Child Agents, as `protocol:launcher.md ## Knowing when a Child Agent's state changes` describes. When the command has an after-send form, make it a map with `command: <command>` and `after send: <form>`, such as `after send: --sent <id>`, so Agents can pass a just-sent Child Agent's id in that form; the form must hold back that Child Agent's earlier state until it shows `pending`, `working` or a state other than that one, or about 2 minutes pass, with a longer timeout than that hold, because that state can outlast the send. When it is unset or empty, or an Agent reaches agent-director only through MCP, that section's fallback applies, so its absence never stops a Run.

`setting:related_projects` is optional: one `<Project Folder>: <scope file>` line per Project that owns some work, its Markdown scope file, kept by that Project, saying what belongs there and, under `## Before starting`, what to check first. A skill that finds work a scope file places in another Project reports that Project to the Managing Intelligence, which hands the work over, moving any filed ticket, so the owning Project builds it. When the setting is unset, no skill checks scope.

`setting:program_manager` is optional: it names a program manager, such as a bot, that approves Tweaks in the User's place and settles the scope of those the User didn't ask for, as `~/.sdlc/install/workflow-flows.md`'s Flows and Approvals and acceptance say, so the User scopes and approves only the Tweaks that need them. Unset or `none`, which lets a Project drop a home default, the User scopes and approves every Tweak.

If a setting the Run needs is missing from both files, stop before any change and point to project-setup.

Record Dependencies, Associations and Source References, and cite tickets' files, as the Ticket System Protocol File says, or as `setting:ticket_links` says where that file doesn't cover one.

### Proposals

A proposal is a suggested fix, design or implementation, or a suggested answer to a research question, from a reporter, a source or the User, even in answer to a skill's question, unless the User states it as a requirement. Outcomes and constraints the User sets, the scope choices `~/.sdlc/install/workflow-flows.md`'s Flows settles before filing, a Tweak's required behaviour included, and decisions in answer to a skill's questions by the User, or the program manager as Flows says, stay direction, because the User, or the program manager in their place, made them. When unsure, ask the Managing Intelligence, which asks the User, or the program manager as Flows says, whenever they haven't said. Keep a proposal off tickets, sources the Managing Intelligence writes and launches, except to write-idea, write-tweak, write-bug and write-skills, which leave it out, until a worker records its comparison, because an Agent that reads one first anchors on it and may miss a better design. write-idea, write-tweak, write-bug and write-skills file only facts and direction, leaving out the proposal and any mention of it. Likewise, a skill recording a Source Reference's or the Managing Intelligence's input, such as define-bug or write-prd, and whoever asks a research question leave out any proposal. Each reports what it left out to the Managing Intelligence, which keeps each proposal, including one the User gives it directly, in one file per ticket ID in `<Project Folder>/.proposals/`, read by no skill. It moves the file to the ID of any ticket that replaces its ticket, and removes it once the ticket is `invalid`, or `done` and, if it has worktrees, merged, because a reopened ticket's fixer still asks for it. define-bug, write-prd, write-srd, fix-bug, build-tweak, research and their Child Agents work from the ticket and read its Source Reference only after recording their own analysis, or ask the Agent that launched them for the facts they need from it, because a source can hold a proposal inline and reading it first anchors them. At the step their skill names, once their own approach exists, write-prd, write-srd, fix-bug, build-tweak and research always ask whoever launched them for any proposal: the Managing Intelligence answers with any it holds or "none", and a Main Agent relays the question to it, because only the Managing Intelligence keeps proposals. write-prd weighs a proposal's behaviour and write-srd its design, and research that write-srd launched skips this step, because write-srd's comparison covers it. They record where theirs differs and why under `## Progress`, or in the Report for research, and ask the Managing Intelligence before adopting the proposal.

### Respected rules

Respected rules are every guide in use, the files guides point to, documented product design and recorded directions: approved Idea, Tweak or PRD text, an approved Skills ticket's goal and plan, and any direction a ticket attributes to the User; a proposal, as Proposals defines it, is not a direction. Documented product design is the design the Project's docs and SRDs describe. Every Agent and the Managing Intelligence follows respected rules, locked or not, and only the User changes or waives one, however small the departure, because they are the User's decisions. The exception is approved Tweak behaviour the program manager scoped, as `~/.sdlc/install/workflow-flows.md`'s Flows says: it is the program manager's direction, which it changes by revising the Tweak, with no waiver and within that file's Approvals and acceptance, because the User handed it that scope; behaviour the User stated or confirmed stays the User's. A change the User makes through approved Idea, Tweak or PRD text, or a later direction, replaces the rule and needs no waiver. Within the scope of an Idea's approved PRD, though, the software design (what an SRD covers) that docs and SRDs describe, an earlier accepted Idea's SRD in the same product included, is not a respected rule, apart from User directions it records; guides and the files they point to stay respected even where they set software design. The Managing Intelligence changes that design, so Agents take a departure from it to the Managing Intelligence rather than decline it, and write-srd records the change on that Idea's SRD, because the User leaves software design inside an approved Idea and PRD to the Managing Intelligence. A waiver of any respected rule counts only when a ticket the work belongs to (its own ticket, its parents, its Idea and the Idea's PRD and SRD, and, for a whole Idea, any ticket in its Plan) records the User's approval, with its date, under `## Guide exceptions`, naming the rule, so writers record and reviewers check every waiver in one section.

- No Main Agent or AI Managing Intelligence declines or settles a finding that work breaks a respected rule: fix the work, or the Managing Intelligence asks the User or, for its own direction, the program manager, which keeps it or revises the Tweak, because declining it would waive the rule for its owner. Whoever owns the ticket's record, or the Managing Intelligence when no Run does, writes any waiver under its `## Guide exceptions`.
- Record a User direction meant for later work in a guide or a file it points to, because gates read guides, not every ticket.

### Locked files

Locked files are the files `setting:locked_files` lists, one per line, absolute or relative to the Project Folder, a repo file's path covering its worktree copies. Locking keeps an Agent from rewriting the rules its own work is judged by. Unset, it means both settings files and every Guidance Document copy that holds rules itself. A pointer guide, one that only points to other files, isn't locked, because only a malicious Agent would repoint one to escape a rule; list a pointed-to rule file to lock it.

- No Main Agent or Child Agent edits a locked file, except one project-setup creates; one needing a change reports it as a gap, with the proposed text. An AI Managing Intelligence tells the User why, then makes the edit itself once the User approves, committing a repo file in its main checkout, or, for a change a merge waits on, in that merge's base checkout (`~/.sdlc/install/workflow-worktrees.md`'s Worktrees rule); a host may enforce this with read-only sandboxes and a permission prompt only the User answers.
- A branch that changes a locked file merges only with the User's recorded OK; teardown-worktree's Gate checks this, as the Managing Intelligence does before its own merges.

### References

Use these references, each in one pair of backticks, so an Agent knows whether to read a setting, walk up for a Guidance Document or open a Protocol File:

- A setting: `setting:<name>`, for example `setting:research_location`, in the settings files above.
- A Guidance Document: `guide:<file>`, for example `guide:research-guide.md`, found by the Guidance Document walk.
- A named guide section: `guide:<file> ## <Section>`, for example `guide:build-commands.md ## Integration tests`.
- A Protocol File: `protocol:<file>`, for example `protocol:agent-codex.md`, under `~/.sdlc/install/protocols/`; `protocol:launcher.md` means the file selected by `setting:launcher`.
- A named protocol section: `protocol:<file> ## <Section>`, for example `protocol:launcher.md ## Launching a Child Agent`.
- A file with one fixed place: its full path, for example `~/.sdlc/install/workflow-checks.md` or `<Project Folder>/.sdlc/project_settings.md`.

### Sessions and hand-offs

The Managing Intelligence starts each skill Run in a fresh session, except skills-planner, which it follows in its own. Long sessions slow down, because every turn re-reads the whole context. "Hand off" means a Main Agent records progress on the ticket and stops, and the Managing Intelligence starts a fresh session on the same ticket. Once a Main Agent has run long, it hands off at the next natural break, such as between Tasks or between fix rounds. The Managing Intelligence may also ask it to hand off. A Main Agent that can read its context use also hands off at 75%, because a nearly full context causes mistakes. A Main Agent records its Child Agents' full IDs, and the exact commands it uses to launch them and to run checks outside the session, under `## Progress` where its skill records progress. A host may compact its context, and a summary drops exact IDs and flags.

### Tickets carry the information

Keep only the work's current state on the ticket it concerns, so later work continues from it unconfused by old decisions: write each settled decision into the ticket's own wording, list what is still wrong or undecided under `## Open` until whoever settles an item deletes it, and rewrite `## Progress` in place. Keep no decisions section, change log, per-round history or revision notes, though round numbers may name work, and name who decided only where a rule needs it, such as a User direction or waiver. A launch, continuation or report names those tickets rather than repeating their contents, because copied instructions can drift from the record. A Child Agent reads its work from tickets and reports their IDs and unresolved work to its Main Agent, citing any code as `file:line`, so the Main Agent can check it without exploring.

State the User's direction on tickets and docs as a plain paraphrase that keeps every requirement and adds none, so the ticket stands on its own. Never paste the User's chat, quoted or as "User (date time): …" lines, or cite their messages as sources, because chat is informal shorthand, Agents can't read it and readers need a clear statement. Copy exact data the User gives, such as error text, commands, paths and values, and cite external documents by their own link or path, because later work matches it exactly.

When work touches credentials, permissions or redacted output, whoever writes an executor's assignment, in a Task, a Subtask or a Bug's or Tweak's `## Progress`, names each security or redaction boundary there: what must stay inside it and which edges to check, so the executor handles them before review rather than in a review round.

"Your ticket" in a skill is the one its Input names or it files; model-writer's is its Model Doc. Write retrospective notes in `retrospective-notes.md`, attached to your ticket through `protocol:ticket.md` unless already there, adding to others' notes, because the Managing Intelligence builds the retrospective from them and several agents write there.

### Changelogs

For each changelog a repo keeps, every Idea, Tweak, Bug or Skills ticket whose work the changelog would list gets one note file in a `changelog.d/` folder beside it, named with that ticket's ID and in the changelog's entry format, including the section it goes under when the changelog groups entries. Whoever writes the work's docs adds or updates the note, and whoever reviews them checks it. No work edits the changelog itself, because when a release branch merges back into main, git silently files entries main gained meanwhile under the shipped release. Release joins the notes in the work it releases, never notes only main's newer commits hold, into the changelog under that version and deletes them in the same commit, so a merge never moves a note between releases; any README in `changelog.d/` stays. A fix the open release must ship branches off the release branch, which the Managing Intelligence names as its base, and, unless main already holds it, reaches main only through the release's merge back, because merging its own branch into main brings in the release's unpublished commits or, after the merge back, a note the release deleted. In the merge back's merge commit, release deletes from main every note a commit on the release branch deleted, because a merge keeps a note main gained after the branches split, such as one a fix brought to main first. A repo adopting this moves its unreleased entries into notes, the only other edit to the changelog, in one change landed with no release branch open. A changelog a tool generates from commits gets no notes. Take a guide rule that edits the changelog directly or ships a fix to a release branch another way to the Managing Intelligence, because only the User changes a guide rule.

### Tool feedback

End every Run's report with `Tool feedback:`, because a tool's problems noted only in retrospectives never reach the owner who can fix it. As a Main Agent, before you report or hand off, report each bug or wasted effort you or your Child Agents met in a tool from outside the Project, SDLC included, to the tool's owner through that tool's issue tracker, following `guide:bug-writing-guide.md`, which you load only when you file one. Then list the issues you filed, any you couldn't file with why, or `none` with why. As a Child Agent, list the tool problems you met, with evidence, for your Main Agent to file, or `none` with why.

### Failing tests

A known failing test fails the check that runs it and blocks handing back finished work, acceptance, merge and release, even one the change didn't cause, and no one may accept it, because a known failure hides new ones and leaves broken code for the next change. Whoever finds it fixes it as their skill fixes its own failures or has the Managing Intelligence file a Bug for it, and the work waits until the suite passes, so it never moves on with the failure. When the Managing Intelligence leaves a failure's known cause, such as a deliberately stale pin, for a later change before hand-back, each check reruns the tests it affects with that cause removed on a copy only, and treats any that still fail as real failures, because the expected failure would otherwise hide them. Runs that diagnose or fix it, and reports of what stopped you, still go ahead, because they clear it.

### Work outside the ticket

If you find work outside the current Idea, Tweak, Bug or Skills ticket, such as a refactor, a new defect or a missing feature, record it on the ticket and suggest it to the Managing Intelligence as a new ticket of the kind it fits. Don't take it on, because whether to do it is their call, except a failing test that blocks your work, which Failing tests covers. A problem in a tool from outside the Project goes to its owner as Tool feedback instead, because the Project can't fix it.

### Questions and stops

When you need an answer or can't continue, stop and say why. Never guess past missing or ambiguous information.
