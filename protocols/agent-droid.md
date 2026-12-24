# Droid Agent Protocol File

Use this file to launch, watch and stop Droid (Factory's CLI) Child Agents through agent-director's pane-only Droid lane, and as a Droid Child Agent. It moves to Droid lifecycle states once agent-director reports them.

## Prerequisites

Use Droid only through agent-director's experimental Droid lane, set up by the host operator, because that lane supplies its model and its guard on protected paths.

Use Droid only for Child Agents, such as code-writer, test-writer and the reviewers, never for a Main Agent, and launch a fresh one wherever your skill would resume one, as `## Context use` says, because agent-director reports no state or context for Droid and can't resume it.

Name skills from SDLC's Codex installation, `~/.agents/skills/<skill>/SKILL.md` or `<repo>/.agents/skills/<skill>/SKILL.md`, and shared materials under `~/.sdlc/`, because agent-director blocks Droid from paths its operator protects, which can include other Agents' folders, such as `~/.claude` and `~/.cursor`.

## Launch template

Launch each Droid Child Agent with the `template` its resolved `setting:levels` entry names, or `DROID_WORKER` when it names none, because the template sets the one model a pane-only launch takes.

## Launching

If `spawn` refuses with a Droid lane error, such as `ErrExperimentalAgentDisabled` or `ErrLaunchGuardRefused`, stop and report it, because only the host operator can fix the lane. After `spawn`, read the pane with `agent-director read-pane --instance-id '<id>' --n-lines 40` until Droid's input box appears, because the row stays `pending` throughout and never reports ready.

- If the pane asks `Trust this folder?` for the folder you launched it in, answer once with `agent-director send-keys --instance-id '<id>' --allow-pending --key 1 --expect-pane-sha256 '<pane_sha256>' --n-lines 40`, using that read's hash, because that is the per-folder trust agent-director already gives Claude Code and Codex. On any other dialog, stop the child and report to whoever launched you, because a pane answer can change Droid's shared settings.
- Check that the model display beside the input box shows the name `droid exec --help` gives for the resolved entry's model, such as `Opus 5.5` for `claude-opus-5-5`; otherwise stop the child and report, because Droid can silently run another model.

Then send `Read and follow <SKILL.md path> with <arguments>` and a report file, even for a short report, as `protocol:launcher.md ## Launching a Child Agent` says, with `agent-director send-keys --instance-id '<id>' --allow-pending --text '<prompt>'`, because Droid loads no SDLC skills itself and you can't rely on its scrollback. Write each Droid Child Agent's assignment, wherever its skill records it, so its first step is concrete: for a writer, the file and change it starts from, in the order its launching skill sets, such as after build-tweak's approach report; for a reviewer or researcher, the input to read and the report to write, because Droid Child Agents stalled on open-ended briefs but saved code within minutes when their first edit was named. Write only in sections your skill lets you write, and if a concrete first step would change the ticket's scope or description, stop for the Managing Intelligence, because that text is not yours to change. Name only files Droid can read, and put any host instruction kept in a protected path, such as agent-director's configuration folder, in the prompt itself. Send only while the input box is idle, because Enter during a turn steers that turn; answer a question the same way. After each send, read the pane until a spinner or your text above the input box shows Droid took it, and never resend after a failed or uncertain send without reading the pane, because a pane-only send proves no delivery and a resend appends to any draft.

## Watching

Leave Droid ids out of `setting:child_watch_command`, because a Droid row never changes state. While a Droid Child Agent is outstanding, check your other Child Agents with `protocol:launcher.md`'s fallback `status` checks instead, reading each Droid pane at every check, spaced as your Agent Protocol File's `## Blocking waits` spaces `status` checks, because a watch can hold a Droid prompt for its whole timeout.

- **Working:** a spinner line, such as `Thinking...  (Press ESC to stop)`, above the input box.
- **Done or asking:** no spinner and an empty input box. Read the report file you named, or, if there is none, its last message for a question, because an idle box alone doesn't prove success.
- **Permission prompt:** `Command to approve` above a menu. Droid asks before any command that isn't an edit or read-only, such as running tests.
- **Error:** an API, credit or sign-in error. Stop the child and report, because the row never shows it.

## Permission prompts

Answer each prompt once: choose `Yes, allow` for a command the child's assignment needs, or `No, cancel` otherwise, such as for a command outside the child's working folder, and never an "always allow" choice, because it changes Droid's settings for every session. The plain pane hides which choice is selected, so read it with `--ansi`, where the selected line is bold. Move with `--key Up` or `--key Down` and choose with `--key Enter`, each through `send-keys` with `--allow-pending` and the `--expect-pane-sha256` and `--n-lines` of a plain read of the same screen, so each key lands on the screen you judged.

## Subagents

As a Droid Child Agent, don't use Droid's own subagents, custom droids or missions, because their model, spend and file access escape your level's model and agent-director's guard.

## Context use

agent-director reports no context for Droid, so there is no reading. Launch a fresh Droid Child Agent for every assignment, including a repair check or a helper's next edit, naming the ticket and the earlier report, because a Droid session can't be resumed.

## Stopping

Once its report is saved, or to stop it early, run `agent-director kill --instance-id '<id>'`, then follow the live-row sequence in `agent-director kill --help`, using `sweep` and `status`, until `status` shows `ended` or `missing`, and escalate as it says if the row stays live, because `kill` alone doesn't finish a pane-only row. `sweep` can't mark the row `missing` within its pending grace period, 60 seconds by default, after launch. Droid has no `pause`.

## Blocking waits

As a Droid Child Agent, run each blocking wait, such as a Build Command's blocking wait, in the foreground and keep your turn open until it returns, rerunning it only when it prints `timeout`, because your Main Agent reads an idle input box as your turn's end.
