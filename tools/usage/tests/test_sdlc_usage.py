"""Unit tests for sdlc_usage.py. Run: python3 -I -m unittest discover -s tools/usage/tests"""
import argparse
import contextlib
import io
import importlib.util
import json
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, "fixtures")
_spec = importlib.util.spec_from_file_location("sdlc_usage", os.path.join(HERE, "..", "sdlc_usage.py"))
su = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(su)

NAMES = su.load_skill_names(os.path.join(FX, "skills"))
RX = su.skill_regexes(NAMES)
CX = os.path.join(FX, "codex", "2026", "12", "20")


def row(iid, agent, path, parent, template, args, state="ended", start="2026-12-20T10:00:00Z", end="2026-12-20T11:00:00Z", cwd="/home/horde/projects/demo-project"):
    return {"instance_id": iid, "agent": agent, "jsonl_path": path, "parent_id": parent, "state": state,
            "labels": {"template": template}, "agent_args": args, "cwd": cwd, "started_at": start,
            "ended_at": end if state not in su.LIVE else None, "prior_sessions": []}


def fake_rows():
    return {
        "main": row("main", "claude", os.path.join(FX, "claude", "sess-1.jsonl"), "cscb_horde_dev_demo",
                    "CLAUDE_WORKER_HIGH", ["--model", "claude-opus-5-5[1m]", "--effort", "high"]),
        "kid": row("kid", "codex", os.path.join(CX, "rollout-2026-12-20T12-00-00-S1.jsonl"), "main",
                   "CODEX_WORKER_SOL_HIGH", ["--model", "gpt-6.1-sol", "-c", 'model_reasoning_effort="high"'],
                   end="2026-12-20T12:30:00Z"),
        "grandkid": row("grandkid", "claude", os.path.join(FX, "claude", "sess-2.jsonl"), "kid",
                        "CLAUDE_HUB_WORKER_LOW", ["--model", "aws/anthropic/bedrock-claude-opus-5-5", "--effort", "low"]),
        "plain": row("plain", "codex", os.path.join(CX, "rollout-2026-12-20T13-00-00-S2.jsonl"), "cscb_horde_dev_other",
                     "CODEX_WORKER_ASTRA_OR_XHIGH", ["--model", "openai/gpt-6-astra", "-c", 'model_reasoning_effort="xhigh"'],
                     state="working", start="2026-12-20T13:00:00Z"),
        "droid": row("droid", "droid", "", "cscb_horde_dev_other", "DROID_WORKER", ["--model", "claude-opus-5-5"],
                     start="2026-12-20T14:00:00Z"),
    }


class SkillAndTickets(unittest.TestCase):
    def test_forms(self):
        cases = {
            "Read x first. Then run /fix-bug as the brief directs.": "fix-bug",
            "$code-writer b.maz: do the task": "code-writer",
            "Read and follow /home/horde/.claude/skills/code-writer-planner/SKILL.md for t1.abc": "code-writer-planner",
            "Run code-review (/x) on Idea b.1e5": "code-review",
            "finish the release skill for bees 0.9.9": "release",
            "<command-name>/code-review</command-name>": "code-review",
            "Read /home/horde/brief.md and carry it out.": None,
            "edit /home/horde/projects/x/skills/fix-bug-notes.md": None,
        }
        for prompt, want in cases.items():
            self.assertEqual(su.detect_skill(prompt, RX), want, prompt)

    def test_earliest_wins_and_no_prefix_match(self):
        self.assertEqual(su.detect_skill("run release, then teardown via /code-writer", RX), "release")
        self.assertEqual(su.detect_skill("$code-writer-planner b.abc", RX), "code-writer-planner")

    def test_plain_marker_and_aux_skills(self):
        self.assertIsNone(su.detect_skill("Plain task, not an SDLC skill run. Later: run /fix-bug", RX))
        self.assertIsNone(su.detect_skill("Use the release notes.", RX))
        names = su.skill_regexes(NAMES | {"configure-worktree", "skill-writing"})
        text = "1. Run /configure-worktree for b.ayg. 2. Then run /fix-bug. Writing method: the skill-writing skill"
        self.assertEqual(su.detect_skills(text, names), ["configure-worktree", "fix-bug", "skill-writing"])
        self.assertEqual(su.detect_skill(text, names), "fix-bug")
        self.assertEqual(su.detect_skill("Run /configure-worktree for b.ayg", names), "configure-worktree")

    def test_tickets(self):
        self.assertEqual(su.detect_tickets("Idea b.1e5 from PRD t1.1e5.fg; see b-cho-brief.md and notes.txt b.txt"),
                         ["b.1e5", "t1.1e5.fg", "b.cho"])
        self.assertEqual(su.bee_of("t1.1e5.fg"), "b.1e5")


