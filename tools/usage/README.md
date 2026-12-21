# SDLC usage collector

Builds one row per SDLC skill run, and one per orchestrator bot session, from records that already
exist on a box, so token use can be compared with results. Read-only: it reads agent-director rows,
worker and bot transcripts, CSCB's `config.json` and, optionally, bees tickets, and writes only its
own output folder. Python 3 standard library; nothing to install.

```
tools/usage/sdlc_usage.py collect [--out DIR] [--box NAME] [--no-quality] [--skills-dir DIR] [--cscb-config FILE]
tools/usage/sdlc_usage.py report  [--out DIR] [--input FILE...] [--prices FILE] [--summary FIELDS]
tools/usage/sdlc_usage.py report  [--out DIR] [--input FILE...] [--prices FILE] --over [USD] [--since HOURS]
```

`DIR` defaults to `~/.local/share/sdlc-usage`. Run `collect` as the user whose agents it reads,
from a checkout of this repo (it reads `skills/` for skill names). Re-running is safe: rows with the
same key are replaced, and rows agent-director has since expired are kept.

## What collect does

1. Lists every agent-director row (`list`, then `get-many`), finished ones included.
2. Reads each worker's transcripts (its current one and any `prior_sessions`):
   - Claude Code: the last `cost-state` record, Claude Code's own tally, which also counts
     compactions, side queries and in-process subagents. If it is missing or smaller than the
     per-message `usage` sum (main file plus `<session>/subagents/*.jsonl`, deduplicated by
     message id), the message sum is used instead. `token_source` says which.
   - Codex: `token_usage_record` per response, deduplicated by response id, with the model of its
     turn, plus rollouts of Codex subagent threads that share the session id. Requests over 272k
     input tokens are kept apart (`tier: long`) because they cost more.
   - Token fields are normalised: `in` is uncached input; `cache_read` and `cache_write` are
     separate; `cache_write_1h` is the part of `cache_write` held for 1 hour (Claude only).
3. Finds the skill and tickets from the worker's first prompt (`/skill`, `$skill`,
   `skills/<skill>/SKILL.md`, "run <skill>", "the <skill> skill"), or from a brief file the
   prompt points at. A prompt or brief that calls itself a plain task, or names no skill, is
   `plain`. When several skills are named, setup and method skills (configure-worktree,
   teardown-worktree, skill-writing) lose to the other one.
4. Rolls each worker up to its root: the nearest ancestor whose parent is not a worker (a CSCB
   persona, which gives `bot`, or a row no longer kept). The root's row sums all its descendants.
5. Quality (skipped with `--no-quality`): for each named ticket, its type, status and tags, the
   last idea-review round under `## Review rounds`, counts of `## Declined findings` and `## Open`
   items; Bugs filed after the run that mention the ticket's bee (`bugs_mentioning_after`); and
   `review_launches`, the review and product-manager Child Agents the run launched. A ticket bees
   doesn't return is listed in `tickets_not_found`, never as a null entry. With `--no-quality`, each
   row keeps the quality an earlier collect found.
6. Orchestrator sessions: each CSCB persona session becomes a row with skill `orchestrator` and
   `bot` = persona, keyed `box:orchestrator:<session id>`. Sessions come from the persona rows'
   current and prior transcripts (`cscb_*` rows) and from the persona working directories inside
   the Claude config dirs `--cscb-config` names (default
   `~/.config/claude-slack-channel-bots/config.json`; only config dirs, persona names and working
   directories are read). A session copied to several folders counts once, as its largest copy, and
   a session a worker row owns stays the worker's. `children` holds the runs the persona launched
   during the session; their cost is in their own rows. `skill_source` is `scan` for a session no
   persona row names, which may be someone else's session in that folder.
7. `wake_rewrites` (Claude only): requests that came after the cache expired (5 minutes after the
   same transcript's previous response, or 1 hour when its latest cache write used the 1-hour
   cache) and wrote more cache than they read, rewriting the prefix; `wake_rewrite_tokens` is what
   they wrote.

## Files

- `runs.jsonl`: one row per root run, key `box:root_instance`. Holds tokens per route, model,
  inference geography and tier in `usage`, never cost. JSON Lines keeps lists and nested usage
  intact and merges across boxes by concatenation; `report` turns it into CSV.
- `workers.jsonl`: one row per worker, for drilling into a run.
- `cache.json`: parsed transcripts keyed by size and mtime, and the first text seen of each brief.

## Report and prices

`report` prices rows with `prices.json` at report time, so prices can change without
re-collecting. `cost_usd` uses each usage entry's billing route and is blank when a route's rate is
unknown; `cost_complete` says whether every part was priced. `list_cost_usd` is the public API list
price of the same tokens, for comparing routes. `cc_cost_usd` is Claude Code's own estimate (Claude
parts only). `--summary skill,model,effort` groups runs. `--input a.jsonl b.jsonl` reads several
boxes' rows.

## Hourly over-budget check

`report --over [USD]` prints one line per run whose list cost exceeds USD (default 300) and that is
live or ended in the last `--since` hours (default 24; 0 for all): box, bot, Project, skill,
tickets, root instance (with `/<session id prefix>` for an orchestrator session), live or ended, list cost, elapsed time and children. Live runs come first,
newest first, then ended runs, costliest first, then one total line. A cost ending in `+` has an
unpriced part. It prints `none` when no run qualifies, and exits 0 either way.

Hourly, from a checkout of this repo (a warm `collect --no-quality` takes about 15 s on dev2; run a
full `collect` at least daily for quality):

```
0 * * * * python3 -I <checkout>/tools/usage/sdlc_usage.py collect --no-quality >/dev/null && python3 -I <checkout>/tools/usage/sdlc_usage.py report --over 300
```

## Tests

`python3 -I -m unittest discover -s tools/usage/tests`

## Limits

- A long-lived orchestrator session is one row, so its cost grows until the persona restarts.
- Cursor and Droid workers have no usage in their records: their rows count them in `children`
  and `unpriced_agents` but not in tokens.
- Transcripts deleted or rotated before a collect are lost; agent-director keeps finished rows only
  for its retention period, so collect at least daily.
- A brief rewritten before the first collect gives the later text. Ticket IDs are pattern matches:
  a prompt naming related tickets lists them too, first one first.
- A reused instance id (`reuse_finished`) is one worker with several transcripts.
- Haiku 5.5 prompts over 100k tokens are priced at the short rate.
