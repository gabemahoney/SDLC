#!/usr/bin/env python3
"""Read-only collector of token use per SDLC skill run (b.cho). Python 3 stdlib only.

  sdlc_usage.py collect [--out DIR] [--box NAME] [--no-quality] [--skills-dir DIR] [--cscb-config FILE]
  sdlc_usage.py report  [--out DIR] [--prices FILE] [--summary FIELD[,FIELD]] [--over [USD] [--since HOURS]]

collect reads agent-director rows, worker and orchestrator transcripts (Claude Code JSONL, Codex
rollouts) and, optionally, bees tickets, and merges one row per root run or orchestrator session
into DIR/runs.jsonl and one row per worker into DIR/workers.jsonl. It never writes anywhere else and
never reads process environments or credential files. report prices the rows with prices.json and
prints CSV, or with --over one line per run above a list cost. See README.md.
"""
import argparse
import csv
import datetime as dt
import glob
import json
import os
import re
import socket
import subprocess
import sys
import time

SCHEMA = 1
CLAUDE_PARSER = 3  # bump when parse_claude's result changes, so cached results are re-parsed
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = os.path.join(os.path.expanduser("~"), ".local", "share", "sdlc-usage")
DEFAULT_CSCB_CONFIG = os.path.join(os.path.expanduser("~"), ".config", "claude-slack-channel-bots", "config.json")
CACHE_TTL_S = 300  # Claude's 5-minute prompt-cache lifetime; the 1-hour cache lasts CACHE_TTL_1H_S
CACHE_TTL_1H_S = 3600
LIVE = {"pending", "waiting", "working", "ask_user", "check_permission"}
GET_MANY_CAP = 20
TOKEN_FIELDS = ("in", "out", "cache_read", "cache_write", "cache_write_1h")
CODEX_LONG_PROMPT = 272000  # OpenAI/OpenRouter long-context price threshold (whole request)
NOT_TICKET_EXT = {"txt", "log", "csv", "yml", "xml", "tgz", "pem", "key", "env", "cfg", "ini", "tla", "sql",
                  "zip", "pdf", "png", "jpg", "gif", "svg", "bak", "out", "err", "tmp", "cfg", "toml", "json", "yaml"}


# ---------------------------------------------------------------- small helpers

def parse_ts(ts):
    """ISO timestamp to aware datetime; None when absent or unparseable."""
    if not ts:
        return None
    ts = ts.replace("Z", "+00:00")
    head, sep, rest = ts.partition(".")
    if sep:  # fromisoformat before 3.11 wants 3 or 6 fraction digits
        i = 0
        while i < len(rest) and rest[i].isdigit():
            i += 1
        ts = f"{head}.{rest[:i][:6].ljust(6, '0')}{rest[i:]}"
    try:
        t = dt.datetime.fromisoformat(ts)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def iso(t):
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if t else None


def zero():
    return {k: 0 for k in TOKEN_FIELDS}


def add_tokens(dst, src):
    for k in TOKEN_FIELDS:
        dst[k] = dst.get(k, 0) + (src.get(k) or 0)
    return dst


def canonical_model(m):
    """Price-table key: drop provider prefixes, 'bedrock-', context suffixes like [1m]."""
    if not m:
        return ""
    m = re.sub(r"\[.*?\]$", "", m.strip())
    m = m.split("/")[-1]
    if m.startswith("bedrock-"):
        m = m[len("bedrock-"):]
    return m


def arg_value(args, *names):
    for i, a in enumerate(args or []):
        for n in names:
            if a == n and i + 1 < len(args):
                return args[i + 1]
            if a.startswith(n + "="):
                return a.split("=", 1)[1]
    return None


def write_jsonl_atomic(path, rows):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        for r in rows:
            f.write(json.dumps(r, sort_keys=True) + "\n")
    os.replace(tmp, path)


def read_jsonl(path):
    out = []
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line:
                    out.append(json.loads(line))
    return out


# ---------------------------------------------------------------- agent-director (read-only verbs)

def ad(*args):
    r = subprocess.run(["agent-director", *args], capture_output=True, text=True, timeout=300)
    if not r.stdout.strip():
        raise RuntimeError(f"agent-director {args[0]} gave no output: {r.stderr.strip()[:300]}")
    return json.loads(r.stdout.splitlines()[0])


def load_ad_rows():
    """All rows, finished ones included: (workers, CSCB orchestrator persona rows), each by id.
    Two filtered lists: an unfiltered list can exceed agent-director's store op limit on busy boxes."""
    light = []
    for states in ("ended,missing", ",".join(sorted(LIVE))):
        light += ad("list", "--state", states).get("spawns", [])
    ids = [r["instance_id"] for r in light]
    full, cscb = {}, {}
    for i in range(0, len(ids), GET_MANY_CAP):
        for r in ad("get-many", *ids[i:i + GET_MANY_CAP]).get("spawns", []):
            (cscb if r["instance_id"].startswith("cscb_") else full)[r["instance_id"]] = r
    return full, cscb


# ---------------------------------------------------------------- transcripts

