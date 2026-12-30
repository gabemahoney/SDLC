# Project Templates

A Project Template is a named bundle of settings and guides that project-setup applies to a Project in one step. Use one to set up several Projects the same way, for example with GitHub intake, without answering the same questions again.

Your templates live in `~/.sdlc/templates/`. Installing or upgrading SDLC never writes there, so your templates stay as you left them. SDLC ships no templates of its own.

## Use a template

Name the template anywhere in your request to project-setup:

```bash
cd ~/projects/my-project
claude "/project-setup using the github-intake template"
```

project-setup finds `~/.sdlc/templates/github-intake/`, applies what it holds, and asks its usual questions for everything the template leaves out.

- **Unknown name:** if there's no template by that name, project-setup stops and says so, rather than quietly interviewing you instead.
- **Checks:** project-setup checks template values the same way it checks your answers, for example that every Agent in `levels` is installed. A value that fails is reported for you to fix.
- **Existing values:** if the Project already has a different value or guide, project-setup shows both and you choose.
- **Project settings only:** template values go in the Project's `.sdlc/project_settings.md`. Your home defaults in `~/.sdlc/default_project_settings.md` change only if you approve.
- **Missing guide file:** if a guide's file can't be read, project-setup names it, writes nothing for that guide, and asks you about it as usual.

## Save a Project as a template

Ask project-setup to save a Project you've already set up:

```bash
cd ~/projects/my-project
claude "/project-setup save this Project as the github-intake template"
```

It collects the settings in the Project's `.sdlc/project_settings.md` and the guides in its `.sdlc/` folder, asks you whether to link or copy each guide, and shows you the template before writing it. It replaces an existing template of the same name only if you say so. Settings and guides the Project inherits from `~/.sdlc/` stay out of the template, because they already apply everywhere.

## Layout

Each template is a folder holding one manifest, `template.md`, and any guide files it carries:

```text
~/.sdlc/templates/
  github-intake/
    template.md
    test-guide.md
```

The folder's name is the template's name.

## The manifest

`template.md` uses the same forms as `.sdlc/project_settings.md`, plus a `guides` section:

- `<setting>: <value>` for a one-line setting.
- `## <setting>` followed by its lines, for a multi-line setting such as `levels`.
- `## guides` followed by one line per guide.

Headings with `#` and plain sentences are notes for people; project-setup ignores them. Anything the manifest leaves out, project-setup asks about as usual.

### Settings

A template can hold any of these. Each takes the same value it would in `project_settings.md`.

| Setting | Value |
| --- | --- |
| `ticket_system` | The ticket system, such as `bees`. |
| `launcher` | The Launcher, such as `agent-director`. |
| `prd_template` | Absolute path to the PRD layout, such as `/home/you/.sdlc/install/doc-templates/prd.md`. |
| `new_idea_intake` | Absolute path to the intake for new Ideas. |
| `new_bug_intake` | Absolute path to the intake for new Bugs. |
| `new_skills_intake` | Optional absolute path to the intake for new Skills tickets. |
| `intake_required` | Optional `yes` to make the intakes the only way to file new tickets, or `no` to override a default `yes`. |
| `resolvers` | An optional `## resolvers` block: one `<kind>: <absolute path>` line per custom or overridden kind; unmapped kinds use shipped resolvers. |
| `research_location` | Absolute path to the folder for Research tickets and Reports. |
| `levels` | A `## levels` block: the Agent, model, effort or mode and any launch template for each Thinking Level. |
| `main_agent_levels` | An optional `## main_agent_levels` block in the `levels` format, for Main Agents. |
| `levels_<agent>`, `main_agent_levels_<agent>` | An optional level profile in the `levels` format, such as `## levels_codex`, for sessions running that Agent. |
| `ticket_links` | How links are recorded where the ticket system lacks a link type. |

The format of `levels`, `main_agent_levels` and level profiles is in `~/.sdlc/install/templates/thinking-levels.md`. A template can't hold `child_watch_command`, because it belongs to the host and lives in your home defaults, `related_projects`, because it names one Project's neighbours, `locked_files`, because it names one Project's files, or `program_manager`, because only your own choice hands over your Tweak approvals.

See [Intakes and resolvers](user/intakes-and-resolvers.md) for user file locations and prerequisites.

### Guides

Each line in `## guides` names a guide, then `link` or `copy`, then the file that supplies it:

```text
## guides
<guide file>: link <path>
<guide file>: copy <path>
```

- **Guide file:** one of `engineering-best-practices.md`, `test-guide.md`, `doc-writing-guide.md`, `release-guide.md`, `bug-writing-guide.md` or `research-guide.md`. A template can't carry `build-commands.md`, because its commands are per code folder.
- **Path:** an absolute path, or a path relative to the template folder, so a template can carry its own guide files.
- **`link`:** project-setup writes a short pointer guide that names the file. Later edits to the file reach every Project that links it.
- **`copy`:** project-setup copies the file into the Project once. After that, the Project's copy and the source change independently.

Guides from a template always go in the Project Folder's `.sdlc/`, because a template can't know a Project's code folders. Release rules are set by `release-guide.md`, so a template sets them as a guide.

## Example: GitHub intake

This template takes new Ideas and Bugs from GitHub issues and shares one release guide. It leaves every other question to project-setup.

```markdown
# Project Template: github-intake

new_idea_intake: /home/you/.sdlc/install/resolvers/github.md
new_bug_intake: /home/you/.sdlc/install/resolvers/github.md

## guides
release-guide.md: link /home/you/guides/release-guide.md
```

Save it as `~/.sdlc/templates/github-intake/template.md`, replacing `/home/you` with your home folder.