class Briefs(unittest.TestCase):
    def test_brief_paths_and_cache_survives_deletion(self):
        with tempfile.TemporaryDirectory() as d:
            brief = os.path.join(d, "b-x3e-brief.md")
            with open(brief, "w") as f:
                f.write("Bug b.x3e. Run /fix-bug (skill ~/.claude/skills/fix-bug/SKILL.md).")
            prompt = f"Read /home/horde/.config/agent-director/worker-prompt.md first. Then follow {brief}."
            self.assertEqual(su.brief_paths(prompt), [brief])
            cache = su.Cache(os.path.join(d, "cache.json"))
            self.assertIn("fix-bug", su.read_brief(brief, cache))
            os.remove(brief)
            self.assertIn("fix-bug", su.read_brief(brief, cache))  # first text kept
            rows = {"w": row("w", "claude", "", "cscb_bot", "T", ["--model", "claude-opus-5-5", prompt])}
            w = su.build_workers(rows, cache, RX, "box1")[0]["w"]
            self.assertEqual((w["skill"], w["skill_source"], w["tickets"]), ("fix-bug", "brief", ["b.x3e"]))


class Classification(unittest.TestCase):
    def test_project(self):
        self.assertEqual(su.project_of("/home/horde/projects/bees-project/.worktrees/b.1/bees", None),
                         ("bees-project", "/home/horde/projects/bees-project"))
        self.assertEqual(su.project_of("/home/horde/.horde-tmp", "Project /home/horde/projects/pgm-project; x")[0], "pgm-project")

    def test_route(self):
        self.assertEqual(su.route_of("claude", "aws/anthropic/bedrock-claude-opus-5-5", "X", ""), "inferencehub")
        self.assertEqual(su.route_of("claude", "claude-opus-5-5[1m]", "CLAUDE_WORKER_HIGH", "/h/.claude/projects/a.jsonl"), "claude-seat")
        self.assertEqual(su.route_of("codex", "openai/gpt-6-astra", "", ""), "openrouter")
        self.assertEqual(su.route_of("codex", "gpt-6.3-astra", "CODEX_WORKER_ASTRA_6_3_ENT", ""), "codex")

    def test_canonical_model(self):
        self.assertEqual(su.canonical_model("aws/anthropic/bedrock-claude-opus-5-5"), "claude-opus-5-5")
        self.assertEqual(su.canonical_model("claude-opus-5-5[1m]"), "claude-opus-5-5")
        self.assertEqual(su.canonical_model("openai/gpt-6-astra"), "gpt-6-astra")


