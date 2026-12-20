# Skills flow: build checklist

For whoever continues this build. The design is `skill-map.md` beside this file; every decision in it is the User's. Delete this file before the branch merges to `master`.

## How to work

- Worktree `/home/horde/projects/sdlc-project/.worktrees/skill-flow/sdlc-main`, branch `skill-flow-design`. Use `git -C <that path>`. Leave `master` and other worktrees alone until the User's final review.
- Commit and push each piece on this branch. Messages start `skill-flow design: `.
- Use no SDLC skills to do this work. Write all skill and workflow text by `skills/skill-writing/SKILL.md` in this repo.
- Never edit installed skills under `~/.claude/skills`.
- Only two review loops exist in the Skills flow: skill-review, and the coding ticket's code review. Add no others.

## How the design's words map onto SDLC's

- "The bot" is the Managing Intelligence. In the Skills flow it follows skills-planner and skill-writing itself, which is new: in the other flows it runs no skill.
- "A worker" is an Agent the Managing Intelligence launches with a plain brief.
- Names are fixed by the User: the kind is Skills (a Skills ticket, mark `skills`), filed by `write-skills`; its children are markdown tickets and coding tickets; the planner is `skills-planner`; the review is `skill-review`.

## Pieces

Mark each `done` with its commit when pushed.

1. `skills/write-skills/SKILL.md`, new. Files a Skills ticket; loads `workflow-filing.md`; intake `setting:new_skills_intake`, else the shipped interview intake.
2. `skills/skills-planner/SKILL.md`, new. Map at `docs/skill-map.md`, child tickets, graph for the human, iterate to approval.
3. `skills/skill-review/SKILL.md`, new. The six checks; names no caller.
4. `workflow/workflow-flows.md`: first question "code or skills?", the Skills flow, its one approval and statuses.
5. `workflow/workflow-filing.md`: write-skills joins the filing skills.
6. `workflow/workflow.md`: Skills ticket, markdown ticket and coding ticket definitions; every list of filing skills and ticket kinds.
7. `workflow/workflow-intake.md`: `new_skills_intake` and its fallback.
8. `workflow/workflow-worktrees.md`: a Skills ticket's worktrees and merge.
9. `workflow/workflow-protocols.md` and `protocols/ticket-bees.md`: the `skills` mark and the child ticket kinds.
10. `workflow/workflow-agents.md`: the Managing Intelligence following skills in the Skills flow; Thinking Levels for the new skills.
11. `skills/project-setup/SKILL.md`: sets `new_skills_intake`.
12. `skills/configure-worktree`, `skills/teardown-worktree`, `skills/release`: take a Skills ticket.
13. Lists and user docs: `templates/thinking-levels.md`, `docs/user/settings.md`, `docs/user/intakes-and-resolvers.md`, `docs/user/thinking-levels.md`, `README.md`, `docs/who-runs-which-skill.md`.
14. One cold, read-only review of all of Apiary for broken hand-offs, contradictions and unclear wording; fix what is accepted.
15. The User's final review. Then merge to `master`, tag `vX.Y.Z` on `origin`, and ask horde_dev_sysadmin to install.