def _claude_prompt_text(o):
    if o.get("isMeta") or o.get("isCompactSummary"):
        return None
    c = (o.get("message") or {}).get("content")
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
            return None
        texts = [b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text"]
        return "\n".join(texts) if texts else None
    return None


def parse_claude_file(path, want_prompt=True):
    """One Claude Code JSONL file: deduplicated per-message usage, the last cost-state record,
    the first human prompt, first/last timestamps, the first cwd, and wake rewrites: requests that
    came after the cache's lifetime (1 hour when the file's latest cache write used the 1-hour cache,
    else 5 minutes) since the file's previous response and wrote more cache than they read, so the
    cache had expired and its prefix was written again."""
    msgs = {}  # message id -> (model, usage) ; a message is logged once per content block
    cost_state = {}  # startTime -> last record
    prompt = None
    first = last = None
    cwd = None
    prev_asst = None
    ttl = CACHE_TTL_S
    wake = {"count": 0, "tokens": 0}
    with open(path, "rb") as fh:
        for raw in fh:
            is_asst = b'"type":"assistant"' in raw
            is_cost = b'"type":"cost-state"' in raw
            is_user = want_prompt and prompt is None and b'"type":"user"' in raw
            if not (is_asst or is_cost or is_user):
                continue
            try:
                o = json.loads(raw)
            except ValueError:
                continue
            t = o.get("type")
            ts = o.get("timestamp")
            if ts and t in ("assistant", "user"):
                first = first or ts
                last = ts
            if t in ("assistant", "user") and cwd is None:
                cwd = o.get("cwd")
            if t == "assistant":
                m = o.get("message") or {}
                u = m.get("usage")
                if u and m.get("model") != "<synthetic>":
                    mid = m.get("id") or o.get("requestId") or o.get("uuid")
                    now = parse_ts(ts)
                    cw = u.get("cache_creation_input_tokens") or 0
                    if mid not in msgs:
                        if prev_asst and now and (now - prev_asst).total_seconds() > ttl \
                                and cw > (u.get("cache_read_input_tokens") or 0):
                            wake["count"] += 1
                            wake["tokens"] += cw
                        if cw:
                            w1h = (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0
                            ttl = CACHE_TTL_1H_S if w1h else CACHE_TTL_S
                    msgs[mid] = (m.get("model") or "", u)
                    prev_asst = now or prev_asst
            elif t == "cost-state":
                cost_state[o.get("startTime")] = o
            elif t == "user" and prompt is None:
                prompt = _claude_prompt_text(o)
    return msgs, cost_state, prompt, first, last, cwd, wake


def claude_usage_from_msgs(msgs):
    by = {}
    geo_count = {}
    for model, u in msgs.values():
        cc = u.get("cache_creation") or {}
        w1h = cc.get("ephemeral_1h_input_tokens") or 0
        tok = {"in": u.get("input_tokens") or 0, "out": u.get("output_tokens") or 0,
               "cache_read": u.get("cache_read_input_tokens") or 0,
               "cache_write": u.get("cache_creation_input_tokens") or 0, "cache_write_1h": w1h}
        add_tokens(by.setdefault(model, zero()), tok)
        g = u.get("inference_geo") or ""
        geo_count.setdefault(canonical_model(model), {}).setdefault(g, 0)
        geo_count[canonical_model(model)][g] += 1
    geo = {m: max(c, key=c.get) for m, c in geo_count.items()}
    return by, geo


def parse_claude(path):
    """A Claude worker: main transcript plus in-process subagent transcripts
    (<session>/subagents/*.jsonl). Tokens come from the last cost-state record (Claude Code's own
    tally, which also covers compactions, side queries and subagents) when it is at least the
    per-message sum; otherwise from the per-message sum."""
    msgs, cost_state, prompt, first, last, cwd, wake = parse_claude_file(path)
    sub_files = sorted(glob.glob(os.path.join(path[:-len(".jsonl")], "subagents", "*.jsonl")))
    for sf in sub_files:
        smsgs, _, _, _, slast, _, swake = parse_claude_file(sf, want_prompt=False)
        msgs.update(smsgs)
        wake = {k: wake[k] + swake[k] for k in wake}
        if slast and (not last or slast > last):
            last = slast
    by_msg, geo = claude_usage_from_msgs(msgs)
    by_cs = {}
    cc_cost = None
    if cost_state:
        cc_cost = 0.0
        for rec in cost_state.values():  # one per process start; sum them
            cc_cost += rec.get("totalCostUSD") or 0
            for model, v in (rec.get("modelUsage") or {}).items():
                w1h = v.get("cacheCreationEphemeral1hInputTokens") or 0
                add_tokens(by_cs.setdefault(model, zero()), {
                    "in": v.get("inputTokens") or 0, "out": v.get("outputTokens") or 0,
                    "cache_read": v.get("cacheReadInputTokens") or 0,
                    "cache_write": v.get("cacheCreationInputTokens") or 0, "cache_write_1h": w1h})

    def total(by):
        return sum(sum(t.values()) - t["cache_write_1h"] for t in by.values())
    if by_cs and total(by_cs) >= total(by_msg):
        by, source = by_cs, "cost-state"
    else:
        by, source = by_msg, "messages"
    usage = [dict(model=m, geo=geo.get(canonical_model(m), ""), tier="std", **t) for m, t in sorted(by.items())]
    return {"kind": "claude", "prompt": prompt, "first_ts": first, "last_ts": last, "usage": usage,
            "token_source": source, "cc_cost_usd": round(cc_cost, 6) if cc_cost is not None else None,
            "msg_tokens": by_msg, "subagents": len(sub_files), "models": sorted(by), "cwd": cwd,
            "wake_rewrites": wake["count"], "wake_rewrite_tokens": wake["tokens"]}


CODEX_SKIP_PREFIXES = ("<environment_context>", "# AGENTS.md", "<user_instructions>", "<skill>", "<permissions")


def parse_codex(path):
    """A Codex rollout: per-response usage records (deduplicated by response id), the model of each
    turn, the first user message and the skills Codex injected into the first turn."""
    turn_model, turn_effort = {}, {}
    recs = {}
    prompt = None
    injected = []
    user_msgs = 0
    first = last = None
    final_total = None
    meta = {}
    with open(path, "rb") as fh:
        for n, raw in enumerate(fh):
            if not (n == 0 or b'"token_usage_record"' in raw or b'"turn_context"' in raw
                    or b'"user_message"' in raw or (user_msgs < 2 and b'"role":"user"' in raw)
                    or b'"token_count"' in raw):
                continue
            try:
                o = json.loads(raw)
            except ValueError:
                continue
            t = o.get("type")
            p = o.get("payload") or {}
            ts = o.get("timestamp")
            if ts:
                first = first or ts
                last = ts
            if t == "session_meta":
                meta = p
            elif t == "turn_context":
                turn_model[p.get("turn_id")] = p.get("model")
                turn_effort[p.get("turn_id")] = p.get("effort")
            elif t == "token_usage_record":
                recs[p.get("response_id") or len(recs)] = (p.get("turn_id"), p.get("usage") or {})
            elif t == "event_msg" and p.get("type") == "user_message":
                user_msgs += 1
                if prompt is None:
                    prompt = p.get("message")
            elif t == "event_msg" and p.get("type") == "token_count":
                final_total = ((p.get("info") or {}).get("total_token_usage")) or final_total
            elif t == "response_item" and p.get("type") == "message" and p.get("role") == "user" and user_msgs < 2:
                for c in p.get("content") or []:
                    txt = c.get("text") or ""
                    if txt.startswith("<skill>"):
                        mm = re.search(r"<name>([^<]+)</name>", txt)
                        if mm:
                            injected.append(mm.group(1).strip())
                    elif prompt is None and txt and not txt.startswith(CODEX_SKIP_PREFIXES):
                        prompt = txt
    default_model = next((m for m in turn_model.values() if m), "")
    by = {}
    source = "usage-records"
    items = list(recs.values())
    if not items and final_total:
        source = "token-count-total"
        items = [(None, final_total)]
    for turn, u in items:
        model = turn_model.get(turn) or default_model
        inp = u.get("input_tokens") or 0
        cached = u.get("cached_input_tokens") or 0
        cw = u.get("cache_write_input_tokens") or 0
        tier = "long" if inp > CODEX_LONG_PROMPT and source == "usage-records" else "std"
        tok = {"in": max(inp - cached - cw, 0), "out": u.get("output_tokens") or 0,
               "cache_read": cached, "cache_write": cw, "cache_write_1h": 0}
        add_tokens(by.setdefault((model, tier), zero()), tok)
    usage = [dict(model=m, geo="", tier=tr, **t) for (m, tr), t in sorted(by.items())]
    efforts = [e for e in turn_effort.values() if e]
    return {"kind": "codex", "prompt": prompt, "first_ts": first, "last_ts": last, "usage": usage,
            "token_source": source, "cc_cost_usd": None, "injected_skills": injected,
            "session_id": meta.get("session_id") or meta.get("id"), "thread_id": meta.get("id"),
            "parent_thread": (((meta.get("source") or {}) if isinstance(meta.get("source"), dict) else {})
                              .get("subagent") or {}).get("thread_spawn", {}).get("parent_thread_id"),
            "effort": efforts[0] if efforts else None, "models": sorted({m for m, _ in by})}


def codex_meta_first_line(path):
    try:
        with open(path, "rb") as fh:
            p = json.loads(fh.readline()).get("payload") or {}
    except (OSError, ValueError):
        return None
    return {"id": p.get("id"), "session_id": p.get("session_id") or p.get("id"),
            "subagent": isinstance(p.get("source"), dict)}


class Cache:
    """Parsed transcript results keyed by path, reused while size and mtime are unchanged."""

    def __init__(self, path):
        self.path = path
        try:
            with open(path) as f:
                self.data = json.load(f)
            if self.data.get("schema") != SCHEMA:
                self.data = {}
        except (OSError, ValueError):
            self.data = {}
        self.data.setdefault("schema", SCHEMA)
        self.data.setdefault("files", {})
        self.data.setdefault("codex_meta", {})
        self.data.setdefault("briefs", {})
        self.hits = self.misses = 0

    def get(self, path, parser):
        try:
            st = os.stat(path)
        except OSError:
            return None
        key = [st.st_size, int(st.st_mtime)]
        if parser is parse_claude:  # subagent files change the result too
            key.append(CLAUDE_PARSER)
            for sf in glob.glob(os.path.join(path[:-len(".jsonl")], "subagents", "*.jsonl")):
                s2 = os.stat(sf)
                key += [s2.st_size, int(s2.st_mtime)]
        hit = self.data["files"].get(path)
        if hit and hit.get("key") == key:
            self.hits += 1
            return hit["result"]
        self.misses += 1
        res = parser(path)
        self.data["files"][path] = {"key": key, "result": res}
        return res

    def codex_children(self, session_roots, since):
        """session_id -> [rollout paths of Codex in-process subagent threads]."""
        out = {}
        cm = self.data["codex_meta"]
        for root in session_roots:
            for day in glob.glob(os.path.join(root, "*", "*", "*")):
                try:
                    d = dt.datetime.strptime("/".join(day.split("/")[-3:]), "%Y/%m/%d").replace(tzinfo=dt.timezone.utc)
                except ValueError:
                    continue
                if since and d < since - dt.timedelta(days=1):
                    continue
                for p in glob.glob(os.path.join(day, "rollout-*.jsonl")):
                    m = cm.get(p)
                    if m is None:
                        m = codex_meta_first_line(p)
                        if m is None:
                            continue
                        cm[p] = m
                    if m["subagent"]:
                        out.setdefault(m["session_id"], []).append(p)
        return out

    def save(self, live_paths):
        self.data["files"] = {p: v for p, v in self.data["files"].items() if p in live_paths}
        self.data["codex_meta"] = {p: v for p, v in self.data["codex_meta"].items() if os.path.exists(p)}
        tmp = self.path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(self.data, f)
        os.replace(tmp, self.path)


# ---------------------------------------------------------------- classification

def load_skill_names(skills_dir):
    names = set()
    for d in [skills_dir] if skills_dir else [os.path.join(HERE, "..", "..", "skills")]:
        if os.path.isdir(d):
            names |= {n for n in os.listdir(d) if os.path.isfile(os.path.join(d, n, "SKILL.md"))}
    return names


def skill_regexes(names):
    alt = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
    end = r"(?![\w-])"
    return [
        re.compile(rf"<command-name>/?({alt}){end}"),
        re.compile(rf"(?<![\w/.\-$])[/$]({alt}){end}"),
        re.compile(rf"skills/({alt})/SKILL\.md"),
        re.compile(rf"(?i)\b(?:run|runs|running|follow|invoke)\s+(?:the\s+)?({alt}){end}"),
        re.compile(rf"(?i)\bthe\s+({alt})\s+skill\b"),
    ]


# Skills a launch names as a setup step or writing method next to the skill it runs.
AUX_SKILLS = ("configure-worktree", "teardown-worktree", "skill-writing")
PLAIN_RX = re.compile(r"(?i)\b(?:plain task|not an sdlc skill run|no sdlc skill|do not (?:load|invoke)[^.\n]*\bskill)")


def detect_skills(text, regexes):
    """SDLC skills a launch prompt or brief invokes, in order of first mention; [] when the text
    declares itself a plain task near its start."""
    if not text or PLAIN_RX.search(text[:800]):
        return []
    hits = {}
    for rx in regexes:
        for m in rx.finditer(text):
            if m.group(1) not in hits or m.start() < hits[m.group(1)]:
                hits[m.group(1)] = m.start()
    return [k for k, _ in sorted(hits.items(), key=lambda kv: kv[1])]


def detect_skill(text, regexes):
    """The run's skill: the first named skill that isn't a setup or method skill, else the first."""
    names = detect_skills(text, regexes)
    main = [n for n in names if n not in AUX_SKILLS]
    return (main or names or [None])[0]


TICKET_DOT = re.compile(r"(?<![\w.\-])((?:b|t\d+)\.[a-z0-9]{3}(?:\.[a-z0-9]{2,3})*)(?![\w])")
TICKET_DASH = re.compile(r"(?<![\w.\-])(b|t\d+)-([a-z0-9]{3})(?=[-/.])")


def detect_tickets(prompt):
    """bees IDs named in a prompt (b.abc, t1.abc.de; also b-abc in file names), in order."""
    if not prompt:
        return []
    found = []
    for m in TICKET_DOT.finditer(prompt):
        tid = m.group(1)
        if tid.split(".")[-1] in NOT_TICKET_EXT or tid.split(".")[1] in NOT_TICKET_EXT:
            continue
        found.append((m.start(), tid))
    for m in TICKET_DASH.finditer(prompt):
        if m.group(2) not in NOT_TICKET_EXT:
            found.append((m.start(), f"{m.group(1)}.{m.group(2)}"))
    out = []
    for _, t in sorted(found):
        if t not in out:
            out.append(t)
    return out


def bee_of(tid):
    parts = tid.split(".")
    return "b." + parts[1] if len(parts) >= 2 else tid


PROJ_RX = re.compile(r"(/[^\s'\"`]*?/projects/[^/\s'\"`]+)")


def project_of(cwd, prompt):
    """(name, folder): the folder under a `projects/` directory holding cwd, else one the prompt names."""
    for src in (cwd or "", prompt or ""):
        m = PROJ_RX.search(src)
        if m:
            folder = m.group(1).rstrip(".,;:)")
            return os.path.basename(folder), folder
    return (os.path.basename(cwd.rstrip("/")) if cwd else ""), None


def route_of(agent, model, template, jsonl_path):
    t = (template or "").upper()
    m = model or ""
    if agent == "claude":
        if m.startswith("aws/") or "_HUB_" in t or "/.claude-hub/" in (jsonl_path or "") or "/.claude-infhub/" in (jsonl_path or ""):
            return "inferencehub"
        if "/.claude/" in (jsonl_path or "") or "SEAT" in t:
            return "claude-seat"
        return "unknown"
    if agent == "codex":
        if m.startswith("openai/") or "_OR_" in t:
            return "openrouter"
        return "codex"
    return agent or "unknown"


def effort_of(row, parsed):
    args = row.get("agent_args") or []
    if row.get("agent") == "claude":
        return arg_value(args, "--effort")
    if row.get("agent") == "codex":
        for i, a in enumerate(args):
            if a == "-c" and i + 1 < len(args) and args[i + 1].startswith("model_reasoning_effort"):
                return args[i + 1].split("=", 1)[1].strip('"')
        return (parsed or {}).get("effort")
    model = arg_value(args, "--model", "-m") or ""
    for lvl in ("max", "xhigh", "high", "medium", "low"):
        if f"-{lvl}" in model:
            return lvl
    return None


def arg_prompt(row):
    """A prompt passed as the launch's last argument (some launches do this): free text, not a flag."""
    args = row.get("agent_args") or []
    if args and not args[-1].startswith("-") and " " in args[-1].strip():
        return args[-1]
    return None


BRIEF_RX = re.compile(r"(/[^\s'\"`()]+\.(?:md|txt))")


def brief_paths(prompt):
    """Brief files a launch prompt points at: .md/.txt paths other than the worker prompt and skill files."""
    out = []
    for m in BRIEF_RX.finditer(prompt or ""):
        path = m.group(1).rstrip(".,;:")
        if path.endswith("worker-prompt.md") or path.endswith("/SKILL.md") or "/.sdlc/" in path or path.endswith("CLAUDE.md"):
            continue
        if path not in out:
            out.append(path)
    return out


def read_brief(path, cache, limit=200_000):
    """Skill-detection input from a brief file. The first text seen is cached and kept after the
    file is gone or rewritten, so a row's skill doesn't change when the brief is cleaned up."""
    hit = cache.data["briefs"].get(path)
    if hit is not None:
        return hit
    try:
        with open(path, errors="replace") as f:
            text = f.read(limit)
    except OSError:
        return None
    cache.data["briefs"][path] = text[:20000]
    return cache.data["briefs"][path]


# ---------------------------------------------------------------- workers and runs

def build_workers(full, cache, regexes, box):
    """One record per agent-director worker with its own transcript usage."""
    codex_roots = {os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(r["jsonl_path"]))))
                   for r in full.values() if r.get("agent") == "codex" and r.get("jsonl_path")}
    starts = [parse_ts(r.get("started_at")) for r in full.values()]
    since = min([s for s in starts if s] or [None]) if starts else None
    codex_kids = cache.codex_children(sorted(codex_roots), since)
    used_paths = set()
    workers = {}
    for iid, r in full.items():
        agent = r.get("agent")
        labels = r.get("labels") or {}
        paths = [p.get("jsonl_path") for p in (r.get("prior_sessions") or []) if p.get("jsonl_path")]
        if r.get("jsonl_path"):
            paths.append(r["jsonl_path"])
        parser = parse_claude if agent == "claude" else parse_codex if agent == "codex" else None
        parsed_list = []
        for p in paths:
            if parser and os.path.exists(p):
                used_paths.add(p)
                parsed_list.append(cache.get(p, parser))
        subagents = 0
        if agent == "codex":
            sids = {pl.get("session_id") for pl in parsed_list if pl}
            for sid in sids:
                for kp in codex_kids.get(sid, []):
                    used_paths.add(kp)
                    kid = cache.get(kp, parse_codex)
                    if kid:
                        parsed_list.append(dict(kid, prompt=None))
                        subagents += 1
        parsed_list = [p for p in parsed_list if p]
        model_arg = arg_value(r.get("agent_args"), "--model", "-m") or ""
        route = route_of(agent, model_arg, labels.get("template"), r.get("jsonl_path"))
        usage = {}
        for pl in parsed_list:
            for u in pl["usage"]:
                k = (route, canonical_model(u["model"] or model_arg), u.get("geo", ""), u.get("tier", "std"))
                add_tokens(usage.setdefault(k, zero()), u)
            if agent == "claude":
                subagents += pl.get("subagents", 0)
        prompt = next((pl.get("prompt") for pl in parsed_list if pl.get("prompt")), None) or arg_prompt(r)
        skill = detect_skill(prompt, regexes)
        tickets = detect_tickets(prompt)
        skill_source = "prompt" if skill else None
        if (not skill or not tickets) and not PLAIN_RX.search((prompt or "")[:800]):
            # the skill and ticket are often named in a brief file the prompt points at
            for bp in brief_paths(prompt):
                text = read_brief(bp, cache)
                if not text:
                    continue
                if not skill:
                    skill = detect_skill(text, regexes)
                    skill_source = "brief" if skill else None
                if not tickets:
                    tickets = detect_tickets(text)[:5]
                if skill and tickets:
                    break
        if not skill:  # Codex loads a skill the prompt names in a form the patterns missed
            inj = next((pl.get("injected_skills") for pl in parsed_list if pl.get("injected_skills")), [])
            skill = next((s for s in inj if detect_skill("/" + s, regexes)), None)
            skill_source = "codex-injected" if skill else None
        firsts = [parse_ts(pl.get("first_ts")) for pl in parsed_list]
        lasts = [parse_ts(pl.get("last_ts")) for pl in parsed_list]
        start = parse_ts(r.get("started_at")) or min([t for t in firsts if t] or [None])
        end = parse_ts(r.get("ended_at")) if r.get("state") not in LIVE else None
        if end is None and r.get("state") not in LIVE:
            end = max([t for t in lasts if t] or [None]) or parse_ts(r.get("last_seen_at"))
        cc = [pl.get("cc_cost_usd") for pl in parsed_list if pl.get("cc_cost_usd") is not None]
        models = sorted({k[1] for k in usage})
        workers[iid] = {
            "schema": SCHEMA, "box": box, "instance_id": iid, "parent_id": r.get("parent_id"),
            "agent": agent, "template": labels.get("template"), "labels": labels,
            "state": r.get("state"), "cwd": r.get("cwd"),
            "model": canonical_model(model_arg) or (models[0] if models else ""),
            "model_arg": model_arg, "effort": effort_of(r, parsed_list[0] if parsed_list else None),
            "route": route, "skill": skill, "skill_source": skill_source, "tickets": tickets,
            "prompt_head": (prompt or "")[:300],
            "start": iso(start), "end": iso(end),
            "transcripts": len(paths), "transcript_found": bool(parsed_list),
            "token_source": ",".join(sorted({pl.get("token_source") for pl in parsed_list})) or None,
            "cc_cost_usd": round(sum(cc), 6) if cc else None,
            "subagents": subagents,
            "wake_rewrites": sum(pl.get("wake_rewrites") or 0 for pl in parsed_list),
            "wake_rewrite_tokens": sum(pl.get("wake_rewrite_tokens") or 0 for pl in parsed_list),
            "usage": [dict(route=k[0], model=k[1], geo=k[2], tier=k[3], **t) for k, t in sorted(usage.items())],
        }
    return workers, used_paths


