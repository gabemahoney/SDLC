# Thinking Levels

A Thinking Level selects the Agent, model, effort or mode and any launch template for a skill. SDLC fixes skill levels; you choose the tools and models each level uses through project-setup or either [settings file](settings.md).

## The five levels

The labels run from `low` through `medium`, `high`, `xhigh` and `max`. Task planning uses these meanings:

| Level | Work it suits |
| --- | --- |
| `low` | Trivial, mechanical changes with obvious, easily fixed mistakes. |
| `medium` | Routine work following an established pattern. |
| `high` | Design judgement, several modules or behaviour other code relies on. |
| `xhigh` | Serious or hard-to-spot mistakes, such as concurrency or security. |
| `max` | The hardest, highest-risk work. |

## Configure each level

SDLC assigns each skill a fixed label in [`templates/thinking-levels.md`](../../templates/thinking-levels.md), installed at `~/.sdlc/install/templates/thinking-levels.md`. Settings can't change these labels, and project-setup removes any leftover `thinking_levels` block. Your `levels` setting assigns each label an `agent`, a `model` and that model's `effort` for Claude Code or Codex. Valid Agent names are `claude-code`, `codex`, `cursor` and `droid`. Droid runs only Child Agents, each launched fresh, so give it a model and no effort, and give each of its levels a `main_agent_levels` entry on another Agent. An entry may also name a launch `template`, such as `CURSOR_WORKER_HIGH`, so each level can carry its own host configuration; without one, the level uses its Agent's default template from the [README](../../README.md#agent-setup). Every level runs with its template's model and effort or mode, because launches pass the Agent no arguments of their own, so make each level's template, named or default, set the entry's model and effort or mode; levels that differ need different templates.

The label and effort need not match: a `medium` level can use a model's `high` effort. Choose models and efforts your accounts support. For Cursor, choose from `cursor-agent --list-models`, omit `effort` and leave `mode` unset. That uses the launcher's normal `agent` mode; `plan` and `ask` are read-only and unsuitable for levels that may execute Tasks, Bugs or Tweaks.

For example, the illustrative `levels` block SDLC ships mixes Agents:

```text
## levels
max: {agent: claude-code, model: claude-opus-5-5, effort: max, template: CLAUDE_WORKER_MAX}
xhigh: {agent: claude-code, model: claude-opus-5-5, effort: high, template: CLAUDE_WORKER_HIGH}
high: {agent: cursor, model: claude-opus-5-5-high}
medium: {agent: codex, model: gpt-6-astra, effort: xhigh, template: CODEX_WORKER_XHIGH}
low: {agent: codex, model: gpt-6-astra, effort: low, template: CODEX_WORKER_LOW}
```

A Project's `levels` block replaces the entire home block, so include all five levels when overriding it.

## Separate levels for Main Agents

An optional `main_agent_levels` block in the same format applies only to Main Agents, the skills you launch yourself, such as fix-bug, develop-epic or research. Child Agents always use `levels`, or the bot's level profile. A level `main_agent_levels` omits, or every level when it is unset, uses `levels`. For example, to keep Main Agents on Claude Code while Child Agents use your `levels` mapping:

```text
## main_agent_levels
high: {agent: claude-code, model: claude-opus-5-5, effort: high, template: CLAUDE_WORKER_HIGH}
medium: {agent: claude-code, model: claude-opus-5-5, effort: medium, template: CLAUDE_WORKER_MEDIUM}
```

A Project's `main_agent_levels` replaces the home block, as `levels` does. The two settings resolve separately, so a Project that overrides only `levels` still uses your home `main_agent_levels`.

## Level profiles for each Agent

When bots on one host run different Agents, give a bot's Agent its own level profile: a `levels_<agent>` block and an optional `main_agent_levels_<agent>` block in the same format, such as `levels_codex`. Like `levels`, a `levels_<agent>` block maps all five levels; `<agent>` is the `agent:` name `claude-code`, `codex` or `cursor`.

A bot whose Agent has a profile uses it in place of `levels` and `main_agent_levels`, and names it in each Main Agent launch, so that Main Agent launches its Child Agents from the same profile. A Codex bot's flows then run on Codex workers whatever Agent each session runs. Without `main_agent_levels_<agent>`, the bot's Main Agents use `levels_<agent>`, never the plain `main_agent_levels`. A bot whose Agent has no profile, and a person launching skills, use `levels` and `main_agent_levels`. For example, a Codex profile on a host with a Codex template for each level:

```text
## levels_codex
max: {agent: codex, model: gpt-6-astra, effort: xhigh, template: CODEX_WORKER_MAX}
xhigh: {agent: codex, model: gpt-6-astra, effort: xhigh, template: CODEX_WORKER_XHIGH}
high: {agent: codex, model: gpt-6-astra, effort: high, template: CODEX_WORKER_HIGH}
medium: {agent: codex, model: gpt-6-astra, effort: medium, template: CODEX_WORKER_MEDIUM}
low: {agent: codex, model: gpt-6-astra, effort: low, template: CODEX_WORKER_LOW}
```

Put a profile in your home defaults for every Project on the host, or in one Project's settings. Each block resolves separately, so a Project that overrides only `levels` still uses your home `levels_codex`; override the profile too when that Project needs its own.

## Task, Bug and Tweak overrides

A Task, Bug or Tweak's `thinking_level:<label>` tag overrides the fixed levels for `code-writer`, `test-writer` and `doc-writer` only. A Subtask uses its Task's tag. Other skills, including the Main Agent that runs the ticket, such as define-bug, fix-bug or build-tweak, keep their fixed levels, except that idea-review launches its reviewers at `xhigh` in a round that reviews the whole Idea when it changed code. A Main Agent's helper, the `code-writer` that makes reviewers' already-worded small edits, runs at `low`.

write-epic assigns Task tags, and develop-epic assigns them to fix Tasks. define-bug assigns Bug tags at `medium` or `high`, never below `medium` because fixes require reproduction and review. fix-bug launches the executors of an `xhigh` or `max` Bug at `high`. The Managing Intelligence may ask you, with a reason, to run one Bug's executors at `xhigh`; on your yes, it tags the Bug `xhigh` and marks your yes on it, and only then does fix-bug launch its executors at `xhigh`. write-tweak assigns Tweak tags at `medium`, `high` or `xhigh`, and build-tweak launches its code-writer at the tag. For example, `thinking_level:high` makes all three executors use your `high` mapping. A tag matches the work's difficulty: for work its Agent can't reach, the Managing Intelligence runs an executor's dry-checked script in its own session or has a worker on an Agent with access run it, because its session may lack that access too.

The caller resolves the mapping before launch. A missing entry for a shipped skill stops the Run, identifies the shipped mapping file and points to reinstalling SDLC with `install.sh`; a level with no usable entry, such as a Child Agent level missing from `levels`, goes to project-setup. A missing Task tag goes back to planning and a missing Bug tag goes to the Managing Intelligence. A Tweak with no tag uses the fixed level. When no entry resolves setup's own level, the Managing Intelligence chooses setup's Agent and model settings.
