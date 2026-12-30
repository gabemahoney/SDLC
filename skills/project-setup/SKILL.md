---
name: project-setup
description: "Set up or repair a Project's settings, ticket stores and Guidance Documents, from a Project Template or an interview, apply or draft one approved guidance change to named files, or save a Project as a Project Template."
---

# project-setup

## Purpose

Set up an existing or empty Project Folder before other SDLC skills run. Re-running repairs or completes the setup. You also save a Project's setup as a Project Template, so other Projects can reuse it.

A **Project Template** is a named bundle of setting values and Template Guides in its own folder, `~/.sdlc/templates/<name>/`. A **Template Guide** names a Guidance Document, the file that supplies it, and whether it is linked or copied. `install.sh` never writes there, so templates survive SDLC upgrades. Project Templates below describes the format.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-agents.md` for Child Agents, steps and Thinking Levels, `~/.sdlc/install/workflow-checks.md` for Build Commands and checks, `~/.sdlc/install/workflow-models.md` for model checks, `~/.sdlc/install/workflow-intake.md` for intakes and Resolvers and `~/.sdlc/install/workflow-protocols.md` for the Protocol File sections to check.

## Input

The Project Folder resolved by `~/.sdlc/install/workflow.md`, and the Managing Intelligence's request. The request may name a Project Template in plain words, such as "set up ~/projects/foo using the github-intake template"; treat that name as the template's, never the Project's. It may instead ask you to save the Project as a named template; then follow Saving a Project Template instead of the Steps. It may instead ask you to apply or draft one approved guidance change, such as a guide or a repo's `CLAUDE.md` approvals, to named files; then follow Applying a guidance change instead of the Steps. Interview the Managing Intelligence for everything a template leaves out.

## Required Reading

- **Settings:** Project and defaults, when present, for existing choices.
- **Protocols:** the Agent Protocol Files for each selected Agent (`protocol:agent-claude-code.md`, `protocol:agent-codex.md`, `protocol:agent-cursor.md` or `protocol:agent-droid.md`) and the Ticket System Protocol File selected by `setting:ticket_system`, for installation and ticket operations.
- **Thinking Levels:** `~/.sdlc/install/templates/thinking-levels.md`, for the format of `setting:levels`, `setting:main_agent_levels` and level profiles.
- **Project Template:** `~/.sdlc/templates/<name>/template.md`, when the request names one, for its settings and Template Guides.
- **Code folders and Guidance:** confirmed folders and their inherited Guidance Documents, for commands and existing guidance.

## Gate

When the request names a Project Template, run only if `~/.sdlc/templates/<name>/template.md` exists and is readable, because a silent fallback to a full interview would set the Project up by hand without the Managing Intelligence knowing. Otherwise, stop and name the template you couldn't find.

Missing settings, stores and Guidance Documents are repaired here rather than triggering the shared missing-file stop. Ask the Managing Intelligence to settle missing or invalid settings.

## Steps

1. **Settle the Project Folder and code folders.** If another Project exists above or below, the Managing Intelligence chooses that Project or another folder, because Project Folders cannot nest. Create `<Project Folder>/.sdlc/project_settings.md` if absent. Propose existing repos as code folders; move or clone any selected outside folder into the Project. If none exist, offer a new repo in a subfolder they name, or continue without code.

2. **Set the configuration.** Apply the named template's settings as Project Templates below describes. Follow the Settings guidance below for every setting it leaves out, interviewing the Managing Intelligence, including the intakes.

3. **Create or check stores.** Follow the Ticket System Protocol File for the four stores, child tiers and statuses in `~/.sdlc/install/workflow.md`. Keep stores at the top level so each can be listed independently. Check Research tickets, Reports and artifacts can be read and written at `setting:research_location`. Disable automatic Research archival so accepted evidence remains available. If the protocol lacks a link type, agree its representation with the Managing Intelligence and record it in the Project's `setting:ticket_links`.

4. **Set up guidance.** Apply the named template's Template Guides as Project Templates below describes. Follow Guidance below for every confirmed code folder and every guide the template leaves out. Project-wide release and research guidance also applies when there is no code folder.

5. **Check the installation.** Check `~/.sdlc/install/workflow.md`, every workflow file it lists, and every Main Agent and Child Agent skill for each selected Agent in your install scope, so each tool can run the workflow. Check `~/.sdlc/install/templates/thinking-levels.md` has a line for every shipped skill, because a missing line stops every launch of that skill. Report missing files or lines and direct the Managing Intelligence to run `install.sh` at the root of an [SDLC checkout](https://github.com/gabemahoney/SDLC). Check the selected Ticket System Protocol File's prerequisites and every named section in `~/.sdlc/install/workflow-protocols.md`'s Ticket system operations for usable instructions. Check the selected Launcher's prerequisites and every named section in `~/.sdlc/install/workflow-protocols.md`'s Launcher operations, including usable instructions for how a Main Agent and its Child Agents communicate (sending work and follow-ups, reporting results, asking questions), reading Child Agent context, watching both classes and stopping Main Agents. Naming the sections isn't enough; each must say how. Check each used Agent Protocol File explains the Main Agent's own context reading or why it skips that check, and says under `## Blocking waits` how it runs a wait, because the Launcher's waits rely on it. Follow each one's installation prerequisites, so setup accounts for the Agent's capabilities. Stop and name missing files, sections or instructions, because later skills rely on them.