def totals(usage):
    t = zero()
    for u in usage:
        add_tokens(t, u)
    return t


def merge_usage(lists):
    acc = {}
    for lst in lists:
        for u in lst:
            k = (u["route"], u["model"], u.get("geo", ""), u.get("tier", "std"))
            add_tokens(acc.setdefault(k, zero()), u)
    return [dict(route=k[0], model=k[1], geo=k[2], tier=k[3], **t) for k, t in sorted(acc.items())]


def build_runs(workers, box):
    """Roll every worker up to its root: the nearest ancestor whose parent is not a recorded worker
    (a CSCB orchestrator persona, or a parent row agent-director no longer keeps)."""
    def root_of(iid):
        seen = set()
        while True:
            p = workers[iid].get("parent_id")
            if not p or p not in workers or iid in seen:
                return iid
            seen.add(iid)
            iid = p
    groups = {}
    for iid in workers:
        groups.setdefault(root_of(iid), []).append(iid)
    runs = []
    for rid, members in groups.items():
        root = workers[rid]
        kids = [workers[m] for m in members if m != rid]
        parent = root.get("parent_id") or ""
        if parent.startswith("cscb_"):
            bot = parent[len("cscb_"):]
        elif not parent:
            bot = "none"
        else:
            bot = "unrecorded-parent:" + parent[:8]
        pname, pfolder = project_of(root.get("cwd"), root.get("prompt_head"))
        child_skills = {}
        for k in kids:
            s = k.get("skill") or "plain"
            child_skills[s] = child_skills.get(s, 0) + 1
        all_members = [root] + kids
        usage = merge_usage([w["usage"] for w in all_members])
        live = any(w.get("state") in LIVE for w in all_members)
        start = parse_ts(root.get("start"))
        ends = [parse_ts(w.get("end")) for w in all_members]
        end = None if live or any(e is None for e in ends) else max(ends)
        cc = [w["cc_cost_usd"] for w in all_members if w.get("cc_cost_usd") is not None]
        tickets = list(root.get("tickets") or [])
        runs.append({
            "schema": SCHEMA, "key": f"{box}:{rid}", "box": box, "bot": bot, "project": pname,
            "project_folder": pfolder, "cwd": root.get("cwd"),
            "skill": root.get("skill") or "plain", "skill_source": root.get("skill_source"), "tickets": tickets,
            "root_instance": rid, "agent": root.get("agent"), "template": root.get("template"),
            "model": root.get("model"), "effort": root.get("effort"), "route": root.get("route"),
            "models": sorted({u["model"] for u in usage}),
            **{f"tokens_{k}": v for k, v in totals(usage).items()},
            "children": len(kids), "inproc_subagents": sum(w.get("subagents", 0) for w in all_members),
            "child_skills": child_skills,
            "child_agents": sorted({w.get("agent") for w in kids if w.get("agent")}),
            "start": iso(start), "end": iso(end), "live": live,
            "elapsed_s": int((end - start).total_seconds()) if start and end else None,
            "missing_transcripts": sum(1 for w in all_members if not w.get("transcript_found")),
            "unpriced_agents": sorted({w["agent"] for w in all_members if w.get("agent") not in ("claude", "codex")}),
            "cc_cost_usd": round(sum(cc), 4) if cc else None,
            "wake_rewrites": sum(w.get("wake_rewrites") or 0 for w in all_members),
            "wake_rewrite_tokens": sum(w.get("wake_rewrite_tokens") or 0 for w in all_members),
            "usage": usage, "quality": None,
        })
    return runs