class Transcripts(unittest.TestCase):
    def test_claude_prefers_cost_state(self):
        p = su.parse_claude(os.path.join(FX, "claude", "sess-1.jsonl"))
        self.assertEqual(p["token_source"], "cost-state")
        self.assertEqual(p["subagents"], 1)
        self.assertTrue(p["prompt"].startswith("Read /home/horde/.config"))  # meta hook line skipped
        by = {u["model"]: u for u in p["usage"]}
        self.assertEqual(by["claude-opus-5-5"]["out"], 200)
        self.assertEqual(by["claude-opus-5-5"]["cache_write_1h"], 500)
        self.assertEqual(by["claude-opus-5-5"]["geo"], "us")
        self.assertEqual(by["claude-haiku-5-5"]["in"], 5)
        # message sum: msg_1 counted once despite two log lines, subagent msg_3 included
        self.assertEqual(p["msg_tokens"]["claude-opus-5-5"], {"in": 6, "out": 180, "cache_read": 3000, "cache_write": 540, "cache_write_1h": 500})
        self.assertEqual(p["first_ts"], "2026-12-20T10:00:00.000Z")
        self.assertEqual(p["last_ts"], "2026-12-20T10:06:00.000Z")

    def test_claude_messages_fallback_skips_synthetic(self):
        p = su.parse_claude(os.path.join(FX, "claude", "sess-2.jsonl"))
        self.assertEqual(p["token_source"], "messages")
        self.assertEqual([(u["model"], u["out"], u["cache_read"]) for u in p["usage"]], [("claude-opus-5-5", 50, 2000)])
        self.assertEqual(su.detect_skill(p["prompt"], RX), "code-review")

    def test_codex_records(self):
        p = su.parse_codex(os.path.join(CX, "rollout-2026-12-20T12-00-00-S1.jsonl"))
        self.assertEqual(p["token_source"], "usage-records")
        self.assertEqual(p["injected_skills"], ["code-writer"])
        self.assertTrue(p["prompt"].startswith("Read worker-prompt.md first. $code-writer"))
        by = {u["tier"]: u for u in p["usage"]}
        self.assertEqual((by["std"]["in"], by["std"]["cache_read"], by["std"]["out"]), (200, 800, 50))  # r1 once
        self.assertEqual((by["long"]["in"], by["long"]["cache_read"], by["long"]["out"]), (10000, 290000, 10))
        self.assertEqual(p["effort"], "high")

    def test_codex_total_fallback(self):
        p = su.parse_codex(os.path.join(CX, "rollout-2026-12-20T13-00-00-S2.jsonl"))
        self.assertEqual(p["token_source"], "token-count-total")
        self.assertEqual([(u["model"], u["in"], u["cache_read"], u["out"]) for u in p["usage"]], [("gpt-6.3-astra", 1000, 4000, 70)])


