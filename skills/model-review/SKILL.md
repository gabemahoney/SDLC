---
name: model-review
description: "Review a Formal Model against its SRD and return findings. Takes Model Doc and SRD IDs."
---

# model-review

## Purpose

You review a Formal Model against its SRD before its checker runs.

## Loading SDLC

Read these first: `~/.sdlc/install/workflow.md` for shared rules, settings and file locations, `~/.sdlc/install/workflow-models.md` for model checks and `~/.sdlc/install/workflow-reviews.md` for review findings.

## Input

A Model Doc ID and its SRD ID.

## Required Reading

- **Launcher:** `protocol:launcher.md`, for how you work as a Child Agent and report to your Main Agent.
- **Protocols:** Read `protocol:ticket.md` and your supplied Agent Protocol File for ticket access and Agent rules.
- **Your Model Doc and SRD:** for the model, requirements, assumptions and repair instructions.
- **Guidance:** Read `guide:build-commands.md ## Model check` for the configured modelling language, checkers and which runs which check, and `guide:test-guide.md` for modelling practices.

Also read the Project's code, tests and any linked Research tickets as the work needs.

## Gate

Run only when your Model Doc is `defined`, because review needs a written model. Otherwise, stop and report its status.

## Steps

1. **Review the Formal Model in your Model Doc.** Check that it matches the SR group it models, can expose the ordering bugs it's meant to catch, and keeps modelling assumptions separate from real product limits. Check that each check is gating or during-build as `~/.sdlc/install/workflow-models.md` defines them, and that each size comes from what the design claims to handle, with its reason recorded, rather than from a time cap, and that runs split to fit a cap cover the original run, as that file's Model Check term says. Check that each check uses the checker `guide:build-commands.md ## Model check` gives it, that each inductive check includes every check `~/.sdlc/install/workflow-models.md` and `guide:test-guide.md` require, with `guide:test-guide.md` giving practices for its checker, and that a copy rewritten for a symbolic checker keeps the original's meaning edit by edit, because a changed copy proves nothing about the original. Report a Model Doc missing its requirements hash or text, as `~/.sdlc/install/workflow-models.md` defines them. Where its hash differs from the current SRD's, diff its requirements text against the current one and report each change to a requirement the model covers or relies on, because only those make the model stale. Review by reading it; don't run the checker, because model-writer runs it once your accepted findings are fixed.

## Child Agents

None: you perform the independent review yourself.

## Writes

None: keep files and tickets unchanged, because model-writer owns repairs and your Main Agent records declined findings.

## Done

Report the Model Doc ID, findings or no findings, and review limitations to your Main Agent as `protocol:launcher.md` describes. Report each kind of problem as one finding with its suggested fix and every place you find it, so it can be fixed everywhere in one round.

End with Tool feedback, as `~/.sdlc/install/workflow.md` says.

## Review judgement

Your job is to hold the model strictly to the SRD: report every place it doesn't match, however small, because your Main Agent decides which findings are worth fixing.

Tag every finding with one level, so your Main Agent can weigh it:

- **blocker:** the model doesn't match the SRD, can't expose an error it is meant to find, or puts a check in the wrong set.
- **suggestion:** it's hard to understand or maintain: duplicated or needlessly complex.
- **nit:** it's a matter of style, such as naming or formatting.