# ---------------------------------------------------------------- orchestrator (CSCB persona) sessions

def claude_slug(folder):
    """Claude Code's folder name under <config dir>/projects for a working directory."""
    return re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(os.path.expanduser(folder)))


def load_cscb_config(path):
    """(config dirs, {slug: (persona, working dir)}) from CSCB's config.json; reads no other field."""
    try:
        with open(path) as f:
            cfg = json.load(f)
    except (OSError, ValueError):
        return set(), {}
    dirs = {cfg["claude_config_dir"]} if cfg.get("claude_config_dir") else set()
    slugs = {}
    for p in cfg.get("personas") or []:
        if p.get("claude_config_dir"):
            dirs.add(p["claude_config_dir"])
        if p.get("name") and p.get("working_directory"):
            wd = os.path.expanduser(p["working_directory"])
            slugs.setdefault(claude_slug(wd), (p["name"], wd))
    return {os.path.expanduser(d) for d in dirs}, slugs


def build_orchestrators(cscb_rows, cscb_cfg, cache, worker_paths, runs, box):
    """One row per CSCB persona session (skill `orchestrator`, bot = persona), so bot spend is
    counted. Sessions come from the persona rows' current and prior transcripts and from a scan of
    the persona working directories in CSCB's config dirs. A session copied to several folders
    counts once (its largest copy), and any session a worker row owns is left to that worker."""
    cfg_dirs, slugs = cscb_cfg
    worker_sids = {os.path.basename(p)[:-len(".jsonl")] for p in worker_paths}
    cand = {}  # session id -> {"paths": set, "persona", "row", "cwd", "source"}
    for iid, r in cscb_rows.items():
        persona = (r.get("labels") or {}).get("persona") or iid[len("cscb_"):]
        if r.get("cwd"):
            slugs.setdefault(claude_slug(r["cwd"]), (persona, r["cwd"]))
        paths = [p.get("jsonl_path") for p in (r.get("prior_sessions") or []) if p.get("jsonl_path")]
        if r.get("jsonl_path"):
            paths.append(r["jsonl_path"])
        for p in paths:
            cfg_dirs.add(os.path.dirname(os.path.dirname(os.path.dirname(p))))
            c = cand.setdefault(os.path.basename(p)[:-len(".jsonl")],
                                {"paths": set(), "persona": persona, "row": iid, "cwd": r.get("cwd"), "source": "agent-director"})
            c["paths"].add(p)
    for d in sorted(cfg_dirs):
        for slug, (persona, wd) in slugs.items():
            for p in glob.glob(os.path.join(d, "projects", slug, "*.jsonl")):
                c = cand.setdefault(os.path.basename(p)[:-len(".jsonl")],
                                    {"paths": set(), "persona": persona, "row": None, "cwd": wd, "source": "scan"})
                c["paths"].add(p)
    used, rows = set(), []
    for sid, c in sorted(cand.items()):
        if sid in worker_sids:
            continue
        existing = [p for p in c["paths"] if os.path.exists(p)]
        if not existing:
            continue
        path = max(existing, key=lambda p: (os.path.getsize(p), p))
        pl = cache.get(path, parse_claude)
        if not pl:
            continue
        used.add(path)
        row = cscb_rows.get(c["row"]) or {}
        model_arg = arg_value(row.get("agent_args"), "--model", "-m") or ""
        route = route_of("claude", model_arg, None, path)
        usage = {}
        for u in pl["usage"]:
            k = (route, canonical_model(u["model"] or model_arg), u.get("geo", ""), u.get("tier", "std"))
            add_tokens(usage.setdefault(k, zero()), u)
        usage = [dict(route=k[0], model=k[1], geo=k[2], tier=k[3], **t) for k, t in sorted(usage.items())]
        live = bool(row.get("jsonl_path")) and os.path.basename(row["jsonl_path"]) == sid + ".jsonl" \
            and row.get("state") in LIVE
        start, last = parse_ts(pl.get("first_ts")), parse_ts(pl.get("last_ts"))
        end = None if live else last
        cwd = pl.get("cwd") or c["cwd"]
        pname, pfolder = project_of(cwd, None)
        launched = [r for r in runs if r.get("bot") == c["persona"] and start and parse_ts(r.get("start"))
                    and start <= parse_ts(r["start"]) and (live or not last or parse_ts(r["start"]) <= last)]
        rows.append({
            "schema": SCHEMA, "key": f"{box}:orchestrator:{sid}", "box": box, "bot": c["persona"],
            "project": pname, "project_folder": pfolder, "cwd": cwd,
            "skill": "orchestrator", "skill_source": c["source"], "tickets": [],
            "root_instance": c["row"] or f"cscb_{c['persona']}", "session_id": sid, "agent": "claude",
            "template": None, "model": canonical_model(model_arg) or (pl["models"][0] if pl.get("models") else ""),
            "effort": arg_value(row.get("agent_args"), "--effort"), "route": route,
            "models": sorted({u["model"] for u in usage}),
            **{f"tokens_{k}": v for k, v in totals(usage).items()},
            "children": len(launched), "inproc_subagents": pl.get("subagents", 0), "child_skills": {},
            "child_agents": [], "start": iso(start), "end": iso(end), "live": live,
            "elapsed_s": int((end - start).total_seconds()) if start and end else None,
            "missing_transcripts": 0, "unpriced_agents": [],
            "cc_cost_usd": pl.get("cc_cost_usd"),
            "wake_rewrites": pl.get("wake_rewrites") or 0, "wake_rewrite_tokens": pl.get("wake_rewrite_tokens") or 0,
            "usage": usage, "quality": None,
        })
    return rows, used