class Rollup(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        cache = su.Cache(os.path.join(self.tmp.name, "cache.json"))
        self.workers, self.used = su.build_workers(fake_rows(), cache, RX, "box1")
        self.runs = {r["root_instance"]: r for r in su.build_runs(self.workers, "box1")}

    def tearDown(self):
        self.tmp.cleanup()

    def test_codex_subagent_included(self):
        w = self.workers["kid"]
        self.assertEqual(w["subagents"], 1)
        std = [u for u in w["usage"] if u["tier"] == "std"][0]
        self.assertEqual((std["in"], std["out"]), (300, 55))  # 200 + subagent 100; 50 + 5
        self.assertEqual(w["route"], "codex")
        self.assertEqual(w["skill"], "code-writer")

    def test_roots(self):
        self.assertEqual(sorted(self.runs), ["droid", "main", "plain"])
        m = self.runs["main"]
        self.assertEqual((m["bot"], m["project"], m["skill"], m["children"]), ("horde_dev_demo", "demo-project", "fix-bug", 2))
        self.assertEqual(m["tickets"], ["b.x3e"])
        self.assertEqual(m["child_skills"], {"code-writer": 1, "code-review": 1})
        self.assertEqual(m["inproc_subagents"], 2)
        self.assertEqual(m["elapsed_s"], 9000)  # 10:00 -> grandkid end 12:30
        routes = {(u["route"], u["model"], u["tier"]) for u in m["usage"]}
        self.assertIn(("inferencehub", "claude-opus-5-5", "std"), routes)
        self.assertIn(("codex", "gpt-6.1-sol", "long"), routes)
        self.assertEqual(m["tokens_out"], 200 + 5 + 55 + 10 + 50)

    def test_plain_live_and_droid(self):
        p = self.runs["plain"]
        self.assertEqual((p["skill"], p["live"], p["end"], p["route"]), ("plain", True, None, "openrouter"))
        d = self.runs["droid"]
        self.assertEqual((d["missing_transcripts"], d["unpriced_agents"], d["tokens_out"]), (1, ["droid"], 0))


class Pricing(unittest.TestCase):
    prices = su.load_prices(os.path.join(HERE, "..", "prices.json"))

    def test_list_price_with_geo_and_1h(self):
        u = {"route": "claude-seat", "model": "claude-opus-5-5", "geo": "us", "tier": "std",
             "in": 1_000_000, "out": 1_000_000, "cache_read": 1_000_000, "cache_write": 2_000_000, "cache_write_1h": 1_000_000}
        self.assertAlmostEqual(su.price_usage(u, self.prices, "list"), (4 + 20 + 0.2 + 5 + 8) * 1.1)
        self.assertIsNone(su.price_usage(u, self.prices, "route"))  # seat rate unknown

    def test_openrouter_long_tier(self):
        u = {"route": "openrouter", "model": "gpt-6-astra", "geo": "", "tier": "long",
             "in": 1_000_000, "out": 1_000_000, "cache_read": 0, "cache_write": 0, "cache_write_1h": 0}
        self.assertAlmostEqual(su.price_usage(u, self.prices, "route"), 20 + 75)

    def test_unknown_model_blank(self):
        u = {"route": "openrouter", "model": "mystery", "tier": "std", "in": 1, "out": 0, "cache_read": 0, "cache_write": 0, "cache_write_1h": 0}
        self.assertIsNone(su.price_usage(u, self.prices, "list"))

    def test_real_transcript_matches_claude_code_cost(self):
        # Opus 5.5 usage and totalCostUSD from a real dev2 cost-state record (2026-12-14).
        u = {"route": "claude-seat", "model": "claude-opus-5-5", "geo": "us", "tier": "std", "in": 36636, "out": 393999,
             "cache_read": 90648990, "cache_write": 1841459, "cache_write_1h": 1839124}
        self.assertAlmostEqual(su.price_usage(u, self.prices, "list"), 44.9690879, places=3)


def asst(mid, ts, out=10, cw=0, cr=100, w1h=0):
    return {"type": "assistant", "timestamp": ts, "cwd": "/home/horde/projects/demo-project",
            "message": {"id": mid, "model": "claude-opus-5-5", "content": [{"type": "text", "text": "x"}],
                        "usage": {"input_tokens": 1, "output_tokens": out, "cache_read_input_tokens": cr,
                                  "cache_creation_input_tokens": cw,
                                  "cache_creation": {"ephemeral_1h_input_tokens": w1h,
                                                     "ephemeral_5m_input_tokens": cw - w1h}}}}


def write_lines(path, objs):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        for o in objs:
            f.write(json.dumps(o, separators=(",", ":")) + "\n")  # Claude Code's compact form


class WakeRewrites(unittest.TestCase):
    def parse(self, lines):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "s.jsonl")
            write_lines(p, [{"type": "user", "timestamp": "2026-12-20T10:00:00Z", "message": {"content": "hi"}}] + lines)
            return su.parse_claude(p)

    def test_cold_rewrite_after_5_minute_cache_counts_once(self):
        pl = self.parse([
            asst("m1", "2026-12-20T10:00:05Z", cw=500, cr=0),   # first request: no gap
            asst("m2", "2026-12-20T10:03:00Z", cw=50, cr=500),  # 3 min: cache alive
            asst("m3", "2026-12-20T10:20:00Z", cw=900, cr=0),   # 17 min, prefix rewritten: counts
            asst("m3", "2026-12-20T10:20:01Z", cw=900, cr=0),   # same message, next block
            asst("m4", "2026-12-20T10:40:00Z", cw=0, cr=900),   # gap, but no cache write
            asst("m5", "2026-12-20T11:00:00Z", cw=40, cr=900),  # gap, but a warm incremental write
        ])
        self.assertEqual((pl["wake_rewrites"], pl["wake_rewrite_tokens"]), (1, 900))
        self.assertEqual(pl["cwd"], "/home/horde/projects/demo-project")

    def test_1_hour_cache_lives_an_hour(self):
        pl = self.parse([
            asst("m1", "2026-12-20T10:00:05Z", cw=500, cr=0, w1h=500),
            asst("m2", "2026-12-20T10:40:00Z", cw=600, cr=0, w1h=600),   # 40 min: within the hour
            asst("m3", "2026-12-20T11:50:00Z", cw=700, cr=0, w1h=700),   # 70 min: expired
        ])
        self.assertEqual((pl["wake_rewrites"], pl["wake_rewrite_tokens"]), (1, 700))


