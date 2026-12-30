# Settings reference

Run project-setup to choose settings, or edit the settings files yourself. Settings choose SDLC's tools, ticket stores and input sources; [guides](guides.md) hold your working rules.

## Files and precedence

SDLC reads `<Project Folder>/.sdlc/project_settings.md` first, then `~/.sdlc/default_project_settings.md`. The Project Folder is the nearest ancestor of your working directory containing `.sdlc/project_settings.md`. Without one, SDLC uses the folder the Agent started in and reads only home defaults. Project Folders cannot nest.

The first file naming a setting supplies its **whole value**. A Project's `levels`, `main_agent_levels`, level profile, `resolvers` or `related_projects` block replaces the home block; their entries do not merge. Keep every entry that Project needs when overriding a block. Unmapped resolver kinds still use shipped files.

Write one-line settings as `<name>: <value>`, or use a `## <name>` heading for a multi-line value. Store file and folder paths as absolute paths so they work from every checkout.

## Available settings

| Setting | Value and purpose |
| --- | --- |
| `ticket_system` | Protocol name; SDLC ships `bees`, selecting `~/.sdlc/install/protocols/ticket-bees.md`. |
| `launcher` | Protocol name; SDLC ships `agent-director`, selecting `~/.sdlc/install/protocols/launcher-agent-director.md`. |
| `prd_template` | Path to the PRD layout. Setup suggests `~/.sdlc/install/doc-templates/prd.md`, expanded to your home path. |
| `new_idea_intake` | Path to the instructions for new Ideas. Setup suggests the shipped interview intake. See [Intakes and resolvers](intakes-and-resolvers.md). |
| `new_bug_intake` | Path to the instructions for new Bugs, chosen independently of the Idea intake. |
| `new_skills_intake` | Optional path to the instructions for new Skills tickets. Unset, write-skills uses the shipped interview intake. |
| `intake_required` | Optional `yes` or `no`. At `yes`, write-idea, write-tweak, write-bug and write-skills file a new ticket only from input its intake takes, such as a GitHub issue URL, and send other input back to you to open that source first. Unset or `no`, they also take plain text. |
| `resolvers` | Optional block of `<kind>: <absolute path>` lines adding or overriding Source Reference kinds. An unmapped kind uses `~/.sdlc/install/resolvers/<kind>.md`, including when this setting is unset. |
| `research_location` | Absolute folder path for Research tickets, Reports and artifacts, located through the ticket protocol. A home default shares research across Projects; a Project override selects a separate store. Research uses the requesting Project's guide. |
| `levels` | A block mapping all five Thinking Levels to an Agent, model, effort or mode and any launch template. See [Thinking Levels](thinking-levels.md). |
| `main_agent_levels` | Optional block in the `levels` format for Main Agents, the skills you launch yourself. A level it omits, or all levels when it is unset, uses `levels`. Child Agents always use `levels`, or the bot's level profile. Never `droid`; see [Thinking Levels](thinking-levels.md). |
| `levels_<agent>`, `main_agent_levels_<agent>` | Optional level profile in the `levels` format for a bot's Agent, `claude-code`, `codex` or `cursor`, such as `levels_codex`. A bot running that Agent uses it in place of `levels` and `main_agent_levels`, and its Main Agents launch their Child Agents from it, so each bot's workers follow the bot's Agent. See [Thinking Levels](thinking-levels.md#level-profiles-for-each-agent). |
| `ticket_links` | Agreed instructions for Dependencies, Associations or Source References the selected ticket protocol does not cover. Only needed for uncovered link types. |
| `child_watch_command` | Optional host command followed by Child Agent IDs. It must return when any child's state leaves `pending` or `working`, printing `<id> <state>`, or on a timeout print exactly one `timeout` line, exiting 0 either way. If it has an after-send form, which holds back a just-sent child's earlier state until the child shows `pending`, `working` or a state other than that one, or about 2 minutes pass, with a longer timeout than that hold, use a block with `command: <command>` and `after send: <form>` lines, such as `after send: --sent <id>`. Setup offers it in home defaults; when unset or empty, or for an Agent that reaches agent-director only through MCP, the launcher protocol supplies status polling. |
| `related_projects` | Optional Project block of `<Project Folder>: <scope file>` lines naming Projects that own some work. Each scope file says what belongs there and, under `## Before starting`, what to check first. Work it places there is handed over at intake, or reported by define-bug, write-srd and worktree setup. When unset, nothing is checked. |
| `locked_files` | Optional block listing the files no agent edits, one per line, absolute or relative to the Project Folder; a repo file's path covers its worktree copies too. When unset, it is both settings files and every guide copy that holds rules itself, not a pointer guide; list a file a guide points to if you want it locked too. Agents follow every guide's rules either way. See [Guides](guides.md#locked-files). |
| `program_manager` | Optional name of a program manager, such as a bot, that gives a Tweak's one approval in your place and settles the scope of a Tweak you didn't ask for, so you scope and approve only the Tweaks that need you. You still approve a Tweak it refers to you, or one that changes a locked file or departs from your rules beyond the behaviour you stated or confirmed, because only you change those files and rules. Project Templates can't set it. Unset or `none`, you scope and approve every Tweak; a Project's `none` drops a home default. |

Setup suggestions are choices to save, not automatic runtime defaults. If a Run needs a setting absent from both files, it stops and points to project-setup. Another ticket system or launcher needs a corresponding protocol with the operations setup checks.

## Example: Project research store

In `/home/you/projects/shop/.sdlc/project_settings.md`:

```text
research_location: /home/you/projects/shop/research
```

This replaces only `research_location`; other settings still come from home defaults. Run project-setup to create or check the store. [Project Templates](../project-templates.md) can reuse settings across Projects.