# ---------------------------------------------------------------- quality (bees, read-only)

SECTION_RX = r"^## {name}[^\n]*\n(.*?)(?=^## |\Z)"


def section(body, name):
    m = re.search(SECTION_RX.format(name=re.escape(name)), body or "", re.M | re.S)
    return m.group(1) if m else None


def count_items(text):
    return sum(1 for ln in (text or "").splitlines() if re.match(r"\s*(?:[-*]|\d+[.)])\s+\S", ln))


def bees_json(args, cwd):
    try:
        r = subprocess.run(["bees", *args], capture_output=True, text=True, timeout=120, cwd=cwd)
        return json.loads(r.stdout)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def ticket_quality(t):
    body = t.get("body") or ""
    rr = section(body, "Review rounds")
    rounds = [int(x) for x in re.findall(r"(?i)\bround\s+(\d+)", rr or "")]
    return {
        "type": t.get("ticket_type"), "status": t.get("ticket_status"), "title": t.get("title"),
        "tags": t.get("tags"),
        "idea_review_round": max(rounds) if rounds else None,
        "declined_findings": count_items(section(body, "Declined findings")) if section(body, "Declined findings") is not None else 0,
        "open_items": count_items(section(body, "Open")) if section(body, "Open") is not None else 0,
    }


def add_quality(runs):
    """Per run: each named ticket's current state, and Bugs filed after the run started whose
    title or body names the ticket's bee. Needs the bees CLI and the Project folder on this box."""
    by_folder = {}
    for r in runs:
        if r["tickets"] and r.get("project_folder") and os.path.isdir(r["project_folder"]):
            by_folder.setdefault(r["project_folder"], []).append(r)
    for folder, rs in by_folder.items():
        ids = sorted({t for r in rs for t in r["tickets"]} | {bee_of(t) for r in rs for t in r["tickets"]})
        tickets = {}
        for i in range(0, len(ids), 50):
            res = bees_json(["show-ticket", "--ids", *ids[i:i + 50]], folder) or {}
            for t in res.get("tickets") or []:
                tickets[t["ticket_id"]] = t
        bugs = []
        starts = [parse_ts(r.get("start")) for r in rs]
        earliest = min(starts) if starts and all(starts) else None
        hives = (bees_json(["list-hives"], folder) or {}).get("hives") or []
        # a hive name can be registered for several folders in one scope; query each name once
        for name in sorted({h.get("normalized_name", "") for h in hives if "bug" in h.get("normalized_name", "")}):
            q = bees_json(["execute-freeform-query", "--query-yaml",
                           "{stages: [[hive=%s]], report: [created_at, title]}" % name], folder) or {}
            # only Bugs filed after the earliest run here can count; skip reading older bodies
            bids = [b["ticket_id"] for b in q.get("tickets") or []
                    if not earliest or not parse_ts(b.get("created_at")) or parse_ts(b.get("created_at")) >= earliest]
            for i in range(0, len(bids), 50):
                res = bees_json(["show-ticket", "--ids", *bids[i:i + 50]], folder) or {}
                bugs += res.get("tickets") or []
        for r in rs:
            start = parse_ts(r.get("start"))
            q = {"tickets": {}, "tickets_not_found": [], "bugs_mentioning_after": [], "review_launches": sum(
                v for s, v in r["child_skills"].items() if s.endswith("-review") or s == "product-manager"),
                "reachable": True}
            bees_ids = {bee_of(t) for t in r["tickets"]}
            for t in r["tickets"]:
                if t in tickets:
                    q["tickets"][t] = ticket_quality(tickets[t])
                else:  # never a null entry: consumers read every value as a ticket
                    q["tickets_not_found"].append(t)
            for b in bugs:
                if b["ticket_id"] in bees_ids:
                    continue
                created = parse_ts(b.get("created_at"))
                text = (b.get("title") or "") + "\n" + (b.get("body") or "")
                if (not start or not created or created >= start) and any(
                        re.search(rf"(?<![\w.]){re.escape(x)}(?![\w])", text) for x in bees_ids):
                    q["bugs_mentioning_after"].append(b["ticket_id"])
            r["quality"] = q


