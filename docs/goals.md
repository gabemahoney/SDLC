# Goals of the new LLM Envoy

Read this before changing any skill. Today's LLM Envoy is effective and its skills are generally good. The new LLM Envoy keeps what works and changes what these goals and approved decisions require.

## What the new LLM Envoy fixes
1. **More than bees.** Any shipped ticket system works through its Protocol File.
2. **An Orchestrator in the loop.** The Managing Intelligence chooses skills for Main Agents. Main Agents can launch Child Agents with the skills their work needs, through the Launcher Protocol File.
3. **Shareable configuration.** Templates and `~/.sdlc` defaults replace copy-paste between projects.
4. **LLM Envoy reads its own settings and Guidance Documents,** not each repo's CLAUDE.md.
5. **Claude Code, Codex CLI and Cursor,** each through its Agent Protocol File.
6. **Intake per Project:** how Ideas and Bugs come in is a setting.
7. **Ideas span several repos.**
8. **In proportion:** plans, code, tests and docs are sized to the change. More is not safer.
9. **Fresh reads:** skills, the workflow files in `~/.sdlc/install/` and Guidance Documents are read from disk on every Run, so changes need no restart.
10. **Written for capable models:** intent and gates, not scripts.

## How skills are written
- **Opinionated where it matters, flexible where it doesn't.** Fixed: ticket categories, the store hierarchy, status ownership, and the gates. Swappable: ticket system, intake, toolchain and Launcher, which live in settings, Guidance Documents and Protocol Files.

## What to keep from today's skills
- **Proven guidance:** keep workflow and ticket contracts in skills; place craft in Guidance Documents and their default fallbacks so Projects can customize it. The exception is the shipped `skill-writing` method for Wording work, alongside which a Project's own guide rules for that text still apply.
- **Proven process steps,** unless a goal above changes them.
- **Strip only:**
  - bees-, tmux- or Claude-Code-specific mechanics, which move to Protocol Files;
  - edge cases and over-prescribed fault handling;
  - anything the latest approved decisions reverse;
  - redundant wording;
  - steps a capable model doesn't need spelled out.

## How a skill change is made
The b.v38 PRD Docs are background only; use the Acceptance baseline for checks.

Read the existing skill and any legacy agent instructions it absorbs from the main checkout. Apply these goals, so the revision preserves useful guidance and follows the current design.

Write and review every change to LLM Envoy's instruction text with the shipped `skills/skill-writing/SKILL.md`, adding these LLM Envoy-only rules, which `install.sh` doesn't ship because they fit no other Project.

### One home

- Put skill-specific gates and transitions in the skill, shared workflow in the workflow file whose readers need it (the core `workflow.md` only when every skill does), craft in Guidance Documents and Default Fallback Files, except `skill-writing` as What to keep says, and configuration logic in templates or Protocol Files, because repeated rules drift.
- Name in each skill's Loading LLM Envoy every workflow file it needs, with its full installed path, so a short Run reads only the shared rules it uses.
- Keep shipped skills to rules that fit any Project, and put Project- or product-specific rules in that Project's Guidance Documents, settings or templates, because every Project shares them.

### References and reading

- Use `setting:<name>`, `guide:<file>` and `protocol:<file>`, with ` ## <Section>` inside the same backticks when needed, or full paths for fixed files, as workflow.md's References says, so references resolve consistently.
- Identify selected files by their setting or resolved protocol reference, and read Guidance Documents from the main checkout, so a Run uses the intended configuration and guidance.

### Handoffs and delegation

- Use ticket IDs as inputs and keep findings, decisions, progress and handoffs on the affected tickets, so later Agents have one durable record.
- Delegate for independence, scale or parallel work, with the Child Agents contract below, so each launch has a purpose and lifecycle.
- Give parallel writers distinct files and return revisions to the original planner, so work avoids conflicts and keeps its planning context.
- Make Main Agents own combined checks and executors own targeted checks, so validation has an owner at each level.

### Review

- Fix accepted findings, record why you decline minor ones, and refer product decisions or requirements conflicts to the Managing Intelligence with a recommendation, so decision authority stays clear.
- After every edit, have a fresh reviewer read all of LLM Envoy (every file in the repo) and walk every flow in workflow-flows.md end to end for logic gaps, contradictions, ambiguous wording and rules a skill needs from a workflow file its Loading LLM Envoy doesn't name, because an edit right on its own lines can still break another file.
- Before reporting, check the Template below, its unused sections and any Child Agent contract, and that the fresh review of all of LLM Envoy above ran and its findings were judged.

### Template

Use this shape for workflow skills, keeping core sections in order and writing "None: <why>" for unused sections, so readers can find each contract; a method skill no one launches, such as `skill-writing`, keeps its own shape. Add sections for ticket bodies, review judgement or integration gates where needed, so skill-specific contracts have a home.

```markdown
---
name: <skill>
description: "<What you do and the input you take.>"
---

# <skill>

## Purpose

You <deliver this outcome at this point in the workflow>.

## Loading LLM Envoy

Read these whole first, with a file-read tool or shell reads small enough not to be cut, because shells cut long output: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations<, and each workflow file this skill needs, such as `~/.sdlc/install/workflow-flows.md` for the flows and approvals>.

## Input

<Ticket IDs, or creation input for a setup or intake skill.>

## Required Reading

- **<Name>:** <reference>, for <purpose>.

<One closing line for reading needed as the work requires.>

## Gate

Run only when <input ticket and necessary prerequisite states>, because <reason>.
Otherwise, <response to failure>.

## Steps

1. **<Outcome>.** <Work and reason.>

## Child Agents

- **`<skill>`:** <Launch timing and expected result. Fresh or reused, scope and reason.>

## Writes

- **<Ticket or file>:** <Store or path, contents, owned status changes, decision owner and reason. Define ticket bodies in their writing skills.>

## Done

Report <ticket IDs and unresolved work with reasons>.
Suggest <next step>.
End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
```

For a Child Agent, open Required Reading with these sources, so it knows its assignment and reporting relationship:

```markdown
- **Launcher:** `protocol:launcher.md`, for how you work as a Child Agent and report to your Main Agent.
- **Protocols:** `protocol:ticket.md` and your supplied Agent Protocol File, for ticket operations and Agent rules.
- **Your <assigned ticket>:** it holds everything you need to do.
```

Use its assigned ticket's allowed states in Gate and this Done form, so the Main Agent receives the handoff:

```markdown
Report the ticket IDs, unresolved work with reasons, any questions and the next step to your Main Agent as `protocol:launcher.md` describes.
End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
```
