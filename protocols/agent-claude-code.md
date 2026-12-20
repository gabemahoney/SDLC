# Claude Code Agent Protocol File

## Prerequisites

Check skills in `~/.claude/skills/<skill>/SKILL.md` for a user installation or `<repo>/.claude/skills/<skill>/SKILL.md` for a repository installation, and shared materials under `~/.sdlc/`, so Claude Code can load the same SDLC instructions as the other Agents.

## Context use

Read an agent's context with `agent-director get --instance-id '<id>'`; for your own, read your ID with `echo "$AGENT_DIRECTOR_INSTANCE_ID"` as a separate command and pass it literally, because `get` has no form for the caller's own row and hosts may allow agent-director only as a bare command without shell expansion; never look it up with `env` or `printenv`, because they print your secrets. Use `context.fraction` when it is a number. When it is null or unverified, or the command fails, there is no reading: as a Main Agent, skip your own check; as a caller, follow `~/.sdlc/install/workflow-agents.md`'s Context rule for reuse with no reading.

## Launch template

Launch each Main Agent and Child Agent with the `template` its resolved `setting:main_agent_levels` or `setting:levels` entry names, or `CLAUDE_WORKER` when it names none, because the template sets the agent's model, effort, `delivery`, sandbox and permissions.

## Blocking waits

As a Main Agent, run your watch on Child Agents, such as the command `setting:child_watch_command` names, with the Bash tool's `run_in_background`, because a foreground run hits the Bash timeout; you're re-invoked when it exits. Keep each wait one plain command, because Claude Code asks permission for shell constructs such as `declare -A` or braces with quotes. Only for the `status` checks `protocol:launcher.md ## Knowing when a Child Agent's state changes` gives, run a separate `sleep`, such as `sleep 30`, the same way between them, so they don't busy-poll. While a watcher runs, never sleep or poll, because the watcher wakes you. As any Agent, run every other blocking wait, such as a Build Command's blocking wait, in the foreground with a Bash `timeout` longer than the wait's own, not the 2-minute default, because ending your turn shows you as `waiting` and whoever watches you returns early; rerun it only when it prints `timeout`.