def clean_quality(q):
    """Drop null ticket entries, which older collects wrote for tickets bees didn't return."""
    if not q or not isinstance(q.get("tickets"), dict):
        return q
    missing = [t for t, v in q["tickets"].items() if v is None]
    if missing:
        q["tickets"] = {t: v for t, v in q["tickets"].items() if v is not None}
        q["tickets_not_found"] = sorted(set(q.get("tickets_not_found") or []) | set(missing))
    return q


# ---------------------------------------------------------------- collect / report

def collect(opts):
    t0 = time.time()
    os.makedirs(opts.out, exist_ok=True)
    names = load_skill_names(opts.skills_dir)
    if not names:
        sys.exit("no SDLC skills found: run from an SDLC checkout or pass --skills-dir")
    regexes = skill_regexes(names)
    cache = Cache(os.path.join(opts.out, "cache.json"))
    full, cscb = load_ad_rows()
    t_ad = time.time()
    workers, used = build_workers(full, cache, regexes, opts.box)
    runs = build_runs(workers, opts.box)
    orch, orch_used = build_orchestrators(cscb, load_cscb_config(opts.cscb_config), cache, used, runs, opts.box)
    t_tx = time.time()
    rpath, wpath = os.path.join(opts.out, "runs.jsonl"), os.path.join(opts.out, "workers.jsonl")
    old_runs = {r["key"]: r for r in read_jsonl(rpath)}
    if opts.no_quality:  # keep what an earlier collect found, so hourly runs don't erase it
        for r in runs:
            r["quality"] = (old_runs.get(r["key"]) or {}).get("quality")
    else:
        add_quality(runs)
    runs += orch
    t_q = time.time()
    now = iso(dt.datetime.now(dt.timezone.utc))
    for r in runs:
        r["collected_at"] = now
    for w in workers.values():
        w["collected_at"] = now
    # merge: rows from this pass replace earlier ones with the same key; older keys stay
    old_runs.update({r["key"]: r for r in runs})
    for r in old_runs.values():
        r["quality"] = clean_quality(r.get("quality"))
    write_jsonl_atomic(rpath, sorted(old_runs.values(), key=lambda r: (r.get("start") or "", r["key"])))
    old_w = {f'{w["box"]}:{w["instance_id"]}': w for w in read_jsonl(wpath)}
    old_w.update({f'{w["box"]}:{w["instance_id"]}': w for w in workers.values()})
    write_jsonl_atomic(wpath, sorted(old_w.values(), key=lambda w: (w.get("start") or "", w["instance_id"])))
    cache.save(used | orch_used)
    print(json.dumps({"workers": len(workers), "runs": len(runs), "orchestrator_sessions": len(orch),
                      "rows_total": len(old_runs),
                      "transcripts_parsed": cache.misses, "transcripts_cached": cache.hits,
                      "seconds": {"agent_director": round(t_ad - t0, 1), "transcripts": round(t_tx - t_ad, 1),
                                  "quality": round(t_q - t_tx, 1),
                                  "total": round(time.time() - t0, 1)},
                      "out": opts.out}))


