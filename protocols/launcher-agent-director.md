# agent-director Launcher Protocol File

## Prerequisites

Use agent-director, choosing each launch's template as the Agent Protocol File's `## Launch template` says, so every Agent Protocol File used with it needs that section. For anything this file doesn't cover, run `agent-director --help`, because it documents every command, state and error.

Launch each Agent, such as Claude Code, Codex or Cursor, with the one version installed on the host, never another binary chosen for a template, launch or Project, such as through a template's `extra_env.PATH`, because each extra version adds complexity that invites problems.

If your shell can't run agent-director, such as under a sandbox that denies its store or tmux socket, use its MCP server's tools (`agent-director serve --stdio`) wherever a Protocol File names an `agent-director` command, because the server reaches agent-director outside your shell. Tools and parameters take the command and flag names with `_` for `-`, such as `send_keys`, `read_pane`, `instance_id` and `allow_pending`.

## Main Agents and Child Agents

Both run in their own agent-director sessions. The Managing Intelligence launches Main Agents; a Main Agent launches its Child Agents, sending work at launch and follow-ups with `send-keys`. In a prompt you send, name a secret without `$` or keep any `$` inside single quotes, and check each such command for `$` before running it, because your shell expands `$NAME` outside single quotes and the value then reaches the prompt, agent-director's records and the transcript. Decisions needing the Managing Intelligence go through the Main Agent.

## Launching a Main Agent

Launch the Managing Intelligence's recorded skill and ticket at the level `~/.sdlc/install/workflow-agents.md`'s Thinking Levels resolves for a Main Agent, so the session uses the configured Agent, model and effort or mode. Read the selected `protocol:agent-<agent>.md` and use the template its `## Launch template` selects for that level, with `claude` (for `claude-code`), `codex`, `cursor` or, for a Child Agent only, `droid` as `<agent>`:

```sh
agent-director spawn --template '<template>' --agent '<agent>' --cwd '<folder>'
```

For an Agent that writes in recorded worktrees, `<folder>` is the one `~/.sdlc/install/workflow-worktrees.md`'s Launch folder rule gives; otherwise, it is the checkout or folder the Agent works in.

Put nothing after `--` or in `spawn`'s `agent_args`, because the template alone supplies the agent's arguments, its model and effort or mode included: agent-director 0.22.0 and later refuse arguments there, and older ones let them replace the template's whole list, dropping its sandbox and settings. Record the returned `instance_id`.

Then send the skill prompt with `agent-director send-keys --instance-id '<id>' --text '<prompt>'` once the Agent is ready, because text sent earlier can be lost:

- **Claude Code:** wait until the row is `waiting`, as `## Knowing when a Child Agent's state changes` says, and send `/<skill> <arguments>`. With a template whose `delivery` is `busy_send`, start the prompt with a word, such as `Run /<skill> <arguments>`, because busy send refuses text starting with `/`, and leave its `confirmed_delivery` unset or false, because these sends carry no `caller_uuid`, which confirmed delivery requires.
- **Codex:** read its pane until its input prompt appears and send `$<skill> <arguments>` with `--allow-pending`, because some Codex rows stay `pending` until they get input; use that flag only on a row whose pane you have seen ready.
- **Cursor:** wait until the row is `waiting` and send `Read and follow <skill path> with <arguments>`, naming the `SKILL.md` that `protocol:agent-cursor.md ## Prerequisites` locates, because whether Cursor runs a `/<skill>` sent this way as a skill isn't established, and a plain instruction works either way.

Send Claude Code or Codex that plain instruction too, naming the `SKILL.md` its Agent Protocol File's `## Prerequisites` locates, when its skills come from a repository installation, because they find repository skills only from the repo they start in. Put any instruction your host requires, such as reading a worker prompt, after a leading `/<skill>` or `$<skill>` in the same prompt, because Claude Code runs a `/<skill>` command only when it leads the prompt, and Codex takes the same order so one rule covers both; a prompt that starts with a word may put it first. Name any level profile you resolved the launch with after the skill's arguments, such as `level profile: levels_codex`, because the Main Agent launches its Child Agents from it.

## Launching a Child Agent

Resolve the Child Agent's Thinking Level through the `setting:levels_<agent>` of the level profile your launch names, or `setting:levels` when it names none, never a Main Agent mapping, and use the selected Agent's protocol, template and launch steps above from the Main Agent's own session, so agent-director keeps the parent–child relationship even when the Agents differ. Check `agent-director get --instance-id '<id>'` shows the right `parent_id`. For a Droid Child Agent, follow `protocol:agent-droid.md` in place of this file's readiness wait, prompt form, watching, resuming and stopping, because agent-director reports no state for Droid.

In each prompt, at launch or in a follow-up, whose report may run long, such as a reviewer's or product-manager's, name a new report file after the skill's arguments, because a pane keeps only about its last screen and a long report read from it comes back cut off, and a reused name lets you read an old report as new. Give it as a literal absolute path, with no variable such as `$TMPDIR`, so the child needn't resolve one, in a folder outside any repo that the child's sandbox lets it write, so the report stays out of commits and arrives: the ticket's `artifacts/` folder, named as `protocol:ticket.md` says for attaching a file, or a scratch folder of your own, such as under the temporary folder the host's sandboxes let Agents write. You, not the child, link a kept report under the ticket's `## Artifacts`, and wherever you record its path on a ticket, cite it as `protocol:ticket.md` says, because an absolute ticket path goes stale when bees archives the ticket.

