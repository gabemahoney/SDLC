# SDLC

SDLC turns Ideas, Tweaks, Bugs and Skills tickets into reviewed, tested changes using Claude Code, Codex CLI or Cursor CLI. Agents plan the work, build it and hand it back for your acceptance.

## Requirements

- Claude Code, Codex CLI or Cursor CLI. Droid can also run Child Agents.
- A ticket database. SDLC ships a Protocol File for [bees](https://github.com/gabemahoney/bees); add your own Protocol File to use another.
- Optional: an agent launch manager for autonomous development. SDLC ships a Protocol File for [agent-director](https://github.com/gabemahoney/agent-director).

## Install

```bash
git clone https://github.com/gabemahoney/SDLC ~/projects/sdlc
cd ~/projects/sdlc
./install.sh
```

The default installs all three agents, as does `--agent all`. Select any comma-separated combination of `claude` (Claude Code), `codex`, `cursor` and `droid`, for example `--agent claude,cursor`, or one name for a single agent. `droid` installs the Codex CLI copy, which Droid Child Agents are told to read. Repeated names install once; empty or unknown names are errors. Add `--repo /path/to/repo` for repository skills; shared files still install under `~/.sdlc/`.

`install.sh` copies shipped skills into the selected tool's skills folder, overwriting matching files. It also copies the workflow files, templates, intakes, resolvers, document templates and protocols into `~/.sdlc/install/`, and default fallback guides into `~/.sdlc/`. It never writes your settings, custom guides, or `~/.sdlc/{templates,intakes,resolvers}/`. It leaves unshipped skills, agent definitions and other files in place, but deletes the retired `engineer` and `engineer-planner` skills from the selected skills folder, any `~/.sdlc/install/workflow.md` or `workflow-*.md` the release doesn't ship, and `~/.sdlc/install/templates/public-github-project.md`.

## Agent setup

If you use agent-director, have your host operator configure a default worker template for every tool you use, and any per-level template your `levels`, `main_agent_levels` or level profile settings name (see [Thinking Levels](docs/user/thinking-levels.md)):

| Tool | Default template |
| --- | --- |
| Claude Code | `CLAUDE_WORKER` |
| Codex CLI | `CODEX_WORKER` |
| Cursor CLI | `CURSOR_WORKER` |
| Droid (Child Agents only) | `DROID_WORKER` |

These templates supply worker permissions and host configuration, and run the host's one installed version of each tool, never another binary through `extra_env.PATH`. Register agent-director's MCP server with any tool whose sandbox can't run `agent-director`, or it can't launch or watch Child Agents. Cursor needs Linux, CLI 2026.10.08 or later and an operator-configured login. Choose an account model with `cursor-agent --list-models`. Droid needs agent-director's experimental Droid lane, which the operator enables and configures; it runs only Child Agents, each launched fresh, because agent-director reports no state for it yet. `DROID_WORKER` sets only the model; the operator's Droid rules set its permissions.

## Set up a Project

```bash
cd ~/projects/my-project
claude "/project-setup"
```

Setup chooses settings, ticket stores and guides with you. If you use Cursor with agent-director and have no levels set yet, launch project-setup with a Cursor template that sets your chosen model. Use a [Project Template](docs/project-templates.md) to reuse a setup.

## Use

Start each skill in a fresh session, passing the ticket ID after intake, except skills-planner, which you follow in your own session, though you may hand its edits to a fresh session; fix-bug and build-tweak can bundle small tickets. Each reports what to run next.

- **Idea:** write-idea → write-prd → write-srd → write-plan → configure-worktree → write-epic and develop-epic for each Epic, independent ones at the same time → idea-review.
- **Tweak** (a change in one area whose behaviour you, or your program manager, have specified): write-tweak → build-tweak.
- **Bug:** write-bug → define-bug → fix-bug.
- **Skills** (work done mostly by writing or changing skills, even with a little code): write-skills → your approval of the goal → skills-planner, whose plan you approve → the build, with write-skill-file for skills and build-tweak for code and docs → skill-review.
- **Research:** research answers a question with a cited Report, revising it until you accept it.
- **RCCA:** after a significant problem, rcca lists the problems for you to agree, traces each one with a Five Whys to its root cause anywhere in your stack and proposes corrective actions, each with its costs and owner, for you to accept or reject; it implements none.

When your Project ships or keeps skills, prompts or agent guides for Agents to follow, its writers and reviewers use the `skill-writing` skill for that text in place of the code rules in your engineering and test guides; any rule your guides set for that text, or for every change, still applies.

Read `~/.sdlc/install/workflow.md` and every workflow file it lists, because you run every flow. Before write-idea or write-tweak for new work, follow the [Classifying work rule](workflow/workflow-filing.md#classifying-work), so its first draft reflects the agreed scope. Approve the Idea before write-prd, and approve the PRD and SRD before planning. Approve a Tweak once, or let the program manager your `program_manager` setting names approve it, except one it refers to you or that changes a locked file or departs from your rules beyond the behaviour you stated or confirmed, and set up its worktrees, yourself or with configure-worktree, before build-tweak, or record `none` under its `## Worktrees` when it changes no repo. A revision that changes an Idea's or Tweak's scope removes the earlier approval, so it is approved again the same way. For a Skills ticket, approve its goal yourself before skills-planner, then the plan skills-planner shows you before the build, and review the finished skills yourself before accepting it. Once you approve an SRD with Formal Models, run model-writer on each Model Doc alongside the build, for the model checks that didn't need to pass before coding. Send each violation it reports through write-srd, write-plan and write-epic, and accept the Idea only once every check passes. After implementation and review, test the Idea, Tweak, Bug or Skills ticket, write its retrospective and accept it. Then run teardown-worktree, or for a Tweak, Bug or Skills ticket merge its branch and remove its worktrees yourself, and run release. Your release guide controls what may ship.

## Customize

- [Settings reference](docs/user/settings.md): files, overrides and every setting.
- [Thinking Levels](docs/user/thinking-levels.md): tools, models and Task, Bug and Tweak overrides.
- [Guides](docs/user/guides.md): engineering, testing, docs, builds, Bugs, research and releases.
- [Intakes and resolvers](docs/user/intakes-and-resolvers.md): input sources and your own instructions.