## Child Agents

None.

## Writes

Write the files your Run creates; for any other file `setting:locked_files` lists, report the exact change for the Managing Intelligence to make, as `~/.sdlc/install/workflow.md`'s Locked files says, and stop before any step that depends on it, because the saved configuration is unchanged until then.

- Project settings and agreed default settings, including `setting:ticket_links` when needed.
- Ideas, Plans and Bugs stores, and Research at `setting:research_location`.
- User Guidance Documents at the agreed locations, including Template Guides in the Project Folder's `.sdlc`.
- A Project Template in `~/.sdlc/templates/<name>/`, only when the request asks you to save one.
- Only the named files, or their drafted text, for a guidance change.

## Done

For a guidance change, report only the named files and what changed, or the drafted text, for each. Otherwise, report the Project Folder, the Project Template applied or saved, any `thinking_levels` block you removed, any incomplete setup or failed installation checks, and an unset or empty `setting:child_watch_command`. Guidance written in repos needs a commit by the Managing Intelligence, because you make no commits. Next: write-idea, write-tweak, write-bug or write-skills, or project-setup with the saved template for another Project.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Settings guidance

A Project Template's value answers that setting's question, so don't ask it. Check the value as you would the Managing Intelligence's answer and report a failing one the same way, so a template can't bypass setup's checks. Write template values to Project settings only, because home defaults affect other Projects.

For each setting, the Managing Intelligence chooses a default or Project value. Preserve an existing chosen value. When a template value differs from the Project's existing value, show both and have the Managing Intelligence choose, so a template never silently overwrites an earlier choice. Using a default removes the Project override. Adding or changing a home default follows `~/.sdlc/install/workflow.md`'s Home files are shared rule, because it affects every Project on the host.

Apply and save only settings named in this skill. Remove a `## thinking_levels` block from Project settings, because it is left over from SDLC before 3.0.0 and has no effect; report one in home settings for the host's owner. Remove other unnamed content only with the Managing Intelligence's OK, because it may be the user's notes. Report unnamed settings in a Project Template, because you write a template only when saving one.

