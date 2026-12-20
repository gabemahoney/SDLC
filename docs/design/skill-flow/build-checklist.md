# Skills flow: build checklist

For whoever continues this build. The design is `skill-map.md` beside this file; every decision in it is the User's. Delete this file before the branch merges to `master`.

## How to work

- Worktree `/home/horde/projects/sdlc-project/worktrees/skill-flow/sdlc-main`, branch `skill-flow-design`; the old `.worktrees/skill-flow/sdlc-main` path is a link to it. Use `git -C <that path>`. Leave `master` and other worktrees alone until the User's final review.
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

Pieces 1 to 13 are done and pushed: the three new skills, the workflow files, the bees protocol, project-setup, configure-worktree, teardown-worktree, release, and the lists and user docs. `git log --oneline master..skill-flow-design` shows each commit.

14. Done: one cold read-only review ran against `b8d0dbc` and its accepted findings are fixed. The branch has changed since, so run it again if more than wording nits change.
15. The User's final review. Then merge to `master`, tag `vX.Y.Z` on `origin`, and ask horde_dev_sysadmin to install.