## Reporting to your Main Agent

End your turn with your report or question as the final message, so your Main Agent can read it. If your Main Agent named a report file, or your report is longer than a short message, write all of it, Tool feedback included, to that file at the path given, or to a ticket section where your skill already records that content, and make the final message its location and a one-line summary, because a pane may keep only its last screen. If a long report has neither home, or can't be written to the path given, say so in a one-line final message and ask your Main Agent for a path, rather than guessing one or reporting in the pane. Any Child Agent may write that file, whatever its skill's Writes allow, because writing it is reporting.

## Knowing when a Child Agent's state changes

While work is outstanding, wait by running the command `setting:child_watch_command` names, followed by your Child Agents' ids, as one plain command, because agent-director doesn't notify you. Never write your own shell watch loop, because an Agent may ask permission for its shell constructs, stalling you until a human answers, while a host can allowlist one fixed command.

The command returns as soon as any Child Agent's state is other than `pending` or `working`, printing `<id> <state>`, because a wait that ends only on some states, such as `check_permission`, stalls on the others. It can instead return on a timeout with nothing changed, printing exactly one `timeout` line and no `<id> <state>` lines; then run it again instead of treating a Child Agent as changed, branching on that line rather than the exit status, because both returns exit 0.

A state from before a send can outlast it and read as a new report. So when the command has an after-send form, the setting is a map with `command: <command>` and `after send: <form>`, such as `after send: --sent <id>`, and the form holds back that Child Agent's earlier state until it shows `pending`, `working` or a state other than that one, or about 2 minutes pass, with a longer timeout than that hold. Pass each Child Agent you've sent input in that form and the others as bare ids, and pass it bare again once a wait reports it or prints `timeout`, because the hold has passed by then.

If `setting:child_watch_command` is unset or empty, or you reach agent-director only through MCP (a watcher runs agent-director in your shell), re-check each Child Agent with this plain command or the `status` tool instead, one at a time, spacing the checks as your Agent Protocol File's `## Blocking waits` says because it returns at once, until it shows another state:

```sh
agent-director status --instance-id '<id>'
```

With these checks, or before you pass it to a watcher with no after-send form, check a Child Agent you've sent input with `status` until it shows `pending`, `working` or a state other than the one it had before the send, or about 2 minutes pass, before you take its state as changed, for the same reason.

On a changed state, read that Child Agent's pane:

```sh
agent-director read-pane --instance-id '<id>' --n-lines 80
```

`waiting` means its turn ended: read the report file you named, or any file or section the pane names, rather than taking a long report from the pane; read the pane for a short report or a question. `check_permission` means it needs a permission decision. `ended` means it stopped. `missing` may not mean that, so before you resume, replace or tear down its work or hand it to another Agent, confirm it stopped as `## Stopping a Child Agent` says. After you act on it, wait again while work is outstanding. A Codex Child Agent can stay `working` after a model error, so read its pane when the watcher reports it unchanged for a long time or keeps timing out, or, with fallback checks, once its state hasn't changed for a long time.

The Managing Intelligence watches a Main Agent the same way, treating one it has sent input as a just-sent Child Agent, because agent-director reports both classes' states alike.

## Resuming a Child Agent

Apply `~/.sdlc/install/workflow-agents.md`'s Context rule for reuse first, because reuse depends on the Child Agent's remaining context. Never reuse a Droid Child Agent; launch a fresh one as `protocol:agent-droid.md` says, because a Droid session can't be resumed. For an eligible `waiting` child, send its next assignment with `agent-director send-keys --instance-id '<id>' --text '<next assignment>'`. For one that has stopped, as `## Stopping a Child Agent` confirms, run `agent-director resume --instance-id '<id>'` from your own session, then send the assignment with the readiness wait and `--allow-pending` use `## Launching a Main Agent` gives for its Agent, because a resumed row is as unready as a new one and a Codex row can stay `pending` until it gets input.

## Reading a Child Agent's context

Run `agent-director get --instance-id '<id>'` for its context and session details, then follow `## Context use` in its Agent Protocol File. An unverified reading is unknown, never zero.

## Stopping a Child Agent

Run `agent-director pause --instance-id '<id>'` for a `waiting` child, or `agent-director kill --instance-id '<id>'` otherwise. Treat it as stopped only when `status` shows `ended`, or `missing` after you follow the live-row sequence in `agent-director kill --help` yourself, as the agents' user in their tmux environment, escalating as it says if the row stays live, because `missing` is not proof of exit: a sweep by another user or against another tmux server can mark a live row `missing` (`agent-director sweep --help`), and resuming or relaunching it then starts a second agent. To stop a Main Agent, stop its children too: `agent-director list --parent '<id>'` lists them. Stop a Droid Child Agent as `protocol:agent-droid.md ## Stopping` says, because its row stays `pending`.