def load_prices(path):
    with open(path) as f:
        return json.load(f)


def price_usage(u, prices, which):
    """Cost of one usage entry. which='route' uses the entry's billing route; 'list' the public list
    price. Returns None when any needed price is unknown."""
    model = prices.get("models", {}).get(u["model"])
    if which == "route":
        route = prices.get("routes", {}).get(u["route"])
        if not route or route.get("price") is None:
            return None
        if route["price"] != "list":
            return None
        mult = route.get("multiplier", 1.0)
    else:
        mult = 1.0
    if not model:
        return None
    p = dict(model)
    if u.get("tier") == "long" and model.get("long"):
        p.update(model["long"])
    need = {"in": "input", "out": "output", "cache_read": "cache_read"}
    cost = 0.0
    for k, pk in need.items():
        if u.get(k):
            if p.get(pk) is None:
                return None
            cost += u[k] * p[pk]
    w1h = u.get("cache_write_1h") or 0
    w5m = (u.get("cache_write") or 0) - w1h
    if w5m:
        if p.get("cache_write") is None:
            return None
        cost += w5m * p["cache_write"]
    if w1h:
        if p.get("cache_write_1h") is None:
            return None
        cost += w1h * p["cache_write_1h"]
    geo = (model.get("geo_multiplier") or {}).get(u.get("geo") or "", 1.0)
    if which == "route" and not (prices["routes"][u["route"]].get("geo_applies", True)):
        geo = 1.0
    return cost / 1e6 * geo * mult


CSV_FIELDS = ["box", "bot", "project", "skill", "tickets", "root_instance", "session_id", "agent", "template", "model",
              "effort", "route", "models", "tokens_in", "tokens_out", "tokens_cache_read", "tokens_cache_write",
              "tokens_cache_write_1h", "cost_usd", "cost_complete", "list_cost_usd", "cc_cost_usd", "children",
              "inproc_subagents", "child_skills", "start", "end", "elapsed_s", "live", "missing_transcripts",
              "wake_rewrites", "wake_rewrite_tokens", "review_launches", "bugs_mentioning_after", "ticket_status"]