class Orchestrators(unittest.TestCase):
    """CSCB persona sessions become `orchestrator` rows without double counting."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.tmp.name
        self.wd = os.path.join(d, "projects", "demo-project")
        os.makedirs(self.wd)
        slug = su.claude_slug(self.wd)
        self.pgm, self.old = os.path.join(d, ".claude-pgm"), os.path.join(d, ".claude-old")
        self.cur = os.path.join(self.pgm, "projects", slug, "cur-sess.jsonl")
        self.prior = os.path.join(self.old, "projects", slug, "old-sess.jsonl")
        self.copy = os.path.join(self.pgm, "projects", slug, "old-sess.jsonl")  # shorter copy of prior
        self.scanned = os.path.join(self.pgm, "projects", slug, "scan-sess.jsonl")
        self.worker = os.path.join(self.pgm, "projects", slug, "wrk-sess.jsonl")
        write_lines(self.cur, [asst("c1", "2026-12-20T10:00:00Z", out=1000)])
        write_lines(self.prior, [asst("p1", "2026-12-19T10:00:00Z", out=300), asst("p2", "2026-12-19T11:00:00Z", out=300)])
        write_lines(self.copy, [asst("p1", "2026-12-19T10:00:00Z", out=300)])
        write_lines(self.scanned, [asst("s1", "2026-12-18T10:00:00Z", out=7)])
        write_lines(self.worker, [asst("w1", "2026-12-20T10:30:00Z", out=99)])
        self.cfg = os.path.join(d, "config.json")
        with open(self.cfg, "w") as f:
            json.dump({"claude_config_dir": self.pgm, "credentials_file": "/secret",
                       "personas": [{"name": "horde_dev_demo", "working_directory": self.wd}]}, f)
        self.cscb = {"cscb_horde_dev_demo": {
            "instance_id": "cscb_horde_dev_demo", "state": "waiting", "cwd": self.wd, "jsonl_path": self.cur,
            "agent_args": ["--model=claude-opus-5-5[1m]", "--effort=high"], "labels": {"persona": "horde_dev_demo"},
            "prior_sessions": [{"jsonl_path": self.prior}]}}

    def tearDown(self):
        self.tmp.cleanup()

    def build(self, runs=()):
        cache = su.Cache(os.path.join(self.tmp.name, "cache.json"))
        return su.build_orchestrators(self.cscb, su.load_cscb_config(self.cfg), cache, {self.worker}, list(runs), "box1")

    def test_sessions_counted_once(self):
        runs = [{"bot": "horde_dev_demo", "start": "2026-12-20T10:10:00Z"},
                {"bot": "horde_dev_demo", "start": "2026-12-19T10:30:00Z"},
                {"bot": "other", "start": "2026-12-20T10:10:00Z"}]
        rows, used = self.build(runs)
        by = {r["session_id"]: r for r in rows}
        self.assertEqual(sorted(by), ["cur-sess", "old-sess", "scan-sess"])  # worker's session left to the worker
        self.assertEqual(used, {self.cur, self.prior, self.scanned})       # the largest copy of old-sess
        cur, old = by["cur-sess"], by["old-sess"]
        self.assertEqual((cur["skill"], cur["bot"], cur["project"], cur["live"], cur["end"]),
                         ("orchestrator", "horde_dev_demo", "demo-project", True, None))
        self.assertEqual((cur["tokens_out"], cur["effort"], cur["children"]), (1000, "high", 1))
        self.assertEqual((old["tokens_out"], old["live"], old["skill_source"], old["children"]), (600, False, "agent-director", 1))
        self.assertEqual(by["scan-sess"]["skill_source"], "scan")
        self.assertEqual(len({r["key"] for r in rows}), 3)

    def test_collect_adds_orchestrator_rows(self):
        with tempfile.TemporaryDirectory() as out:
            workers = fake_rows()
            workers["w"] = row("w", "claude", self.worker, "cscb_horde_dev_demo", "CLAUDE_WORKER", ["--model", "claude-opus-5-5"])
            su.load_ad_rows = lambda: (workers, dict(self.cscb))
            opts = argparse.Namespace(out=out, box="box1", no_quality=True, skills_dir=os.path.join(FX, "skills"),
                                      cscb_config=self.cfg)
            with contextlib.redirect_stdout(io.StringIO()):
                su.collect(opts)
            runs = su.read_jsonl(os.path.join(out, "runs.jsonl"))
            self.assertEqual(sorted(r["session_id"] for r in runs if r["skill"] == "orchestrator"),
                             ["cur-sess", "old-sess", "scan-sess"])
            self.assertEqual(len(runs), 7)  # 4 worker roots, "w" among them, + 3 sessions
            self.assertEqual([r["tokens_out"] for r in runs if r["root_instance"] == "w"], [99])
            with open(os.path.join(out, "runs.jsonl")) as f:
                self.assertNotIn("/secret", f.read())


class QualityNulls(unittest.TestCase):
    def test_missing_ticket_is_listed_not_null(self):
        with tempfile.TemporaryDirectory() as folder:
            run = {"tickets": ["b.aaa", "b.zzz"], "project_folder": folder, "start": "2026-12-20T10:00:00Z",
                   "child_skills": {}}

            def fake_bees(args, cwd):
                if args[0] == "show-ticket":
                    return {"tickets": [{"ticket_id": "b.aaa", "ticket_type": "bee", "body": ""}]}
                return {}
            real, su.bees_json = su.bees_json, fake_bees
            try:
                su.add_quality([run])
            finally:
                su.bees_json = real
            q = run["quality"]
            self.assertEqual(list(q["tickets"]), ["b.aaa"])
            self.assertEqual(q["tickets_not_found"], ["b.zzz"])
            self.assertNotIn(None, q["tickets"].values())

    def test_no_quality_collect_keeps_and_cleans_old_quality(self):
        with tempfile.TemporaryDirectory() as out:
            su.load_ad_rows = lambda: (fake_rows(), {})
            opts = argparse.Namespace(out=out, box="box1", no_quality=True, skills_dir=os.path.join(FX, "skills"),
                                      cscb_config=os.path.join(out, "absent.json"))
            with contextlib.redirect_stdout(io.StringIO()):
                su.collect(opts)
            rpath = os.path.join(out, "runs.jsonl")
            rows = su.read_jsonl(rpath)
            for r in rows:  # as an older collect wrote it
                r["quality"] = {"tickets": {"b.x3e": None, "b.ok1": {"status": "done"}}, "review_launches": 1}
            su.write_jsonl_atomic(rpath, rows)
            with contextlib.redirect_stdout(io.StringIO()):
                su.collect(opts)
            for r in su.read_jsonl(rpath):
                self.assertEqual(r["quality"]["tickets"], {"b.ok1": {"status": "done"}})
                self.assertEqual(r["quality"]["tickets_not_found"], ["b.x3e"])
                self.assertEqual(r["quality"]["review_launches"], 1)


class OverBudget(unittest.TestCase):
    now = su.parse_ts("2026-12-21T12:00:00Z")

    def r(self, root, cost, live=False, start="2026-12-21T08:00:00Z", end="2026-12-21T10:00:00Z", complete=True, skill="fix-bug"):
        return {"box": "dev2", "bot": "horde_dev_demo", "project": "demo-project", "skill": skill, "tickets": "b.x3e",
                "root_instance": root, "live": live, "start": start, "end": None if live else end,
                "elapsed_s": None if live else 7200, "children": 3, "list_cost_known_usd": cost,
                "list_cost_usd": cost if complete else None}

    def test_none(self):
        self.assertEqual(su.over_lines([self.r("a", 299.0)], 300, 24, self.now), ["none"])

    def test_order_marks_and_total(self):
        rows = [self.r("ended-small", 400.0), self.r("ended-big", 900.0, complete=False),
                self.r("live-old", 350.0, live=True, start="2026-12-20T12:00:00Z"),
                dict(self.r("live-new", 310.0, live=True, start="2026-12-21T11:00:00Z", skill="orchestrator"),
                     session_id="0123456789abcdef"),
                self.r("ended-long-ago", 5000.0, end="2026-12-19T00:00:00Z"), self.r("under", 100.0)]
        lines = su.over_lines(rows, 300, 24, self.now)
        roots = [ln.split(" | ")[5] for ln in lines[:-1]]
        self.assertEqual(roots, ["live-new/01234567", "live-old", "ended-big", "ended-small"])
        self.assertEqual(lines[0].split(" | "), ["dev2", "horde_dev_demo", "demo-project", "orchestrator", "b.x3e",
                                                 "live-new/01234567", "live", "$310", "1h00m", "3 runs launched"])
        self.assertIn("$900+", lines[2])
        self.assertIn("2h00m | 3 children", lines[3])
        self.assertEqual(lines[-1], "total: 4 runs over $300 (2 live), $1,960 list")
        self.assertEqual(len(su.over_lines(rows, 300, 0, self.now)), 6)  # --since 0 keeps the old run

    def test_cli_default_threshold(self):
        with tempfile.TemporaryDirectory() as out:
            run = {"key": "box1:a", "box": "box1", "bot": "b", "project": "p", "skill": "fix-bug", "tickets": ["b.x3e"],
                   "root_instance": "a", "live": True, "start": "2026-12-21T08:00:00Z", "end": None, "children": 0,
                   "usage": [{"route": "openrouter", "model": "gpt-6-astra", "geo": "", "tier": "std", "in": 0,
                              "out": 7_000_000, "cache_read": 0, "cache_write": 0, "cache_write_1h": 0}]}
            su.write_jsonl_atomic(os.path.join(out, "runs.jsonl"), [run])
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                su.main(["report", "--out", out, "--over"])
            self.assertIn("| $350 |", buf.getvalue())
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                su.main(["report", "--out", out, "--over", "400"])
            self.assertEqual(buf.getvalue(), "none\n")


class CollectIdempotent(unittest.TestCase):
    def test_rerun_updates_without_duplicates(self):
        with tempfile.TemporaryDirectory() as out:
            rows = fake_rows()
            su.load_ad_rows = lambda: (dict(rows), {})
            opts = argparse.Namespace(out=out, box="box1", no_quality=True, skills_dir=os.path.join(FX, "skills"),
                                      cscb_config=os.path.join(out, "absent.json"))
            with contextlib.redirect_stdout(io.StringIO()):
                su.collect(opts)
            first = su.read_jsonl(os.path.join(out, "runs.jsonl"))
            del rows["droid"]  # agent-director expired a row: its run row stays
            with contextlib.redirect_stdout(io.StringIO()):
                su.collect(opts)
            second = su.read_jsonl(os.path.join(out, "runs.jsonl"))
            self.assertEqual(sorted(r["key"] for r in first), sorted(r["key"] for r in second))
            self.assertEqual(len(second), 3)
            self.assertEqual(len(su.read_jsonl(os.path.join(out, "workers.jsonl"))), 5)


if __name__ == "__main__":
    unittest.main()
