---
name: model-writer
description: "Model an SR group, or run one Model Doc's during-build checks. Takes an SRD ID and any Model Doc ID."
---

# model-writer

## Purpose

You build models and run gating checks as a Child Agent; as a Main Agent, run one Doc's during-build checks.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-models.md` for model checks and `~/.sdlc/install/workflow-reviews.md` for review findings. As a Main Agent, also read `~/.sdlc/install/workflow-ideas.md` for the Idea flow and SRD revisions.

## Input

An SRD ID and a Model Doc ID (required as a Main Agent).

## Required Reading

- **Launcher:** `protocol:launcher.md` as a Child Agent, for reporting.
- **Protocols:** `protocol:ticket.md` and your Agent Protocol File, for records and execution.
- **Assignment:** the SRD and existing Model Doc, for promises and repairs.
- **Settings:** Project and defaults as a Main Agent, for configuration.
- **Guidance:** `guide:build-commands.md ## Model check` for language, commands, caps and which checker runs which check; `guide:test-guide.md` for modelling practices, following them where it has them and otherwise recording your own choice and reason in the Model Doc, because a Project's own guide may have none.

## Gate

As a Child Agent, require a `draft` SRD and any existing Model Doc `defined`, because construction develops requirements. As a Main Agent, require both `defined`, because during-build checks test approved requirements. Otherwise stop and report the status.

## Steps

As a Main Agent, do only step 3, because repairs need an SRD revision.

Before submitting any checker run, pre-flight its exact attachments in the job context that run uses: parse every module and load every configuration with an initial-state or one-step check, because a mistake caught there fails in seconds rather than after a queued run. Stop if the parse-only command is missing, because the pre-flight needs it.

Where `guide:build-commands.md ## Model check` names a symbolic checker, use it as that section says, and include an inductive check in step 1's decomposition when no earlier way in the Model Check term's order fits enumeration inside the cap, because it proves invariants without enumerating states. Pass an inductive check only as `~/.sdlc/install/workflow-models.md` defines it, with every check `guide:test-guide.md` adds for its checker, because a symbolic checker's verdict can be vacuous or wrong. If that guide has no practices for the checker, stop and ask the Managing Intelligence rather than choosing your own, because they guard against its known false verdicts.

1. **Size the SR group.** Tabulate every independently falsifiable clause, including qualifications and exceptions, with SRD source, events, outcomes, assertions and controls, because invariant names hide omissions. Classify by the workflow and justify minimal bounds covering actors, faults, races and data relationships, including two racing peers, because runtime cannot set scope. Establish a history mapping and estimate composed states and invocation/suite time ranges from retained dimensions and interactions, counting partitions, fingerprints and concurrency; use only minimal reviewed probes for unknown growth/throughput, because kernels expose runtime late. If history coverage or credible estimates are missing, upper forecasts exceed the cap, or gates cannot finish in hours, stop before kernel construction and return a decomposition naming clause allocation, component assumptions/guarantees, cross-component races and runtimes for the caller to choose, because partial models leave gaps.
2. **Finish one clause before expanding.** At those bounds, close its source event, returned/durable outcomes, independent assertion and inspected controls before adding another interacting mechanism, because skeletons hide missing endpoints. Retain bounds and reductions; measure each change separately from repairs, because bundled changes hide multipliers. If an exhaustive invocation exceeds two minutes of checker process wall time, freeze expansion until same-case reduction or complete partitions restore invocations below two minutes, because expansion compounds runtime; only the configured cap stops execution. Measure slow partitions and reconcile whole-suite forecasts before expanding, because short partitions can still multiply work.
3. **Run reviewed work when asked.** As a Child Agent, expect your Main Agent to obtain scoped model-review before diagnostics for changes to behaviour, clauses, assertions, controls, bounds or reductions (rerun mechanical fixes unreviewed), and whole-group review closing gating rows before gates, with repairs fixed, because open clauses need resolution. During-build checks await the Managing Intelligence, except reruns your Main Agent asks for during an SRD revision, so coding can proceed.
   - Refresh forecasts from measured growth/throughput before full-size runs; refuse over-cap upper forecasts or gates beyond hours and return options as for a capped run, because composition can invalidate estimates.
   - Cap each invocation, including partitions and any fingerprint reruns, as configured; gating defaults to 30 minutes, never over one hour, because overlong gates are model defects. Give batches their own wall-time cap, covering summed upper forecasts plus overhead.
   - After one capped invocation or batch, stop model work, cancel owned siblings, explain growth and return options in the order `~/.sdlc/install/workflow-models.md`'s Model Check term gives, before any during-build or cap options; resume only after the caller chooses, with longer caps approved by the Managing Intelligence within workflow limits, because retrying repeats the defect.
   - Pass only clauses with closed coverage and all required cases finished against the current SRD/model, because partial exploration leaves obligations open; a capped invocation passes nothing.

## Child Agents

None: you own construction and execution.

## Writes

Maintain one `defined` Model Doc per SR group, writing only it and attachments outside repos, so models stay with requirements. For durable handoffs:

- `## Model`: SR group and model.
- `## Modelling assumptions`: bounds, reductions, history mapping and reasons, distinct from product limits.
- `## Artifacts`: files and logs.
- `## Open`: repairs your Main Agent lists, which you make but leave, because it deletes each once review accepts it; unfinished coverage with reasons and unresolved violations, their evidence staying under `## Checks`.
- `## Progress`: deviations with reasons and effects on other work.
- `## Declined findings`: as a Child Agent, leave it to your Main Agent, because it judges review findings.
- `## Checks`: clause/phase table with reasons; the requirements hash the model was last made or checked against, with that requirements text attached, model versions, forecasts, measurements, controls, completion, capped runs, unreached checks and violations.

## Retrospective notes (as a Main Agent)

While you work, note in your ticket's retrospective notes file, with evidence, your answers to these questions:

- Where did we introduce a quality issue? How could it have been avoided?
- Where did we take too long and not gain value? How could it have been avoided?

## Done

Report the Model Doc ID, violations, unresolved work, reasons and questions through `protocol:launcher.md` to your Main Agent, or to the Managing Intelligence as a Main Agent, so the caller can continue. Distinguish model from design errors and route violations to an SRD revision, because during-build failures need revision, not Bugs.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.
