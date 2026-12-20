---
name: skill-writing
description: "Use when writing, revising or reviewing plain-English text a Project ships or keeps for Agents to follow, such as a skill, prompt or agent guide: a Project's Wording work."
---

# skill-writing

Use this skill to write or review text a Project ships or keeps for Agents to follow, such as skills, prompts and agent guides. It replaces the engineering and test guidance for code, because tests can't show whether text is clear or consistent. Project guide rules for such text or every change still apply. In SDLC this is Wording work, as `~/.sdlc/install/workflow.md` defines it.

## Keep what matters

- Work from the approved decisions, the scope the User set and the Project's goals. Read the current text and any instructions it replaces to find rules worth keeping, not as proof they are right, because existing wording can be wrong or describe a superseded design.
- Use specific cases only to inform the skill's advice, and keep them in tickets or research. Don't pack the skill with history or specific cases, because every Agent that loads it pays for every word, mistakes one case for a rule, and keeps following it after the case has changed.
- Put one project's delivery, host or storage rules in the skill that owns that job, not in a general skill, because Agents using it elsewhere would follow them.
- Keep proven workflow, ownership, outcomes and guards against likely harm, because capable Agents need consequential rules rather than craft tutorials, rare edge cases or routine recovery instructions.
- State current requirements and only the limits the User set; leave counts, sizes and thresholds to the Agent's judgement, because an invented limit becomes a hard rule.
- Check every command the text tells Agents to run for correctness and security, because an Agent runs it as written.

## Write plainly

- Open with what the text is for, such as "Use this skill to <get this outcome>", not a principle or lesson, so the reader knows at once when to use it.
- Use short, complete sentences, clear subjects, concrete verbs and plain words over compressed phrasing, so rules, especially opening ones, are clear on first read. Rewrite unclear paragraphs around their purpose, because brevity must preserve meaning.
- Give each rule its reason in the same sentence, so the reader can apply it with judgement.
- State the User's direction in a plain, clear paraphrase that keeps every requirement and adds none, and never paste or cite the User's chat messages, because chat is informal shorthand, Agents can't read it and readers need a clear statement.
- Address the reader as "you" and name the User only as "the User", so the text fits whoever holds that role; use the Project's defined terms consistently and define novel terms before use, so responsibilities and concepts stay clear.

## Give each rule one home

- Put each rule in the one file that owns it and point to it from others only when their reader already reads that file, such as a shared workflow file every Agent loads, or it is a skill they build on, as below, because repeated rules drift; where a reader can't open the other file, such as a prompt code loads on its own, repeat the rule and keep the copies identical, because a pointer it can't follow loses the rule.
- After a wording change, search its key terms in the other files that state, rely on or hand off to the same rule, and fix any that now disagree, so the text stays logically consistent.
- Make writers and readers of a handoff agree, and derive checks from stated requirements, so handoffs add no hidden obligations.
- Make a skill or prompt self-contained: put what the Agent needs to act in it, not behind links to files or web pages other than its inputs, files it already reads and a skill it builds on, and link nothing it doesn't need, such as sources or evidence, because the Agent can't tell whether to read them and either fills its context or skips what it needs.
- Link a skill you build on rather than copy it, because copies drift: link it when you would otherwise copy the whole skill into yours.
- In a called skill, never name or describe the skill that calls it, and keep the call order only in the calling skill, because an Agent reading a caller's name may try to load that skill. State instead what the called skill needs: its inputs, what it hands back and to whom, such as "your Main Agent".
- Take Project facts as inputs the skill names, not as links to a notes file, so the skill stays general.
- Name reading the Agent can't avoid, such as its task's inputs, with its purpose, and separate reading needed only in some cases, so each reader loads what it needs.

## Review with judgement

- Review against the assignment, approved intent, the Project's guides and the actual files, because a document or finding alone can misrepresent the work.
- Read the changed text with every file that states, relies on or hands off to its rules, walking each flow it takes part in end to end, because a change right on its own lines can still break another file.
- Classify findings as blocker (wrong: contradicts another rule, breaks a flow, or loses a needed rule), suggestion (fragile, ambiguous or confusing) or nit (style), so whoever acts on them can weigh consequences.
- Read the revision cold and compare it with the previous version, so useful meaning survives.
- Stop at trivial findings or cuts that would lose information, because reviews can always produce another wording change.

## Checklist

Check these before you hand back your writing or your review, and after each review round you run, so review covers the rules without a second copy. As a reviewer, report cuts and word counts as findings rather than making them.

- [ ] Keep what matters: preservation, scope, current requirements and commands; each rule and lesson guides other cases in the scope the User set, and the text holds no case evidence and tells no one to add any; one project's delivery, host and storage rules stay out of general skills.
- [ ] Write plainly: an opening that says what the text is for, rules clear on first read, reasons, the User's direction paraphrased with no pasted or cited chat, terminology and "the User", not a name.
- [ ] Give each rule one home: ownership, consistency with other files, handoffs and reading; no called skill names or describes its caller.
- [ ] Self-contained: no documents the Agent must read to act, except files it already reads, its inputs and skills it builds on; Project facts as inputs.
- [ ] Review with judgement: evidence, flows walked, severity, revision and stopping.
- [ ] Succinctness: in a separate pass, cut every sentence that repeats another within what one reader sees or carries no rule or reason, and report word counts before and after with a reason for any growth, because text grows with every revision.