def report_rows(runs, prices):
    out = []
    for r in runs:
        costs = [price_usage(u, prices, "route") for u in r["usage"]]
        lists = [price_usage(u, prices, "list") for u in r["usage"]]
        q = r.get("quality") or {}
        row = {k: r.get(k) for k in CSV_FIELDS if k in r}
        row.update({
            "tickets": " ".join(r.get("tickets") or []), "models": " ".join(r.get("models") or []),
            "child_skills": " ".join(f"{k}:{v}" for k, v in sorted((r.get("child_skills") or {}).items())),
            "cost_usd": round(sum(c for c in costs if c is not None), 4) if any(c is not None for c in costs) else None,
            "cost_complete": all(c is not None for c in costs) and not r.get("unpriced_agents"),
            "list_cost_usd": round(sum(c for c in lists if c is not None), 4) if lists and all(c is not None for c in lists) else None,
            "list_cost_known_usd": round(sum(c for c in lists if c is not None), 4),
            "review_launches": q.get("review_launches"),
            "bugs_mentioning_after": " ".join(q.get("bugs_mentioning_after") or []),
            "ticket_status": " ".join(f"{t}:{(v or {}).get('status')}" for t, v in (q.get("tickets") or {}).items()),
        })
        out.append(row)
    return out


def fmt_elapsed(s):
    if s is None:
        return "?"
    h, m = divmod(int(s) // 60, 60)
    return f"{h}h{m:02d}m" if h else f"{m}m"


def over_lines(rows, threshold, since_h, now):
    """Lines for runs whose list cost exceeds threshold, live or ended within since_h hours (0: any):
    live runs first, newest first, then ended runs by cost, highest first; then a total line.
    A cost with an unpriced part is the priced part, marked '+'."""
    hits = []
    for r in rows:
        cost = r.get("list_cost_known_usd") or 0.0
        if cost <= threshold:
            continue
        end = parse_ts(r.get("end"))
        if since_h and not r.get("live") and (not end or now - end > dt.timedelta(hours=since_h)):
            continue
        hits.append(r)
    if not hits:
        return ["none"]
    live = sorted((r for r in hits if r.get("live")), key=lambda r: r.get("start") or "", reverse=True)
    ended = sorted((r for r in hits if not r.get("live")), key=lambda r: -(r.get("list_cost_known_usd") or 0))
    out = []
    for r in live + ended:
        elapsed = r.get("elapsed_s")
        if elapsed is None and r.get("live") and parse_ts(r.get("start")):
            elapsed = (now - parse_ts(r["start"])).total_seconds()
        cost = f"${r['list_cost_known_usd']:,.0f}" + ("" if r.get("list_cost_usd") is not None else "+")
        out.append(" | ".join([
            r.get("box") or "", r.get("bot") or "", r.get("project") or "", r.get("skill") or "",
            r.get("tickets") or "-",
            (r.get("root_instance") or "") + (f"/{r['session_id'][:8]}" if r.get("session_id") else ""),
            "live" if r.get("live") else "ended",
            cost, fmt_elapsed(elapsed),
            f"{r.get('children') or 0} " + ("runs launched" if r.get("skill") == "orchestrator" else "children")]))
    total = sum(r.get("list_cost_known_usd") or 0 for r in hits)
    out.append(f"total: {len(hits)} runs over ${threshold:,.0f} ({len(live)} live), ${total:,.0f} list")
    return out


def report(opts):
    runs = read_jsonl(os.path.join(opts.out, "runs.jsonl"))
    if opts.input:
        runs = []
        for p in opts.input:
            runs += read_jsonl(p)
        runs = list({r["key"]: r for r in runs}.values())
    prices = load_prices(opts.prices)
    rows = report_rows(runs, prices)
    if opts.over is not None:
        print("\n".join(over_lines(rows, opts.over, opts.since, dt.datetime.now(dt.timezone.utc))))
        return
    w = csv.writer(sys.stdout)
    if opts.summary:
        keys = opts.summary.split(",")
        agg = {}
        for r in rows:
            k = tuple(str(r.get(x)) for x in keys)
            a = agg.setdefault(k, {"runs": 0, "tokens_in": 0, "tokens_out": 0, "tokens_cache_read": 0,
                                   "tokens_cache_write": 0, "list_cost_usd": 0.0, "list_cost_missing": 0})
            a["runs"] += 1
            for f in ("tokens_in", "tokens_out", "tokens_cache_read", "tokens_cache_write"):
                a[f] += r.get(f) or 0
            if r.get("list_cost_usd") is None:
                a["list_cost_missing"] += 1
            else:
                a["list_cost_usd"] += r["list_cost_usd"]
        cols = ["runs", "tokens_in", "tokens_out", "tokens_cache_read", "tokens_cache_write", "list_cost_usd", "list_cost_missing"]
        w.writerow(keys + cols)
        for k, a in sorted(agg.items(), key=lambda kv: -kv[1]["list_cost_usd"]):
            w.writerow(list(k) + [round(a[c], 2) if isinstance(a[c], float) else a[c] for c in cols])
        return
    w.writerow(CSV_FIELDS)
    for r in sorted(rows, key=lambda r: r.get("start") or ""):
        w.writerow([r.get(k) if r.get(k) is not None else "" for k in CSV_FIELDS])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("collect", help="read agent-director, transcripts and bees; merge rows")
    c.add_argument("--out", default=DEFAULT_OUT)
    c.add_argument("--box", default=socket.gethostname())
    c.add_argument("--no-quality", action="store_true", help="skip bees lookups")
    c.add_argument("--skills-dir", help="SDLC skills folder (default: this repo's skills/)")
    c.add_argument("--cscb-config", default=DEFAULT_CSCB_CONFIG,
                   help="CSCB config.json naming orchestrator config dirs and persona folders")
    r = sub.add_parser("report", help="price rows and print CSV")
    r.add_argument("--out", default=DEFAULT_OUT)
    r.add_argument("--input", nargs="*", help="runs.jsonl files to read instead of OUT/runs.jsonl (e.g. several boxes)")
    r.add_argument("--prices", default=os.path.join(HERE, "prices.json"))
    r.add_argument("--summary", help="group by these comma-separated CSV fields, e.g. skill,model,effort")
    r.add_argument("--over", type=float, nargs="?", const=300.0, metavar="USD",
                   help="print one line per run whose list cost exceeds USD (default 300), or 'none'")
    r.add_argument("--since", type=float, default=24.0, metavar="HOURS",
                   help="with --over: live runs and runs ended within HOURS (default 24; 0 for all)")
    opts = ap.parse_args(argv)
    if opts.cmd == "collect":
        collect(opts)
    else:
        report(opts)


if __name__ == "__main__":
    main()
