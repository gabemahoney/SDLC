# Codex Agent Protocol File

## Prerequisites

Check skills in `~/.agents/skills/<skill>/SKILL.md` for a user installation or `<repo>/.agents/skills/<skill>/SKILL.md` for a repository installation, and shared materials under `~/.sdlc/`, so Codex can load the same SDLC instructions as the other Agents.

## Context use

Read an agent's context with `agent-director get --instance-id '<id>'`; for your own, read your ID with `echo "$AGENT_DIRECTOR_INSTANCE_ID"` as a separate command and pass it literally, because `get` has no form for the caller's own row and hosts may allow agent-director only as a bare command without shell expansion; never look it up with `env` or `printenv`, because they print your secrets. Use `context.fraction` when it is a number. When it is null or unverified, or the command fails, there is no reading: as a Main Agent, skip your own check; as a caller, follow `~/.sdlc/install/workflow-agents.md`'s Context rule for reuse with no reading.

## Launch template

Launch each Main Agent and Child Agent with the `template` its resolved `setting:main_agent_levels` or `setting:levels` entry names, or `CODEX_WORKER` when it names none, because the template sets the agent's model, effort, sandbox and approval.

## Blocking waits

Run blocking waits, such as the command `setting:child_watch_command` names, with `exec_command`. While it returns a `session_id`, the command is still running, so poll that session with `write_stdin` and empty `chars` until it returns an exit code, because Codex hands a long command back mid-run and never wakes a turn that has ended. Only for the `status` checks `protocol:launcher.md ## Knowing when a Child Agent's state changes` gives, `status` tool calls included, run a separate `sleep`, such as `sleep 30`, the same way between them until that section says to stop, so they don't busy-poll. While a watcher runs, run no sleeps or `status` checks, because the watcher wakes you. Run every other blocking wait, such as a Build Command's blocking wait, polling its session with `write_stdin` without ending your turn, because ending it shows you as `waiting` and whoever watches you returns early; rerun it only when it prints `timeout`.