- **`setting:ticket_system`, `setting:launcher` and `setting:prd_template`:** offer existing defaults together, then individual choices. When missing, suggest `bees`, `agent-director` and `~/.sdlc/install/doc-templates/prd.md`. A custom `setting:prd_template` is a file path because the PRD covers the whole Project.
- **Intakes and Resolvers:** settle `setting:new_idea_intake` and `setting:new_bug_intake`, suggesting `~/.sdlc/install/intakes/interview.md` when unset, offer optional `setting:new_skills_intake` for Skills tickets, and ask whether every new ticket must come through them, setting `setting:intake_required` to `yes` if so, or to `no` if not and a default sets `yes`, because a missing Project value inherits the default. Offer optional `setting:resolvers` entries for custom or overridden kinds as `~/.sdlc/install/workflow-intake.md` describes, so user files survive upgrades and unmapped kinds use shipped Resolvers. Check the selected files and their prerequisites, so intake and source reading can run.
- **Agent mappings:** offer `setting:levels` in the format in `~/.sdlc/install/templates/thinking-levels.md`, so the Managing Intelligence can choose an Agent, model, its own effort and any launch template for each of `low`, `medium`, `high`, `xhigh` and `max`. Offer optional `setting:main_agent_levels` in the same format for any levels where they want Main Agents to run differently; leave it unset otherwise, because Main Agents then use `setting:levels`. Offer an optional level profile in the same format for each Agent a Managing Intelligence on the host runs in, such as `setting:levels_codex` with any `setting:main_agent_levels_codex`, as `~/.sdlc/install/workflow-agents.md` describes, and check each profile as the pair it replaces is checked below. Report a `levels_<agent>` or `main_agent_levels_<agent>` block whose `<agent>` isn't `claude-code`, `codex` or `cursor`, or a `main_agent_levels_<agent>` with no `levels_<agent>`, because callers ignore it. When Project settings set `setting:levels` or `setting:main_agent_levels` and a home profile exists, tell the Managing Intelligence that bots on that profile's Agent ignore the Project block, and offer a Project profile, because the home profile stays in force. Have them supply missing or corrected entries, checking Cursor models as `protocol:agent-cursor.md ## Models` says, so each Cursor level names a usable model. Keep `droid` out of `setting:main_agent_levels` and give each level `setting:levels` maps to it a `setting:main_agent_levels` entry on another Agent, because Droid never runs a Main Agent. Check every Agent these settings name is installed with its skills, Droid's being the Codex installation `protocol:agent-droid.md ## Prerequisites` names, and each entry's launch template, as its Agent Protocol File's `## Launch template` selects, exists, sets the entry's model and effort or mode, and uses the host's installed Agent as `protocol:launcher.md ## Prerequisites` says, so each configured level can launch as configured.
- **`setting:research_location`:** offer the existing `setting:research_location`; otherwise recommend a shared location such as `~/research/tickets`, because answers can serve other Projects. A shared choice goes in default settings with the Project override removed; a Project-local choice goes in Project settings. Store folder locations as absolute paths so all working directories resolve them alike.
- **`setting:child_watch_command`:** offer it when the host ships a command that waits on Child Agents, as a home default in `~/.sdlc/default_project_settings.md`, because it belongs to the host rather than the Project. Check it meets `protocol:launcher.md ## Knowing when a Child Agent's state changes`: it takes Child Agent ids, returns when any leaves `pending` or `working`, and prints `<id> <state>`, or on a timeout prints exactly one `timeout` line, exiting 0 either way. Check any after-send form it has meets the contract that section gives, and record it there as a map, because Agents learn the form only from the setting. If the host ships no qualifying command, leave it unset and report it in Done, because the Launcher Protocol File's fallback fills context with a model turn on every re-check.
- **`setting:related_projects`:** offer it in Project settings when another Project owns some of this Project's likely work, and check each scope file exists.
- **`setting:program_manager`:** offer it when the User wants a program manager to approve Tweaks in their place, and save a program manager's name only when the Managing Intelligence reports the User choosing it, with the date, because it hands over their approvals. When the User wants no program manager but a default names one, save `none`, because a missing Project value inherits the default.
- **`setting:locked_files`:** have the User choose which rule files to lock, offering the default in `~/.sdlc/install/workflow.md`'s Locked files and each file a guide points to that holds rules, because the default leaves pointed-to files out and many are ordinary docs.

## Guidance

Use existing copies as the starting point. Locate each guide as `~/.sdlc/install/workflow.md` describes. When a guide points to another file, resolve its path relative to the pointer file's folder.

For `guide:engineering-best-practices.md`, `guide:test-guide.md` and `guide:doc-writing-guide.md`, use the template's Template Guide or have the Managing Intelligence choose their own guide or the default. Offer defaults together before individual choices. If inherited user copies prevent a chosen default from applying, they decide whether to keep or remove those outside `~/.sdlc`; for a `~/.sdlc` guide, they ask the host's owner, as `~/.sdlc/install/workflow.md`'s Home files are shared says. With no user copies, check that the Default Fallback File exists and is readable; use it without writing a user copy. If unavailable, the Managing Intelligence supplies a guide so setup leaves usable guidance. Store a shared user guide in the Project's `.sdlc/`, or a code-folder-specific guide in that folder's `.sdlc/`, as rules or a pointer. Change existing guides only as the User agreed.

