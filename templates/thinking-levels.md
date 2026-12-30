# Thinking Levels

SDLC fixes each skill's Thinking Level below, so callers resolve the same level in every Project. Task, Bug and Tweak tags override only the executor skills, never a Main Agent's level, as `~/.sdlc/install/workflow-agents.md` describes.

```text
project-setup: medium
write-idea: medium
write-tweak: medium
write-skills: medium
skills-planner: xhigh
write-skill-file: high
write-bug: medium
define-bug: high
fix-bug: medium
build-tweak: medium
write-prd: xhigh
write-srd: xhigh
write-plan: xhigh
write-epic: xhigh
develop-epic: medium
idea-review: high
research: high
rcca: high
release: medium
configure-worktree: medium
teardown-worktree: medium
code-writer: medium
test-writer: medium
doc-writer: high
model-writer: high
model-review: high
code-writer-planner: high
test-writer-planner: high
doc-writer-planner: high
req-review: high
code-review: high
test-review: high
doc-review: high
product-manager: high
skill-writing: high
skill-review: high
```

## Agents, models and effort

Use this shape for `setting:levels`, with an Agent, model and its own effort at each level, so one mapping can mix Agents and choose how each model runs:

```text
## levels
max: {agent: claude-code, model: claude-opus-5-5, effort: max, template: CLAUDE_WORKER_MAX}
xhigh: {agent: claude-code, model: claude-opus-5-5, effort: high, template: CLAUDE_WORKER_HIGH}
high: {agent: cursor, model: claude-opus-5-5-high}
medium: {agent: codex, model: gpt-6-astra, effort: xhigh, template: CODEX_WORKER_XHIGH}
low: {agent: codex, model: gpt-6-astra, effort: low, template: CODEX_WORKER_LOW}
```

Have the Managing Intelligence supply models and effort values available to their accounts, checking Cursor models as `protocol:agent-cursor.md ## Models` says, because these example model names are illustrative. A level's label chooses an entry; its `effort` is the selected model's setting, so the two can differ. Give Cursor entries a model and no effort, leaving mode unset as `protocol:agent-cursor.md ## Modes` says, because Cursor launches have no effort setting. Give Droid entries, such as `{agent: droid, model: claude-opus-5-5}`, a model and no effort, because a Droid launch takes only a model, and only at levels `~/.sdlc/install/workflow-agents.md` lets Droid serve. Add `template: <name>`, such as `CURSOR_WORKER_HIGH`, to launch a level with its own Launcher template, so a host can configure each level separately; an entry without one uses its Agent Protocol File's `## Launch template` default. Make each entry's template, named or default, set its model and its effort or mode, because a launch takes them only from the template, as `protocol:launcher.md` says, so entries that differ need different templates.

Use the same shape for optional `setting:main_agent_levels`, which Main Agent launches use as `~/.sdlc/install/workflow-agents.md` describes. It may list only some levels; the rest use `setting:levels`:

```text
## main_agent_levels
high: {agent: claude-code, model: claude-opus-5-5, effort: high, template: CLAUDE_WORKER_HIGH}
medium: {agent: claude-code, model: claude-opus-5-5, effort: medium, template: CLAUDE_WORKER_MEDIUM}
```

## Level profiles

Use the same shapes for an optional level profile, `setting:levels_<agent>` with any `setting:main_agent_levels_<agent>`, which callers running `<agent>` read in place of `setting:levels` and `setting:main_agent_levels`, as `~/.sdlc/install/workflow-agents.md` describes. For example, a Codex profile on a host with a Codex template for each level:

```text
## levels_codex
max: {agent: codex, model: gpt-6-astra, effort: xhigh, template: CODEX_WORKER_MAX}
xhigh: {agent: codex, model: gpt-6-astra, effort: xhigh, template: CODEX_WORKER_XHIGH}
high: {agent: codex, model: gpt-6-astra, effort: high, template: CODEX_WORKER_HIGH}
medium: {agent: codex, model: gpt-6-astra, effort: medium, template: CODEX_WORKER_MEDIUM}
low: {agent: codex, model: gpt-6-astra, effort: low, template: CODEX_WORKER_LOW}
```
