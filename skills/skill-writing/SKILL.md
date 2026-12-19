---
name: skill-writing
description: "Use when writing, revising or reviewing plain-English text a Project ships or keeps for Agents to follow, such as a skill, prompt or agent guide: a Project's Wording work."
---

# skill-writing

You use these rules to write or review text a Project ships or keeps for Agents to follow, such as its skills, prompts and agent guides, in place of engineering and test guidance written for code, alongside any rule the Project's own guides set for such text or for every change, because tests can't show that such text is clear or consistent. In SDLC this is Wording work, as `~/.sdlc/install/workflow.md` defines it.

## Keep what matters

- Start from the current text, any instructions it replaces, the approved decisions, the scope the User set for it and the Project's goals, because older drafts may describe a superseded design.
- Use specific cases only to inform the skill's advice, and keep them in tickets or research. Don't pack the skill with history or specific cases, because every Agent that loads it pays for every word, mistakes one case for a rule, and keeps following it after the case has changed.
- Keep proven workflow, ownership, outcomes and guards against likely harm, because capable Agents need consequential rules rather than craft tutorials, rare edge cases or routine recovery instructions.
- State current requirements and only the limits the User set; leave counts, sizes and thresholds to the Agent's judgement, because an invented limit becomes a hard rule.
- Check every command the text tells Agents to run for correctness and security, because an Agent runs it as written.

## Write plainly

- Use short, complete sentences, clear subjects and concrete verbs; rewrite unclear paragraphs around their purpose, because brevity must preserve meaning.
- Give each rule its reason in the same sentence, so the reader can apply it with judgement.
- Address the reader as "you", use the Project's defined terms consistently and define novel terms before use, so responsibilities and concepts stay clear.

## Give each rule one home

- Put each rule in the one file that owns it and point to it from others only when their reader already reads that file, such as a shared workflow file every Agent loads, because repeated rules drift; where a reader can't open the other file, such as a prompt code loads on its own, repeat the rule and keep the copies identical, because a pointer it can't follow loses the rule.
- After a wording change, search its key terms in the other files that state, rely on or hand off to the same rule, and fix any that now disagree, so the text stays logically consistent.
- Make writers and readers of a handoff agree, and derive checks from stated requirements, so handoffs add no hidden obligations.
- Make a skill or prompt self-contained: put what the Agent needs to act in it, not behind links to files or web pages, and link nothing it doesn't need, such as sources or evidence, because the Agent can't tell whether to read them and either fills its context or skips what it needs.
- Name reading the Agent can't avoid, such as its task's inputs, with its purpose, and separate reading needed only in some cases, so each reader loads what it needs.

## Review with judgement

- Review against the assignment, approved intent, the Project's guides and the actual files, because a document or finding alone can misrepresent the work.
- Read the changed text with every file that states, relies on or hands off to its rules, walking each flow it takes part in end to end, because a change right on its own lines can still break another file.
- Classify findings as blocker (wrong: contradicts another rule, breaks a flow, or loses a needed rule), suggestion (fragile, ambiguous or confusing) or nit (style), so whoever acts on them can weigh consequences.
- Read the revision cold and compare it with the previous version, so useful meaning survives.
- Stop at trivial findings or cuts that would lose information, because reviews can always produce another wording change.

## Checklist

Check these before you hand back your writing or your review, and after each review round you run, so review covers the rules without a second copy. As a reviewer, report cuts and word counts as findings rather than making them.

- [ ] Keep what matters: preservation, scope, current requirements and commands; each rule and lesson guides other cases in the scope the User set, and the text holds no case evidence and tells no one to add any.
- [ ] Write plainly: meaning, reasons and terminology.
- [ ] Give each rule one home: ownership, consistency with other files, handoffs and reading.
- [ ] Self-contained: no documents the Agent must read to act.
- [ ] Review with judgement: evidence, flows walked, severity, revision and stopping.
- [ ] Succinctness: in a separate pass, cut every sentence that repeats another within what one reader sees or carries no rule or reason, and report word counts before and after with a reason for any growth, because text grows with every revision.