For `guide:build-commands.md`, propose commands from each code folder and have the Managing Intelligence settle them. Use the four required sections in `~/.sdlc/install/workflow-checks.md`'s Build Commands, each with a command or `none` and a reason for every code folder, and a blocking wait and non-blocking status check for any Build Command, `## Model check` included, that runs outside the session, so every required check is accounted for. Offer optional `guide:build-commands.md ## Fast checks`, so commit checks run the Project's own targeted tests and quick guards. Agree a shared or per-folder copy; shared sections identify each folder's commands. Offer optional `guide:build-commands.md ## Model check` with the modelling language, checker command, parse-only command, gating time cap, any longer during-build cap and any symbolic checker, within the limits of `~/.sdlc/install/workflow-models.md`'s Model Check term, and arrange installation of each checker where it runs. Tell the Managing Intelligence that model-writer and model-review take modelling practices from `guide:test-guide.md`, so a Project with its own test guide copies in any of the default's practices it wants, and the default's whole section for any symbolic checker, because those rules exclude its known false verdicts. Preserve other Project sections with instructions for their use.

For `guide:bug-writing-guide.md`, agree the report format with the Managing Intelligence, using an existing guide, a user copy or an available Default Fallback File so write-bug and define-bug have their required guidance.

For `guide:release-guide.md`, write or point to the guide in the Project's `.sdlc/`. Agree permissions without a human (including pushing and releasing), human approvals, the release process and, if the user docs pair versions with other tools, the one "works with" doc that states those pairings, which release updates, and any command that checks them, which release runs. For each changelog kept by hand, ask whether its repo's `guide:doc-writing-guide.md` should choose direct edits over the default note files, as `~/.sdlc/install/workflow-changelogs.md` says, because only a repo whose release branches never merge back into a moved main can use direct edits.

For `guide:research-guide.md`, offer existing guidance, a guide written with the Managing Intelligence, a pointer to their guide or the default. Cover sources, depth, evidence, Report shape, work required after acceptance and human involvement. Agree its location; Project-wide guidance belongs in the Project's `.sdlc/`. Settle inherited copies as for the guides above. Research uses the requesting Project's guidance even when its store is shared.

## Project Templates

A template's manifest, `~/.sdlc/templates/<name>/template.md`, writes settings in the `<setting>: <value>` lines and `## <setting>` blocks of `<Project Folder>/.sdlc/project_settings.md`, so you can copy each value into the Project's settings as written. Its `## guides` section lists Template Guides, one `<guide file>: link <path>` or `<guide file>: copy <path>` line each. A relative path is relative to the template folder, so a template can carry its own guide files. A template holds as much or as little as its author wants, and you settle everything it leaves out as you would without one. Leave `setting:child_watch_command`, `setting:related_projects`, `setting:locked_files`, `setting:program_manager` and `guide:build-commands.md` out of templates, both when applying and when saving, because the first belongs to the host, the second and third name one Project's neighbours or files, the fourth needs the User's own choice and the fifth's commands are per code folder.

Apply each Template Guide in the Project Folder's `.sdlc`, because a template can't know a Project's code folders:

- **Linked Guide (`link`):** write a pointer guide that names the source's absolute path, so the Guidance Document walk reads the shared file and its later edits reach every Project that links it.
- **Copied Guide (`copy`):** copy the source into the Project once, so the Project owns its copy and the two change independently.

When the Project already has that guide, show both and have the Managing Intelligence choose, as for settings. If a Template Guide's source can't be read, name it, write neither a pointer nor a copy, and settle that guide as without a template, so the Project isn't left with a broken guide.

## Applying a guidance change

Make the approved change from the named files' current text, drafting it for listed files as Writes says, and leave settings, stores, other guidance and the installation as they are, because the approval covers only that change and a full setup runs its own checks. Ask the Managing Intelligence before any wording or file the approval doesn't cover.

## Saving a Project Template

1. **Collect the setup.** Read the settings in `<Project Folder>/.sdlc/project_settings.md` and the Guidance Documents in `<Project Folder>/.sdlc/`, because those are the Project's own choices and inherited defaults keep applying through `~/.sdlc`.
2. **Choose link or copy.** The Managing Intelligence chooses for each guide. A Linked Guide names the absolute path of the file to share. A Copied Guide is copied into the template folder and named by its relative path, so the template keeps working after the Project changes.
3. **Show, then write.** Show the Managing Intelligence the manifest and the files you'll copy, then write `~/.sdlc/templates/<name>/`. Replace an existing template of that name only with their OK, because other Projects may use it.
